'use strict';
// "Continue with Google", against a stand-in for Google's token and key endpoints that signs ID tokens
// with a test RSA key.
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('crypto');
const { startServer, newUser } = require('./helpers');
const { TOKEN_URL, KEYS_URL, AUTH_URL, safeReturn } = require('../server/google');

const CLIENT_ID = 'test-client.apps.googleusercontent.com';
const ENV = { GOOGLE_CLIENT_ID: CLIENT_ID, GOOGLE_CLIENT_SECRET: 'test-secret' };

function fakeGoogle() {
  const { privateKey, publicKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
  const other = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 }).privateKey;
  const jwk = Object.assign(publicKey.export({ format: 'jwk' }), { kid: 'k1', alg: 'RS256', use: 'sig' });
  const json = (o, status = 200, headers = {}) => new Response(JSON.stringify(o), { status, headers: Object.assign({ 'content-type': 'application/json' }, headers) });
  const g = {
    calls: [], claims: {}, nonce: null, tokenStatus: 200, signWith: null, kid: 'k1', token: null,
    jwt(claims) {
      const head = Buffer.from(JSON.stringify({ alg: 'RS256', kid: g.kid, typ: 'JWT' })).toString('base64url');
      const body = Buffer.from(JSON.stringify(claims)).toString('base64url');
      const sig = crypto.sign('RSA-SHA256', Buffer.from(head + '.' + body), g.signWith || privateKey).toString('base64url');
      return head + '.' + body + '.' + sig;
    },
    other,
    async fetch(url, init = {}) {
      g.calls.push({ url: String(url), body: init.body ? String(init.body) : '' });
      if (url === KEYS_URL) return json({ keys: [jwk] }, 200, { 'cache-control': 'public, max-age=20000' });
      if (url === TOKEN_URL) {
        if (g.tokenStatus !== 200) return json({ error: 'invalid_grant' }, g.tokenStatus);
        const now = Math.floor(Date.now() / 1000);
        const claims = Object.assign({ iss: 'https://accounts.google.com', aud: CLIENT_ID, iat: now, exp: now + 3600, nonce: g.nonce, email_verified: true }, g.claims);
        return json({ id_token: g.token || g.jwt(claims), access_token: 'unused', token_type: 'Bearer' });
      }
      throw new Error('unexpected request to ' + url);
    }
  };
  return g;
}

async function setup(t, env = ENV) {
  const g = fakeGoogle();
  const s = await startServer(env, { fetch: g.fetch });
  t.after(s.close);
  return { s, g };
}

// The browser's side of a Google sign-in: start, (Google), come back with a code.
async function signIn(c, g, claims, { ret = '/topics/b-01.html', state } = {}) {
  const start = await c.get('/api/auth/google/start?return=' + encodeURIComponent(ret));
  const q = new URL(start.headers.get('location')).searchParams;
  g.nonce = q.get('nonce');
  g.claims = claims;
  const back = await c.get('/api/auth/google/callback?code=one-time-code&state=' + encodeURIComponent(state || q.get('state')));
  return { start, q, back, location: back.headers.get('location') };
}

const LUCIA = { sub: '1001', email: 'lucia.g@gmail.com', given_name: 'Lucía', family_name: 'García', name: 'Lucía García' };

test('start sends the browser to Google with state, nonce and a PKCE challenge', async (t) => {
  const { s } = await setup(t);
  const c = s.client();
  assert.equal((await c.get('/api/auth/me')).json.google, true);

  const r = await c.get('/api/auth/google/start?return=%2Ftopics%2Fa-02.html');
  assert.equal(r.status, 302);
  const loc = new URL(r.headers.get('location'));
  assert.equal(loc.origin + loc.pathname, AUTH_URL);
  const q = loc.searchParams;
  assert.equal(q.get('client_id'), CLIENT_ID);
  assert.equal(q.get('redirect_uri'), s.base + '/api/auth/google/callback');
  assert.equal(q.get('response_type'), 'code');
  assert.equal(q.get('scope'), 'openid email profile');
  assert.equal(q.get('code_challenge_method'), 'S256');
  assert.equal(q.get('prompt'), 'select_account');
  assert.match(q.get('state'), /^[A-Za-z0-9_-]{43}$/);
  assert.match(q.get('nonce'), /^[A-Za-z0-9_-]{43}$/);
  assert.notEqual(q.get('state'), q.get('nonce'));
  assert.match(r.headers.getSetCookie()[0], /^dgt_oauth=[^;]+; Path=\/; HttpOnly; SameSite=Lax; Max-Age=600$/);
});

