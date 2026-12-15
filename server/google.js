'use strict';
// "Continue with Google": OpenID Connect, authorization-code flow with PKCE, all on the server.
//
//   1. /api/auth/google/start     makes state, nonce and a PKCE verifier, keeps them in a signed 10-minute
//                                 cookie, and sends the browser to Google.
//   2. Google                     the person picks an account and agrees to share name and email.
//   3. /api/auth/google/callback  checks state, trades the one-time code (plus the verifier and our client
//                                 secret) for an ID token, checks the token, then signs the person in.
//
// No Google script runs on our pages, and the client secret never leaves the server.
const crypto = require('crypto');
const validate = require('./validate');
const { HttpError, parseCookies, setCookie, redirect } = require('./http');

const AUTH_URL = 'https://accounts.google.com/o/oauth2/v2/auth';
const TOKEN_URL = 'https://oauth2.googleapis.com/token';
const KEYS_URL = 'https://www.googleapis.com/oauth2/v3/certs';
const ISSUERS = ['https://accounts.google.com', 'accounts.google.com'];
const FLOW_MS = 10 * 60 * 1000;

const b64url = (buf) => Buffer.from(buf).toString('base64url');
const random = () => crypto.randomBytes(32).toString('base64url');

// Only a path on this site, so a crafted link can't send someone elsewhere after signing in.
function safeReturn(r) {
  return typeof r === 'string' && r.length <= 512 && /^\/(?![/\\])/.test(r) && !/[\x00-\x1f]/.test(r) && !r.startsWith('/api/') ? r : '/';
}

