'use strict';
// Paid access through Stripe, against a stand-in for the Stripe API. Webhooks are signed here the way
// Stripe signs them, with the endpoint secret from the settings.
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('crypto');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { DatabaseSync } = require('node:sqlite');
const { startServer, newUser } = require('./helpers');
const { load } = require('../server/config');
const { open, MIGRATIONS } = require('../server/db');
const { API, VERSION, verifyWebhook, encode, createStripe, StripeError } = require('../server/stripe');
const { INTEGRATION } = require('../server/billing');

const WHSEC = 'whsec_testsecret123';
const KEYS = { STRIPE_SECRET_KEY: 'rk_test_abc123', STRIPE_WEBHOOK_SECRET: WHSEC, STRIPE_PRICE_B: 'price_B1', STRIPE_PRICE_A: 'price_A1' };
const ENV = Object.assign({ PAYMENTS: 'on' }, KEYS);
const DAY = 24 * 60 * 60 * 1000;

function fakeStripe() {
  const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json' } });
  // As Stripe answers: `param` names the request field whose object is missing, when there is one.
  const missing = (what, param) => json({ error: { type: 'invalid_request_error', code: 'resource_missing', message: 'No such ' + what, param } }, 404);
  const st = {
    calls: [], sessions: new Map(), n: 0, failCreate: false, goneCustomers: new Set(), goneWithoutParam: false,
    prices: {
      price_B1: { object: 'price', id: 'price_B1', active: true, type: 'one_time', unit_amount: 1999, currency: 'eur', tax_behavior: 'inclusive' },
      price_A1: { object: 'price', id: 'price_A1', active: true, type: 'one_time', unit_amount: 2499, currency: 'eur', tax_behavior: 'inclusive' },
      price_AM1: { object: 'price', id: 'price_AM1', active: true, type: 'one_time', unit_amount: 1499, currency: 'eur', tax_behavior: 'inclusive' }
    },
    creates() { return st.calls.filter((c) => c.method === 'POST' && c.path === '/v1/checkout/sessions'); },
    // What Stripe does when the buyer pays on the Checkout page.
    pay(id, over = {}) {
      const s = st.sessions.get(id);
      Object.assign(s, { status: 'complete', payment_status: 'paid', payment_intent: 'pi_' + id.slice(8), amount_total: 1999,
        total_details: { amount_tax: 347 }, currency: 'eur', customer: s.customer || 'cus_' + s.client_reference_id }, over);
      return s;
    },
    async fetch(url, init = {}) {
      const u = new URL(String(url));
      if (u.origin !== API) throw new Error('unexpected request to ' + url);
      const method = init.method || 'GET';
      const form = new URLSearchParams(method === 'GET' ? u.search : init.body || '');
      st.calls.push({ method, path: u.pathname, headers: init.headers || {}, form });
      let m;
      if (method === 'GET' && (m = /^\/v1\/prices\/(.+)$/.exec(u.pathname))) return st.prices[m[1]] ? json(st.prices[m[1]]) : missing('price');
      if (method === 'GET' && (m = /^\/v1\/checkout\/sessions\/(.+)$/.exec(u.pathname))) {
        return st.sessions.has(m[1]) ? json(st.sessions.get(m[1])) : missing('checkout.session');
      }
      if (method === 'POST' && u.pathname === '/v1/checkout/sessions') {
        if (st.failCreate) return json({ error: { type: 'api_error', message: 'Stripe is down' } }, 500);
        if (!st.prices[form.get('line_items[0][price]')]) return missing('price', 'line_items[0][price]');
        if (form.get('customer') && st.goneCustomers.has(form.get('customer'))) return missing('customer', st.goneWithoutParam ? undefined : 'customer');
        const id = 'cs_test_' + (++st.n) + 'x';
        const s = {
          object: 'checkout.session', id, url: 'https://checkout.stripe.com/c/pay/' + id, mode: form.get('mode'), status: 'open',
          payment_status: 'unpaid', client_reference_id: form.get('client_reference_id'), customer: form.get('customer') || null,
          metadata: { user_id: form.get('metadata[user_id]'), category: form.get('metadata[category]') }, payment_intent: null
        };
        st.sessions.set(id, s);
        return json(s);
      }
      throw new Error('unexpected Stripe call ' + method + ' ' + u.pathname);
    }
  };
  return st;
}