test('a new Google user gets an account, a session, and lands where they started', async (t) => {
  const { s, g } = await setup(t);
  const c = s.client();
  const { q, back } = await signIn(c, g, LUCIA);

  assert.equal(back.status, 302);
  assert.equal(back.headers.get('location'), '/topics/b-01.html');
  assert.ok(c.jar.get('dgt_sid'));
  assert.equal(c.jar.has('dgt_oauth'), false, 'the flow cookie is used once and cleared');

  const me = (await c.get('/api/auth/me')).json.user;
  assert.deepEqual(me, { id: me.id, firstName: 'Lucía', lastName: 'García', email: 'lucia.g@gmail.com', emailVerified: true, hasPassword: false, providers: ['google'], needsProfile: false });

  // the code was traded with our secret and the PKCE verifier that matches the challenge sent at the start
  const tokenCall = new URLSearchParams(g.calls.find((x) => x.url === TOKEN_URL).body);
  assert.equal(tokenCall.get('code'), 'one-time-code');
  assert.equal(tokenCall.get('client_secret'), 'test-secret');
  assert.equal(tokenCall.get('grant_type'), 'authorization_code');
  assert.equal(tokenCall.get('redirect_uri'), s.base + '/api/auth/google/callback');
  assert.equal(crypto.createHash('sha256').update(tokenCall.get('code_verifier')).digest('base64url'), q.get('code_challenge'));

  // a password sign-in is not possible for a Google-only account
  assert.equal((await s.client().post('/api/auth/login', { email: LUCIA.email, password: 'anything at all 1' })).status, 401);
});

test('coming back with the same Google account signs into the same account, even after an email change', async (t) => {
  const { s, g } = await setup(t);
  const first = (await signIn(s.client(), g, LUCIA)).back;
  const c = s.client();
  await signIn(c, g, Object.assign({}, LUCIA, { email: 'lucia.new@gmail.com' }));
  assert.equal((await c.get('/api/auth/me')).json.user.email, 'lucia.g@gmail.com');
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM users').get().n, 1);
  assert.equal(first.status, 302);
  assert.equal(g.calls.filter((x) => x.url === KEYS_URL).length, 1, 'Google\'s keys are fetched once and cached');
});

test('an unverified password account with the same email is taken over by Google: password and sessions go', async (t) => {
  const { s, g } = await setup(t);
  const u = newUser({ email: 'Lucia.G@gmail.com' });
  const squatter = s.client();
  assert.equal((await squatter.post('/api/auth/register', u)).status, 201);

  const c = s.client();
  const { back } = await signIn(c, g, LUCIA);
  assert.equal(back.headers.get('location'), '/topics/b-01.html');
  const me = (await c.get('/api/auth/me')).json.user;
  assert.equal(me.email, 'Lucia.G@gmail.com');
  assert.equal(me.hasPassword, false);
  assert.equal(me.emailVerified, true);
  assert.deepEqual(me.providers, ['google']);
  assert.equal((await squatter.get('/api/auth/me')).json.user, null, 'whoever registered the address first is signed out');
  assert.equal((await s.client().post('/api/auth/login', { email: u.email, password: u.password })).json.error, 'invalid_credentials');
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM users').get().n, 1);
});

test('a verified account with the same email is linked and keeps its password', async (t) => {
  const { s, g } = await setup(t);
  const u = newUser({ email: LUCIA.email });
  const owner = s.client();
  await owner.post('/api/auth/register', u);
  s.db.prepare('UPDATE users SET email_verified = 1').run();

  const c = s.client();
  await signIn(c, g, LUCIA);
  const me = (await c.get('/api/auth/me')).json.user;
  assert.equal(me.hasPassword, true);
  assert.deepEqual(me.providers, ['google']);
  assert.ok((await owner.get('/api/auth/me')).json.user, 'other sessions stay');
  assert.equal((await s.client().post('/api/auth/login', { email: u.email, password: u.password })).status, 200);
});

test('without a surname from Google, the account page asks for it once', async (t) => {
  const { s, g } = await setup(t);
  const c = s.client();
  const { location } = await signIn(c, g, { sub: '2002', email: 'mononym@gmail.com', given_name: 'Ronaldinho', name: 'Ronaldinho' });
  assert.equal(location, '/account.html?complete=1&return=%2Ftopics%2Fb-01.html');
  assert.equal((await c.get('/api/auth/me')).json.user.needsProfile, true);
  const done = await c.patch('/api/account', { firstName: 'Ronaldo', lastName: 'de Assis Moreira' });
  assert.equal(done.json.user.needsProfile, false);
});

