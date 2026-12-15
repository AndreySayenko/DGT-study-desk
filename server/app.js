'use strict';
// The whole server as one request handler: the API under /api/ and the site's files everywhere else.
// server.js starts it; the tests start it too, with a database in memory and a stand-in for Google.
const { HttpError, sendJson, securityHeaders, sameOrigin } = require('./http');
const { createStatic } = require('./static');
const { createStore } = require('./store');
const { createSessions } = require('./sessions');
const { createAuth } = require('./auth');
const { createGoogle } = require('./google');
const { createProgress } = require('./progress');
const { createBilling } = require('./billing');
const { Limiter } = require('./ratelimit');

const MINUTE = 60 * 1000, HOUR = 60 * MINUTE;

function createApp({ config, db, fetch = globalThis.fetch }) {
  const store = createStore(db);
  const sessions = createSessions(db, config);
  const limits = {
    loginPair: new Limiter(5, 15 * MINUTE),   // failed sign-ins for one email from one address
    loginIp: new Limiter(50, HOUR),           // failed sign-ins from one address, any email
    register: new Limiter(20, HOUR),          // new accounts from one address (a classroom shares one)
    checkout: new Limiter(20, HOUR)           // Stripe Checkout pages opened by one account
  };
  const ctx = {
    config, db, store, sessions, limits, fetch,
    requireUser(req, res) {
      const u = sessions.user(req, res);
      if (!u) throw new HttpError(401, 'signed_out');
      return u;
    }
  };
  const billing = ctx.billing = createBilling(ctx);
  const auth = createAuth(ctx);
  const google = createGoogle(ctx);
  const progress = createProgress(ctx);
  // Study materials need a sign-in and, when payments are on, a purchase of their category.
  const serveStatic = createStatic(config, (req, res, category) => {
    const u = sessions.user(req, res);
    if (!u) return 'signin';
    return billing.hasAccess(u, category) ? 'ok' : 'buy';
  });
  const routes = new Map([
    ['POST /api/auth/register', auth.register],
    ['POST /api/auth/login', auth.login],
    ['POST /api/auth/logout', auth.logout],
    ['GET /api/auth/me', auth.me],
    ['GET /api/auth/google/start', google.start],
    ['GET /api/auth/google/callback', google.callback],
    ['PATCH /api/account', auth.updateAccount],
    ['GET /api/progress', progress.list],
    ['POST /api/billing/checkout', billing.checkout],
    ['POST /api/billing/confirm', billing.confirm]
  ]);

  async function api(req, res, url) {
    // Stripe's webhook comes from Stripe, not from a page: its signature, checked in billing.js, stands in
    // for the same-origin rule below.
    if (url.pathname === '/api/stripe/webhook' && req.method === 'POST') return billing.webhook(req, res);
    // Anything that changes data must come from a page of this site, as JSON. A form on another site can
    // neither set that Origin nor send JSON without asking first, so it cannot act for a signed-in user.
    if (req.method !== 'GET' && req.method !== 'HEAD') {
      if (!sameOrigin(req, config)) throw new HttpError(403, 'bad_origin');
      if (!/^application\/json\b/i.test(req.headers['content-type'] || '')) throw new HttpError(415, 'json_only');
    }
    const fn = routes.get(req.method + ' ' + url.pathname);
    if (fn) return fn(req, res, url);
    const topic = /^\/api\/progress\/([^/]+)$/.exec(url.pathname);
    if (topic && req.method === 'PUT') return progress.put(req, res, topic[1]);
    throw new HttpError(404, 'not_found');
  }

  async function handle(req, res) {
    let url;
    try { url = new URL(req.url, 'http://localhost'); } catch (e) { return sendJson(res, 400, { error: 'bad_request' }); }

    if (url.pathname === '/api' || url.pathname.startsWith('/api/')) {
      securityHeaders(res, { https: config.secureCookies });
      try {
        await api(req, res, url);
      } catch (e) {
        if (res.headersSent) { console.error(e); return res.destroy(); }
        if (e instanceof HttpError) {
          if (e.extra && e.extra.retryAfter) res.setHeader('Retry-After', String(e.extra.retryAfter));
          if (e.status === 413) res.setHeader('Connection', 'close');
          return sendJson(res, e.status, Object.assign({ error: e.code }, e.extra));
        }
        console.error(e);
        sendJson(res, 500, { error: 'server' });
      }
      return;
    }

    if (req.method !== 'GET' && req.method !== 'HEAD') {
      res.writeHead(405, { 'Content-Type': 'text/plain; charset=utf-8', Allow: 'GET, HEAD' });
      return res.end('Method not allowed');
    }
    serveStatic(req, res, url);
  }

  function maintenance() {
    sessions.purge();
    Object.values(limits).forEach((l) => l.sweep());
  }
  maintenance();
  billing.warm();

  return { handle, maintenance };
}

module.exports = { createApp };