async function setup(t, env = ENV) {
  const st = fakeStripe();
  const s = await startServer(env, { fetch: st.fetch });
  t.after(s.close);
  return { s, st };
}
async function signUp(s) {
  const c = s.client();
  const r = await c.post('/api/auth/register', newUser());
  assert.equal(r.status, 201);
  return { c, id: r.json.user.id };
}
// Opens Checkout for a category and returns the new session's id.
async function startCheckout(c, st, category = 'b', extra = {}) {
  const r = await c.post('/api/billing/checkout', Object.assign({ category }, extra));
  assert.equal(r.status, 200, r.text);
  return r.json.url.split('/').pop();
}
function sign(body, { secret = WHSEC, t = Math.floor(Date.now() / 1000) } = {}) {
  return 't=' + t + ',v1=' + crypto.createHmac('sha256', secret).update(t + '.' + body).digest('hex');
}
// Sends a webhook as Stripe does: no Origin, no cookie, JSON signed with the endpoint secret.
async function webhook(s, type, object, { body, signature, ...opts } = {}) {
  body = body || JSON.stringify({ id: 'evt_' + crypto.randomUUID(), object: 'event', type, livemode: false, data: { object } });
  const res = await fetch(s.base + '/api/stripe/webhook', {
    method: 'POST', body,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Stripe-Signature': signature === undefined ? sign(body, opts) : signature }
  });
  return { status: res.status, json: await res.json().catch(() => null) };
}
const purchases = (s) => s.db.prepare('SELECT * FROM purchases ORDER BY id').all();
const opens = async (c, path) => (await c.get(path)).status;

test('settings: payments are off unless PAYMENTS=on, and then the Stripe settings are ignored', () => {
  assert.equal(load({}).payments, null);
  assert.equal(load(KEYS).payments, null);
  assert.equal(load(Object.assign({ PAYMENTS: 'off' }, KEYS)).payments, null);
  assert.equal(load({ PAYMENTS: 'OFF', STRIPE_PRICE_B: '20', STRIPE_SECRET_KEY: 'nonsense' }).payments, null, 'not even checked');
  assert.notEqual(load(Object.assign({}, ENV, { PAYMENTS: 'ON' })).payments, null);
  assert.throws(() => load(Object.assign({}, ENV, { PAYMENTS: 'true' })), /"on" or "off"/);
});

test('settings: payments need a key, a webhook secret and a price; live keys only in production', () => {
  assert.throws(() => load({ PAYMENTS: 'on' }), /needs STRIPE_SECRET_KEY/);
  assert.throws(() => load({ PAYMENTS: 'on', STRIPE_PRICE_B: 'price_1' }), /needs STRIPE_SECRET_KEY/);
  assert.throws(() => load(Object.assign({}, ENV, { STRIPE_SECRET_KEY: 'pk_test_123' })), /restricted key/);
  assert.throws(() => load({ PAYMENTS: 'on', STRIPE_SECRET_KEY: 'rk_test_1', STRIPE_PRICE_B: 'price_1' }), /STRIPE_WEBHOOK_SECRET/);
  assert.throws(() => load({ PAYMENTS: 'on', STRIPE_SECRET_KEY: 'rk_test_1', STRIPE_WEBHOOK_SECRET: WHSEC }), /STRIPE_PRICE_B/);
  assert.throws(() => load(Object.assign({}, ENV, { STRIPE_PRICE_A: 'prod_123' })), /price id/);
  assert.throws(() => load(Object.assign({}, ENV, { STRIPE_SECRET_KEY: 'sk_live_123' })), /live key/);
  assert.throws(() => load(Object.assign({}, ENV, { ACCESS_DAYS: '0' })), /ACCESS_DAYS/);
  assert.throws(() => load(Object.assign({}, ENV, { ACCESS_DAYS: '30.5' })), /ACCESS_DAYS/);
  const c = load(ENV).payments;
  assert.deepEqual(c.prices, { b: 'price_B1', a: 'price_A1' });
  assert.equal(c.accessDays, 365);
  assert.equal(c.live, false);
  assert.equal(load(Object.assign({}, ENV, { ACCESS_DAYS: '180' })).payments.accessDays, 180);
  assert.deepEqual(load(Object.assign({}, ENV, { STRIPE_PRICE_AM: 'price_AM1' })).payments.prices, { b: 'price_B1', a: 'price_A1', am: 'price_AM1' });
  assert.deepEqual(load({ PAYMENTS: 'on', STRIPE_SECRET_KEY: 'rk_test_1', STRIPE_WEBHOOK_SECRET: WHSEC, STRIPE_PRICE_AM: 'price_AM1' }).payments.prices, { am: 'price_AM1' });
  assert.throws(() => load(Object.assign({}, ENV, { STRIPE_PRICE_AM: 'prod_123' })), /STRIPE_PRICE_AM must be a Stripe price id/);
  const prod = load(Object.assign({}, ENV, { NODE_ENV: 'production', PUBLIC_URL: 'https://x.example', SESSION_SECRET: 'x'.repeat(32), STRIPE_SECRET_KEY: 'rk_live_123' }));
  assert.equal(prod.payments.live, true);
});