test('Google sign-in is refused when anything about the answer is off', async (t) => {
  const { s, g } = await setup(t);
  const now = Math.floor(Date.now() / 1000);
  const cases = [
    ['token for another app', { aud: 'someone-else.apps.googleusercontent.com' }],
    ['token from another issuer', { iss: 'https://evil.example' }],
    ['expired token', { exp: now - 3600 }],
    ['token for another sign-in (nonce)', { nonce: 'replayed' }],
    ['no subject', { sub: '' }]
  ];
  for (const [what, bad] of cases) {
    const c = s.client();
    const { location } = await signIn(c, g, Object.assign({}, LUCIA, bad));
    assert.equal(location, '/login.html?error=google_failed&return=%2Ftopics%2Fb-01.html', what);
    assert.equal(c.jar.has('dgt_sid'), false, what);
  }

  g.signWith = g.other;
  let r = await signIn(s.client(), g, LUCIA);
  assert.match(r.location, /error=google_failed/, 'signed with a key that is not Google\'s');
  g.signWith = null;
  g.kid = 'unknown';
  r = await signIn(s.client(), g, LUCIA);
  assert.match(r.location, /error=google_failed/, 'signed with a key id Google does not publish');
  g.kid = 'k1';
  g.token = 'not.a-jwt';
  r = await signIn(s.client(), g, LUCIA);
  assert.match(r.location, /error=google_failed/, 'garbage token');
  g.token = null;
  g.tokenStatus = 400;
  r = await signIn(s.client(), g, LUCIA);
  assert.match(r.location, /error=google_failed/, 'token endpoint refuses the code');
  g.tokenStatus = 200;

  r = await signIn(s.client(), g, Object.assign({}, LUCIA, { email_verified: false }));
  assert.match(r.location, /error=google_unverified/);
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM users').get().n, 0, 'no account was created by any of these');
});

test('state must match the sign-in this browser started', async (t) => {
  const { s, g } = await setup(t);
  // wrong state
  const c = s.client();
  let r = await signIn(c, g, LUCIA, { state: 'forged' });
  assert.match(r.location, /^\/login\.html\?error=google_failed/);
  // a callback in a browser that never started a sign-in (e.g. a link planted by another site)
  r = await s.client().get('/api/auth/google/callback?code=x&state=y');
  assert.equal(r.headers.get('location'), '/login.html?error=google_failed&return=%2F');
  // a flow cookie that was tampered with
  const t2 = s.client();
  const start = await t2.get('/api/auth/google/start');
  const q = new URL(start.headers.get('location')).searchParams;
  const [body, mac] = t2.jar.get('dgt_oauth').split('.');
  const flow = JSON.parse(Buffer.from(decodeURIComponent(body), 'base64url').toString());
  flow.ret = 'https://evil.example';
  t2.jar.set('dgt_oauth', Buffer.from(JSON.stringify(flow)).toString('base64url') + '.' + mac);
  r = await t2.get('/api/auth/google/callback?code=x&state=' + q.get('state'));
  assert.equal(r.headers.get('location'), '/login.html?error=google_failed&return=%2F');
  assert.equal(g.calls.filter((x) => x.url === TOKEN_URL).length, 0, 'no code was traded in any of these');
});

test('cancelling at Google comes back to the sign-in page with a message', async (t) => {
  const { s } = await setup(t);
  const c = s.client();
  const start = await c.get('/api/auth/google/start?return=%2Findex.html%23a');
  const state = new URL(start.headers.get('location')).searchParams.get('state');
  const r = await c.get('/api/auth/google/callback?error=access_denied&state=' + state);
  assert.equal(r.headers.get('location'), '/login.html?error=google_cancelled&return=%2Findex.html%23a');
});

test('after sign-in only a path on this site is followed', async (t) => {
  for (const bad of ['//evil.example', 'https://evil.example', '/\\evil.example', 'evil', '/api/auth/logout', '/x\n', '', null]) {
    assert.equal(safeReturn(bad), '/', String(bad));
  }
  assert.equal(safeReturn('/topics/b-01.html?x=1#s2'), '/topics/b-01.html?x=1#s2');
  const { s, g } = await setup(t);
  const { location } = await signIn(s.client(), g, LUCIA, { ret: '//evil.example/steal' });
  assert.equal(location, '/');
});

test('with Google not set up, the buttons are hidden and the routes refuse politely', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  assert.equal((await c.get('/api/auth/me')).json.google, false);
  assert.equal((await c.get('/api/auth/google/start')).headers.get('location'), '/login.html?error=google_off');
  assert.equal((await c.get('/api/auth/google/callback?code=x&state=y')).status, 404);
});