function createGoogle(ctx) {
  const { config, store, sessions } = ctx;
  const cookieName = config.secureCookies ? '__Host-dgt_oauth' : 'dgt_oauth';
  const redirectUri = config.publicUrl + '/api/auth/google/callback';

  // ---------------------------------------------------------------- the signed cookie that carries the flow
  function sign(obj) {
    const body = b64url(JSON.stringify(obj));
    return body + '.' + crypto.createHmac('sha256', config.sessionSecret).update(body).digest('base64url');
  }
  function unsign(value) {
    if (typeof value !== 'string' || value.indexOf('.') < 0) return null;
    const [body, mac] = value.split('.');
    const want = crypto.createHmac('sha256', config.sessionSecret).update(body).digest();
    const got = Buffer.from(mac || '', 'base64url');
    if (got.length !== want.length || !crypto.timingSafeEqual(got, want)) return null;
    try {
      const o = JSON.parse(Buffer.from(body, 'base64url').toString('utf8'));
      return o && o.exp > Date.now() ? o : null;
    } catch (e) { return null; }
  }

  // ---------------------------------------------------------------- Google's signing keys
  // Cached for as long as Google says; fetched again when a token names a key we don't have (Google
  // rotates them), but at most once a minute.
  let keys = {}, keysUntil = 0, keysFetched = 0;
  async function loadKeys() {
    keysFetched = Date.now();
    const r = await ctx.fetch(KEYS_URL, { signal: AbortSignal.timeout(10000) });
    if (!r.ok) throw new Error('Google keys answered ' + r.status);
    const body = await r.json();
    const next = {};
    for (const k of body.keys || []) {
      if (k.kty === 'RSA' && k.kid) next[k.kid] = crypto.createPublicKey({ key: k, format: 'jwk' });
    }
    const age = /max-age=(\d+)/.exec(r.headers.get('cache-control') || '');
    keys = next;
    keysUntil = Date.now() + (age ? Number(age[1]) * 1000 : 60 * 60 * 1000);
  }
  async function key(kid) {
    if (Date.now() > keysUntil || (!keys[kid] && Date.now() - keysFetched > 60000)) await loadKeys();
    if (!keys[kid]) throw new Error('ID token signed with an unknown key');
    return keys[kid];
  }

  // The token came straight from Google over TLS, which OpenID Connect says is enough; the signature is
  // checked as well, so the code stays safe if a token ever reaches it another way.
  async function checkIdToken(jwt, nonce) {
    const parts = String(jwt).split('.');
    if (parts.length !== 3) throw new Error('ID token is not a JWT');
    const header = JSON.parse(Buffer.from(parts[0], 'base64url').toString('utf8'));
    const claims = JSON.parse(Buffer.from(parts[1], 'base64url').toString('utf8'));
    if (header.alg !== 'RS256') throw new Error('ID token algorithm ' + header.alg);
    const ok = crypto.verify('RSA-SHA256', Buffer.from(parts[0] + '.' + parts[1]), await key(header.kid), Buffer.from(parts[2], 'base64url'));
    if (!ok) throw new Error('ID token signature does not match');
    const now = Date.now() / 1000;
    if (!ISSUERS.includes(claims.iss)) throw new Error('ID token issuer ' + claims.iss);
    if (Array.isArray(claims.aud) ? !claims.aud.includes(config.google.clientId) : claims.aud !== config.google.clientId) throw new Error('ID token is for another app');
    if (!(claims.exp > now - 60)) throw new Error('ID token expired');
    if (claims.iat && claims.iat > now + 300) throw new Error('ID token issued in the future');
    if (claims.nonce !== nonce) throw new Error('ID token nonce does not match');
    if (typeof claims.sub !== 'string' || !claims.sub) throw new Error('ID token has no subject');
    return claims;
  }

  async function exchange(code, flow) {
    const r = await ctx.fetch(TOKEN_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({
        code, client_id: config.google.clientId, client_secret: config.google.clientSecret,
        redirect_uri: redirectUri, grant_type: 'authorization_code', code_verifier: flow.verifier
      }),
      signal: AbortSignal.timeout(10000)
    });
    if (!r.ok) throw new Error('Google token endpoint answered ' + r.status);
    const body = await r.json();
    if (typeof body.id_token !== 'string') throw new Error('Google sent no ID token');
    return checkIdToken(body.id_token, flow.nonce);
  }

  // ---------------------------------------------------------------- whose account is it?
  // Matched on Google's permanent id ("sub"), never on the email alone: a Google account's address can change.
  function findOrCreate(c) {
    const email = String(c.email).trim(), norm = email.toLowerCase();
    return store.tx(() => {
      const known = store.identity('google', c.sub);
      if (known) return store.userById(known.user_id);

      const existing = store.userByEmail(norm);
      if (existing) {
        // An account with this address that never proved it owns it may have been made by someone else
        // ahead of time, who would still know its password. Google has just proved who owns the address,
        // so that password and any sessions go. (Protection against account pre-hijacking.)
        if (!existing.email_verified) {
          store.setPassword(existing.id, null);
          sessions.endAll(existing.id);
          store.markVerified(existing.id);
        }
        store.addIdentity(existing.id, 'google', c.sub, email);
        return store.userById(existing.id);
      }

      const clean = (s) => { const r = validate.name(s); return r.value || ''; };
      const user = store.createUser({
        email, emailNorm: norm,
        firstName: clean(c.given_name) || clean(c.name),
        lastName: clean(c.family_name),
        passwordHash: null, emailVerified: true
      });
      store.addIdentity(user.id, 'google', c.sub, email);
      return user;
    });
  }

  // ---------------------------------------------------------------- routes
  // GET /api/auth/google/start?return=/topics/b-01.html
  function start(req, res, url) {
    if (!config.google) return redirect(res, '/login.html?error=google_off');
    // Locally the page may be open as 127.0.0.1 while Google returns to localhost (PUBLIC_URL); the flow
    // cookie must be set on the host Google returns to.
    if (!config.prod && req.headers.host !== new URL(config.publicUrl).host) return redirect(res, config.publicUrl + url.pathname + url.search);
    const flow = { state: random(), nonce: random(), verifier: random(), ret: safeReturn(url.searchParams.get('return')), exp: Date.now() + FLOW_MS };
    setCookie(res, cookieName, sign(flow), { maxAge: FLOW_MS / 1000, secure: config.secureCookies });
    const q = new URLSearchParams({
      client_id: config.google.clientId,
      redirect_uri: redirectUri,
      response_type: 'code',
      scope: 'openid email profile',
      state: flow.state,
      nonce: flow.nonce,
      code_challenge: b64url(crypto.createHash('sha256').update(flow.verifier).digest()),
      code_challenge_method: 'S256',
      prompt: 'select_account'
    });
    redirect(res, AUTH_URL + '?' + q);
  }

  // GET /api/auth/google/callback?code=…&state=…   (or ?error=access_denied when the person cancelled)
  async function callback(req, res, url) {
    if (!config.google) throw new HttpError(404, 'not_found');
    const flow = unsign(parseCookies(req.headers.cookie)[cookieName]);
    setCookie(res, cookieName, '', { maxAge: 0, secure: config.secureCookies });   // one use only
    const ret = flow ? flow.ret : '/';
    const fail = (code) => redirect(res, '/login.html?error=' + code + '&return=' + encodeURIComponent(ret));

    // state proves this answer belongs to a sign-in this browser started (not one planted by another site)
    if (!flow || url.searchParams.get('state') !== flow.state) return fail('google_failed');
    const error = url.searchParams.get('error');
    if (error) return fail(error === 'access_denied' ? 'google_cancelled' : 'google_failed');
    const code = url.searchParams.get('code');
    if (!code) return fail('google_failed');

    let claims;
    try {
      claims = await exchange(code, flow);
    } catch (e) {
      console.error('Google sign-in failed: ' + e.message);
      return fail('google_failed');
    }
    if (!claims.email || !(claims.email_verified === true || claims.email_verified === 'true')) return fail('google_unverified');

    const user = findOrCreate(claims);
    sessions.start(req, res, user.id);
    // Google may not know a surname: one short step on the account page asks for it.
    if (!user.first_name || !user.last_name) return redirect(res, '/account.html?complete=1&return=' + encodeURIComponent(ret));
    redirect(res, ret);
  }

  return { start, callback };
}

module.exports = { createGoogle, safeReturn, TOKEN_URL, KEYS_URL, AUTH_URL };