test('a database from before payments gains the purchases table and keeps its accounts', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dgt-db-'));
  const file = path.join(dir, 'app.db');
  try {
    const old = new DatabaseSync(file);
    old.exec(MIGRATIONS[0]);
    old.exec('PRAGMA user_version = 1');
    old.prepare("INSERT INTO users (email, email_norm, created_at, updated_at) VALUES ('a@b.es', 'a@b.es', 1, 1)").run();
    old.close();
    const db = open(file);
    assert.equal(db.prepare('PRAGMA user_version').get().user_version, 3);
    assert.deepEqual(db.prepare('SELECT email, stripe_customer FROM users').all().map((r) => ({ ...r })), [{ email: 'a@b.es', stripe_customer: null }]);
    assert.equal(db.prepare('SELECT COUNT(*) AS n FROM purchases').get().n, 0);
    db.close();
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
});

test('with payments off, nothing changes: no billing in /me and no checkout', async (t) => {
  // without any Stripe settings, and with all of them set but PAYMENTS not "on"
  for (const env of [{}, KEYS]) {
    const { s, st } = await setup(t, env);
    const { c } = await signUp(s);
    assert.equal((await c.get('/api/auth/me')).json.billing, null);
    assert.equal(await opens(c, '/topics/b-05.html'), 200);
    assert.equal(await opens(c, '/pdf/DGT_A_Topic5_Manoeuvres_EN_v1.pdf'), 200);
    assert.equal((await c.post('/api/billing/checkout', { category: 'b' })).json.error, 'payments_off');
    assert.equal((await c.post('/api/billing/confirm', { sessionId: 'cs_test_1x' })).json.error, 'payments_off');
    assert.equal((await webhook(s, 'checkout.session.completed', {})).status, 404);
    assert.deepEqual(st.calls, [], 'Stripe is never called');
  }
});

test('without a purchase, topics 2+ send a signed-in user to unlock their category; Topic 1 stays open', async (t) => {
  const { s } = await setup(t);
  const guest = s.client();
  assert.equal((await guest.get('/topics/b-05.html')).headers.get('location'), '/login.html?return=%2Ftopics%2Fb-05.html');
  assert.equal(await opens(guest, '/pdf/DGT_A_Topic5_Manoeuvres_EN_v1.pdf'), 401);

  const { c } = await signUp(s);
  const r = await c.get('/topics/b-05.html?x=1');
  assert.equal(r.status, 302);
  assert.equal(r.headers.get('location'), '/account.html?buy=b&return=%2Ftopics%2Fb-05.html%3Fx%3D1');
  assert.equal((await c.get('/topics/a-13.html')).headers.get('location'), '/account.html?buy=a&return=%2Ftopics%2Fa-13.html');
  for (const p of ['/js/topics/b-05.js', '/pdf/DGT_Topic5_Manoeuvres_EN_v1.pdf', '/pdf/DGT_A_Topic5_Manoeuvres_EN_v1.pdf', '/js/topics/a-02.js']) {
    assert.equal(await opens(c, p), 403, p);
  }
  for (const p of ['/topics/b-01.html', '/topics/a-01.html', '/js/topics/b-01.js', '/pdf/DGT_Topic1_Definitions_EN_v1.pdf', '/account.html', '/']) {
    assert.equal(await opens(c, p), 200, p);
  }

  const me = (await c.get('/api/auth/me')).json;
  assert.deepEqual(me.billing, {
    accessDays: 365, test: true,
    categories: {
      b: { price: { amount: 1999, currency: 'eur', taxBehavior: 'inclusive' }, until: null },
      a: { price: { amount: 2499, currency: 'eur', taxBehavior: 'inclusive' }, until: null }
    }
  });
  assert.equal((await guest.get('/api/auth/me')).json.billing.categories.b.price.amount, 1999, 'guests see prices too');
});

test('/api/auth/me still says who is signed in when the billing summary fails', async (t) => {
  const { s } = await setup(t);
  const { c, id } = await signUp(s);
  s.db.exec('DROP TABLE purchases');   // stands in for any failure while the summary is worked out
  const errors = [];
  t.mock.method(console, 'error', (m) => errors.push(String(m)));
  const r = await c.get('/api/auth/me');
  assert.equal(r.status, 200);
  assert.equal(r.json.user.id, id);
  assert.equal(r.json.billing, null);
  assert.ok(errors.some((e) => /billing summary/i.test(e)), errors.join('\n'));
});

test('a category without a price needs only a sign-in', async (t) => {
  const { s } = await setup(t, { PAYMENTS: 'on', STRIPE_SECRET_KEY: 'rk_test_abc123', STRIPE_WEBHOOK_SECRET: WHSEC, STRIPE_PRICE_B: 'price_B1' });
  const { c } = await signUp(s);
  assert.equal(await opens(c, '/topics/a-05.html'), 200);
  assert.equal(await opens(c, '/topics/b-05.html'), 302);
  assert.equal((await c.post('/api/billing/checkout', { category: 'a' })).json.error, 'bad_category');
});

test('Category AM is sold and opened like the others, with its own price', async (t) => {
  const { s, st } = await setup(t, Object.assign({}, ENV, { STRIPE_PRICE_AM: 'price_AM1' }));
  const guest = s.client();
  assert.equal((await guest.get('/topics/am-05.html')).headers.get('location'), '/login.html?return=%2Ftopics%2Fam-05.html');
  assert.equal(await opens(guest, '/js/topics/am-05.js'), 401);

  const { c } = await signUp(s);
  assert.equal((await c.get('/topics/am-05.html')).headers.get('location'), '/account.html?buy=am&return=%2Ftopics%2Fam-05.html');
  for (const p of ['/js/topics/am-05.js', '/pdf/DGT_AM_Topic5_Manoeuvres_EN_v1.pdf']) assert.equal(await opens(c, p), 403, p);
  for (const p of ['/topics/am-01.html', '/js/topics/am-01.js']) assert.equal(await opens(c, p), 200, p);
  assert.deepEqual((await c.get('/api/auth/me')).json.billing.categories.am, { price: { amount: 1499, currency: 'eur', taxBehavior: 'inclusive' }, until: null });

  const sid = await startCheckout(c, st, 'am');
  assert.equal(st.sessions.get(sid).metadata.category, 'am');
  st.pay(sid);
  const r = await c.post('/api/billing/confirm', { sessionId: sid });
  assert.equal(r.json.category, 'am');
  assert.ok(r.json.until > Date.now() + 364 * DAY);
  for (const p of ['/topics/am-05.html', '/js/topics/am-05.js']) assert.ok(![302, 401, 403].includes(await opens(c, p)), p + ' is no longer refused');
  assert.equal(await opens(c, '/topics/b-05.html'), 302, 'AM does not open category B');
});

test('checkout opens Stripe Checkout with tax on, dynamic payment methods and the buyer tied to it', async (t) => {
  const { s, st } = await setup(t);
  const { c, id } = await signUp(s);
  const email = s.db.prepare('SELECT email FROM users WHERE id = ?').get(id).email;

  const r = await c.post('/api/billing/checkout', { category: 'b', return: '/topics/b-05.html', lang: 'es' });
  assert.equal(r.status, 200);
  assert.match(r.json.url, /^https:\/\/checkout\.stripe\.com\//);

  const call = st.creates()[0];
  assert.equal(call.headers.Authorization, 'Bearer rk_test_abc123');
  assert.equal(call.headers['Stripe-Version'], VERSION);
  assert.match(call.headers['Idempotency-Key'], /^[0-9a-f-]{36}$/);
  assert.equal(call.headers['Content-Type'], 'application/x-www-form-urlencoded');
  const f = Object.fromEntries(call.form);
  const back = s.base + '/account.html?return=%2Ftopics%2Fb-05.html';
  assert.deepEqual(f, {
    mode: 'payment',
    'line_items[0][price]': 'price_B1',
    'line_items[0][quantity]': '1',
    'automatic_tax[enabled]': 'true',
    client_reference_id: String(id),
    'metadata[user_id]': String(id),
    'metadata[category]': 'b',
    'payment_intent_data[metadata][user_id]': String(id),
    'payment_intent_data[metadata][category]': 'b',
    locale: 'es',
    success_url: back + '&paid=b&session_id={CHECKOUT_SESSION_ID}',
    cancel_url: back + '&buy=b&cancelled=1',
    integration_identifier: INTEGRATION,
    customer_email: email,
    customer_creation: 'always'
  });
  assert.ok(![...call.form.keys()].some((k) => k.startsWith('payment_method_types')));

  // Ukrainian is not a Checkout language; an outside return address is replaced by the main screen.
  await c.post('/api/billing/checkout', { category: 'a', lang: 'uk', return: 'https://evil.example/' });
  const f2 = Object.fromEntries(st.creates()[1].form);
  assert.equal(f2.locale, 'auto');
  assert.equal(f2.cancel_url, s.base + '/account.html?return=%2F&buy=a&cancelled=1');

  assert.equal((await c.post('/api/billing/checkout', { category: 'c' })).status, 400);
  assert.equal((await c.post('/api/billing/checkout', { category: '__proto__' })).status, 400);
  assert.equal((await c.post('/api/billing/checkout', {})).status, 400);
  assert.equal((await c.post('/api/billing/checkout', { category: 'b' }, { Origin: 'https://evil.example' })).status, 403);
  assert.equal((await s.client().post('/api/billing/checkout', { category: 'b' })).status, 401);

  st.failCreate = true;
  const down = await c.post('/api/billing/checkout', { category: 'b' });
  assert.equal(down.status, 502);
  assert.equal(down.json.error, 'checkout_failed');
});

test('opening Checkout is limited to 20 an hour per account', async (t) => {
  const { s } = await setup(t);
  const { c } = await signUp(s);
  for (let i = 0; i < 20; i++) assert.equal((await c.post('/api/billing/checkout', { category: 'b' })).status, 200);
  const r = await c.post('/api/billing/checkout', { category: 'b' });
  assert.equal(r.status, 429);
  assert.ok(Number(r.headers.get('retry-after')) > 0);
});

test('a paid Checkout reported by webhook unlocks its category once, for ACCESS_DAYS', async (t) => {
  const { s, st } = await setup(t);
  const { c, id } = await signUp(s);
  const sid = await startCheckout(c, st, 'b');

  const before = Date.now();
  const r = await webhook(s, 'checkout.session.completed', st.pay(sid));
  assert.equal(r.status, 200);
  assert.deepEqual(r.json, { received: true });
  assert.equal(await opens(c, '/topics/b-05.html'), 200);
  assert.equal(await opens(c, '/pdf/DGT_Topic5_Manoeuvres_EN_v1.pdf'), 200);
  assert.equal(await opens(c, '/topics/a-05.html'), 302, 'the other category stays locked');

  // Stripe may send the same event again; it still counts once.
  assert.equal((await webhook(s, 'checkout.session.completed', st.sessions.get(sid))).status, 200);
  const rows = purchases(s);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].user_id, id);
  assert.equal(rows[0].category, 'b');
  assert.equal(rows[0].status, 'paid');
  assert.equal(rows[0].amount_total, 1999);
  assert.equal(rows[0].amount_tax, 347);
  assert.equal(rows[0].payment_intent, 'pi_' + sid.slice(8));
  assert.ok(rows[0].expires_at >= before + 365 * DAY && rows[0].expires_at <= Date.now() + 365 * DAY);
  assert.equal((await c.get('/api/auth/me')).json.billing.categories.b.until, rows[0].expires_at);
  assert.equal(s.db.prepare('SELECT stripe_customer FROM users WHERE id = ?').get(id).stripe_customer, 'cus_' + id);

  // The period ends: locked again.
  s.db.prepare('UPDATE purchases SET expires_at = ?').run(Date.now() - 1);
  assert.equal(await opens(c, '/topics/b-05.html'), 302);
});

test('webhooks without a valid, recent signature are refused and change nothing', async (t) => {
  const { s, st } = await setup(t);
  const { c } = await signUp(s);
  const session = st.pay(await startCheckout(c, st));
  const body = JSON.stringify({ id: 'evt_1', object: 'event', type: 'checkout.session.completed', data: { object: session } });

  assert.equal((await webhook(s, null, null, { body, signature: '' })).status, 400);
  assert.equal((await webhook(s, null, null, { body, secret: 'whsec_someoneelse' })).status, 400);
  assert.equal((await webhook(s, null, null, { body, t: Math.floor(Date.now() / 1000) - 3600 })).status, 400);
  // one digit of the signature changed (always to a different one)
  assert.equal((await webhook(s, null, null, { body, signature: sign(body).replace(/v1=(.)/, (m, d) => 'v1=' + (d === '0' ? '1' : '0')) })).status, 400);
  const forged = body.replace('"paid"', '"paid" ');
  assert.equal((await webhook(s, null, null, { body: forged, signature: sign(body) })).status, 400);
  assert.equal(purchases(s).length, 0);
  assert.equal(await opens(c, '/topics/b-05.html'), 302);

  assert.equal((await webhook(s, null, null, { body })).status, 200);
  assert.equal(purchases(s).length, 1);
});

test('verifyWebhook accepts any one matching v1 signature, as while a secret is rolled', () => {
  const raw = Buffer.from('{"type":"ping"}');
  const t = Math.floor(Date.now() / 1000);
  const good = sign(raw.toString(), { t }).split(',')[1];
  assert.equal(verifyWebhook(raw, 't=' + t + ',v1=' + 'ab'.repeat(32) + ',' + good + ',v0=zz', WHSEC).type, 'ping');
  assert.throws(() => verifyWebhook(raw, 't=' + t + ',v0=' + good.slice(3), WHSEC), /no usable/);
  assert.equal(encode({ a: [{ b: 1 }, { b: 2 }], c: { d: 'x y' }, e: undefined }), 'a%5B0%5D%5Bb%5D=1&a%5B1%5D%5Bb%5D=2&c%5Bd%5D=x+y');
});

test('createCheckoutSession passes on an idempotency key, so a retry with it gets the first session back', async () => {
  const keys = [];
  const fetch = async (url, init) => {
    keys.push(init.headers['Idempotency-Key']);
    return new Response('{"id":"cs_test_1"}', { status: 200, headers: { 'content-type': 'application/json' } });
  };
  const stripe = createStripe({ secretKey: 'rk_test_1', fetch });
  await stripe.createCheckoutSession({ mode: 'payment' }, { idempotencyKey: 'checkout-1' });
  await stripe.createCheckoutSession({ mode: 'payment' }, { idempotencyKey: 'checkout-1' });
  await stripe.createCheckoutSession({ mode: 'payment' });
  assert.deepEqual(keys.slice(0, 2), ['checkout-1', 'checkout-1']);
  assert.match(keys[2], /^[0-9a-f-]{36}$/, 'a new key when none is given');
});

test('an answer from Stripe that breaks off is a network error (it may have been done), not an API error', async () => {
  const cut = () => new Response(new ReadableStream({
    start(ctl) { ctl.enqueue(new TextEncoder().encode('{"id":"cs_')); ctl.error(new Error('terminated')); }
  }), { status: 200, headers: { 'content-type': 'application/json' } });
  const stripe = createStripe({ secretKey: 'rk_test_1', fetch: async () => cut() });
  await assert.rejects(stripe.createCheckoutSession({ mode: 'payment' }), (e) => e instanceof StripeError && e.type === 'network' && e.status === 0);
  // An answer that arrives whole but is not JSON is still Stripe's error, with its HTTP status.
  const odd = createStripe({ secretKey: 'rk_test_1', fetch: async () => new Response('<html>busy</html>', { status: 503 }) });
  await assert.rejects(odd.retrievePrice('price_1'), (e) => e instanceof StripeError && e.type === 'api_error' && e.status === 503);
});

test('a delayed payment (a bank debit) unlocks only when it succeeds', async (t) => {
  const { s, st } = await setup(t);
  const { c } = await signUp(s);
  const sid = await startCheckout(c, st);
  st.pay(sid, { payment_status: 'unpaid' });
  assert.equal((await webhook(s, 'checkout.session.completed', st.sessions.get(sid))).status, 200);
  assert.equal(purchases(s).length, 0);

  const back = await c.post('/api/billing/confirm', { sessionId: sid });
  assert.deepEqual(back.json, { category: 'b', until: null, pending: true });

  assert.equal((await webhook(s, 'checkout.session.async_payment_failed', st.sessions.get(sid))).status, 200);
  assert.equal(purchases(s).length, 0);
  st.sessions.get(sid).payment_status = 'paid';
  assert.equal((await webhook(s, 'checkout.session.async_payment_succeeded', st.sessions.get(sid))).status, 200);
  assert.equal(await opens(c, '/topics/b-05.html'), 200);
});

test('coming back from Checkout unlocks straight away, before the webhook; only for the buyer', async (t) => {
  const { s, st } = await setup(t);
  const { c } = await signUp(s);
  const sid = await startCheckout(c, st, 'a');

  const early = await c.post('/api/billing/confirm', { sessionId: sid });
  assert.deepEqual(early.json, { category: 'a', until: null, pending: false }, 'not paid yet');

  st.pay(sid);
  const other = await signUp(s);
  assert.equal((await other.c.post('/api/billing/confirm', { sessionId: sid })).status, 404);
  assert.equal(purchases(s).length, 0);

  const r = await c.post('/api/billing/confirm', { sessionId: sid });
  assert.equal(r.status, 200);
  assert.equal(r.json.category, 'a');
  assert.ok(r.json.until > Date.now() + 364 * DAY);
  assert.equal(await opens(c, '/topics/a-05.html'), 200);

  // The webhook arriving afterwards changes nothing.
  await webhook(s, 'checkout.session.completed', st.sessions.get(sid));
  assert.equal(purchases(s).length, 1);

  assert.equal((await c.post('/api/billing/confirm', { sessionId: 'cs_test_nope' })).status, 404);
  assert.equal((await c.post('/api/billing/confirm', { sessionId: '../v1/customers' })).status, 400);
  assert.equal((await s.client().post('/api/billing/confirm', { sessionId: sid })).status, 401);
});

test('buying again adds the time on top, with the same Stripe customer', async (t) => {
  const { s, st } = await setup(t);
  const { c, id } = await signUp(s);
  await webhook(s, 'checkout.session.completed', st.pay(await startCheckout(c, st)));
  const first = purchases(s)[0].expires_at;

  const sid2 = await startCheckout(c, st);
  const f = Object.fromEntries(st.creates()[1].form);
  assert.equal(f.customer, 'cus_' + id);
  assert.equal(f['customer_update[address]'], 'auto');
  assert.equal(f.customer_email, undefined);
  assert.equal(f.customer_creation, undefined);

  await webhook(s, 'checkout.session.completed', st.pay(sid2));
  const rows = purchases(s);
  assert.equal(rows.length, 2);
  assert.equal(rows[1].expires_at - first, 365 * DAY);
});

test('a customer deleted in Stripe is replaced by a new one at the next checkout', async (t) => {
  // Stripe's error names the field (param: customer); without it, its message still names the customer.
  for (const withoutParam of [false, true]) {
    const { s, st } = await setup(t);
    st.goneWithoutParam = withoutParam;
    const { c, id } = await signUp(s);
    s.db.prepare("UPDATE users SET stripe_customer = 'cus_gone' WHERE id = ?").run(id);
    st.goneCustomers.add('cus_gone');
    await startCheckout(c, st);
    const [a, b] = st.creates().map((x) => Object.fromEntries(x.form));
    assert.equal(a.customer, 'cus_gone');
    assert.equal(b.customer, undefined);
    assert.equal(b.customer_creation, 'always');
    assert.equal(s.db.prepare('SELECT stripe_customer FROM users WHERE id = ?').get(id).stripe_customer, null);
  }
});

test('a price missing in Stripe fails the checkout but keeps the buyer\'s Stripe customer', async (t) => {
  const { s, st } = await setup(t);
  const { c, id } = await signUp(s);
  s.db.prepare("UPDATE users SET stripe_customer = 'cus_kept' WHERE id = ?").run(id);
  delete st.prices.price_B1;
  t.mock.method(console, 'error', () => {});
  const r = await c.post('/api/billing/checkout', { category: 'b' });
  assert.equal(r.status, 502);
  assert.equal(r.json.error, 'checkout_failed');
  assert.equal(st.creates().length, 1, 'not tried again as a new customer');
  assert.equal(s.db.prepare('SELECT stripe_customer FROM users WHERE id = ?').get(id).stripe_customer, 'cus_kept');
});

test('a full refund ends access, a partial one does not; a dispute suspends it until won', async (t) => {
  const { s, st } = await setup(t);
  const { c } = await signUp(s);
  const paid = st.pay(await startCheckout(c, st));
  await webhook(s, 'checkout.session.completed', paid);
  const pi = paid.payment_intent;

  await webhook(s, 'charge.refunded', { object: 'charge', id: 'ch_1', payment_intent: pi, refunded: false, amount_refunded: 500 });
  assert.equal(await opens(c, '/topics/b-05.html'), 200, 'partial refund');

  await webhook(s, 'charge.dispute.created', { object: 'dispute', id: 'dp_1', payment_intent: pi, status: 'needs_response' });
  assert.equal(purchases(s)[0].status, 'disputed');
  assert.equal(await opens(c, '/topics/b-05.html'), 302);
  await webhook(s, 'charge.dispute.closed', { object: 'dispute', id: 'dp_1', payment_intent: pi, status: 'won' });
  assert.equal(await opens(c, '/topics/b-05.html'), 200, 'dispute won');

  await webhook(s, 'charge.refunded', { object: 'charge', id: 'ch_1', payment_intent: pi, refunded: true, amount_refunded: 1999 });
  assert.equal(purchases(s)[0].status, 'refunded');
  assert.equal(await opens(c, '/topics/b-05.html'), 302);
  // A refunded purchase is not brought back by a late or repeated completion event.
  await webhook(s, 'checkout.session.completed', paid);
  assert.equal(purchases(s).length, 1);
  assert.equal(await opens(c, '/topics/b-05.html'), 302);
});

test('a full refund reported before the payment itself still keeps the category closed', async (t) => {
  const { s, st } = await setup(t);
  const { c } = await signUp(s);
  const paid = st.pay(await startCheckout(c, st));
  await webhook(s, 'charge.refunded', { object: 'charge', id: 'ch_1', payment_intent: paid.payment_intent, refunded: true, amount_refunded: 1999 });
  // then Stripe's completion event, and the buyer coming back from Checkout
  await webhook(s, 'checkout.session.completed', paid);
  const back = await c.post('/api/billing/confirm', { sessionId: paid.id });
  assert.equal(back.status, 200);
  assert.equal(back.json.until, null);
  assert.deepEqual(purchases(s).map((p) => p.status), ['refunded']);
  assert.equal(await opens(c, '/topics/b-05.html'), 302);

  // a partial refund reported first does not stand in the way
  const paid2 = st.pay(await startCheckout(c, st));
  await webhook(s, 'charge.refunded', { object: 'charge', id: 'ch_2', payment_intent: paid2.payment_intent, refunded: false, amount_refunded: 500 });
  await webhook(s, 'checkout.session.completed', paid2);
  assert.deepEqual(purchases(s).map((p) => p.status), ['refunded', 'paid']);
  assert.equal(await opens(c, '/topics/b-05.html'), 200);
});

test('Checkout Sessions this site did not make, and events it does not use, are acknowledged and ignored', async (t) => {
  const { s } = await setup(t);
  const { id } = await signUp(s);
  const base = { object: 'checkout.session', id: 'cs_test_link', mode: 'payment', status: 'complete', payment_status: 'paid' };
  assert.equal((await webhook(s, 'checkout.session.completed', base)).status, 200);
  assert.equal((await webhook(s, 'checkout.session.completed', Object.assign({}, base, { client_reference_id: String(id), metadata: { user_id: String(id + 1), category: 'b' } }))).status, 200);
  assert.equal((await webhook(s, 'checkout.session.completed', Object.assign({}, base, { mode: 'subscription', client_reference_id: String(id), metadata: { user_id: String(id), category: 'b' } }))).status, 200);
  assert.equal((await webhook(s, 'customer.created', { object: 'customer', id: 'cus_1' })).status, 200);
  assert.equal(purchases(s).length, 0);
});

test('a price that is not tax-inclusive still works but is reported; an unreadable one shows no amount', async (t) => {
  const st = fakeStripe();
  st.prices.price_B1.tax_behavior = 'exclusive';
  delete st.prices.price_A1;
  const errors = [];
  t.mock.method(console, 'error', (m) => errors.push(String(m)));
  const s = await startServer(ENV, { fetch: st.fetch });
  t.after(s.close);
  const me = (await s.client().get('/api/auth/me')).json.billing.categories;
  assert.equal(me.b.price.taxBehavior, 'exclusive');
  assert.equal(me.a.price, null);
  assert.ok(errors.some((e) => /price_B1 has tax behaviour "exclusive"/.test(e)));
  assert.ok(errors.some((e) => /price_A1: No such price/.test(e)));
});
