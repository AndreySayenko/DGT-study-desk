'use strict';
// Paid access with Stripe. Each licence category is bought separately, with one payment (no subscription),
// and opens that category's topics for ACCESS_DAYS; buying again adds the same time on top. Payment happens
// on Stripe's hosted Checkout page, and Stripe Tax works out the VAT (the prices include it).
//
// Access is given when Stripe confirms the payment, by whichever arrives first: the webhook
// (POST /api/stripe/webhook), or the buyer coming back from Checkout (POST /api/billing/confirm). Both run
// fulfil(), which records a payment once however often it is reported. Never only the return page: a buyer
// may pay and close the tab, and some payment methods confirm days later. A full refund or a dispute takes
// the access away again; a dispute that is won gives it back.
const { HttpError, sendJson, readJson, readRaw } = require('./http');
const { createStripe, verifyWebhook } = require('./stripe');
const { safeReturn } = require('./google');

const MINUTE = 60 * 1000, DAY = 24 * 60 * MINUTE;
const PRICE_TTL = 10 * MINUTE;          // how long a price read from Stripe is shown before asking again
const PRICE_WAIT = 2500;                // /api/auth/me waits this long for a price it has never read
const CATEGORY = /^[a-z]{1,2}$/;            // b, a, am
const SESSION_ID = /^cs_(?:test|live)_[A-Za-z0-9]{1,250}$/;
// Labels these Checkout Sessions in the Stripe Dashboard, to compare this checkout with any other later.
const INTEGRATION = 'dgt-category-pass-hqzmwkta';
// Checkout's languages among the site's. Ukrainian is not one of them, so Stripe goes by the browser's.
const CHECKOUT_LOCALES = new Set(['en', 'es']);

function createBilling(ctx) {
  const { config, db, store, limits } = ctx;
  const pay = config.payments;
  const stripe = pay ? createStripe({ secretKey: pay.secretKey, fetch: ctx.fetch }) : null;
  const q = {
    until: db.prepare("SELECT MAX(expires_at) AS until FROM purchases WHERE user_id = ? AND category = ? AND status = 'paid'"),
    anyActive: db.prepare("SELECT 1 FROM purchases WHERE user_id = ? AND status = 'paid' AND expires_at > ? LIMIT 1"),
    bySession: db.prepare('SELECT * FROM purchases WHERE checkout_session = ?'),
    insert: db.prepare(`INSERT INTO purchases (user_id, category, checkout_session, payment_intent, amount_total, amount_tax,
      currency, status, expires_at, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`),
    refund: db.prepare("UPDATE purchases SET status = 'refunded', updated_at = ? WHERE payment_intent = ? AND status <> 'refunded'"),
    noteRefund: db.prepare('INSERT OR IGNORE INTO refunds (payment_intent, refunded_at) VALUES (?, ?)'),
    wasRefunded: db.prepare('SELECT 1 FROM refunds WHERE payment_intent = ?'),
    dispute: db.prepare("UPDATE purchases SET status = 'disputed', updated_at = ? WHERE payment_intent = ? AND status = 'paid'"),
    disputeWon: db.prepare("UPDATE purchases SET status = 'paid', updated_at = ? WHERE payment_intent = ? AND status = 'disputed'"),
    setCustomer: db.prepare('UPDATE users SET stripe_customer = ? WHERE id = ? AND stripe_customer IS NULL'),
    dropCustomer: db.prepare('UPDATE users SET stripe_customer = NULL WHERE id = ?')
  };

  // ------------------------------------------------------------------ who may open what
  // When the user's access to a category ends (ms since 1970), or 0 when they have none now.
  function until(userId, cat) {
    const r = q.until.get(userId, cat), u = (r && r.until) || 0;
    return u > Date.now() ? u : 0;
  }
  // Whether a signed-in user may open the private files of a category. `cat` is null for a private file
  // that belongs to no known category: any current purchase opens it.
  function hasAccess(user, cat) {
    if (!pay) return true;
    if (cat === null) return !!q.anyActive.get(user.id, Date.now());
    if (!pay.prices[cat]) return true;   // a category without a price needs only a sign-in
    return until(user.id, cat) > 0;
  }

  // ------------------------------------------------------------------ prices, read from Stripe
  const prices = new Map();   // price id → { value: {amount, currency, taxBehavior} | null, at, loading }
  function describe(id, p) {
    if (!p.active || p.type !== 'one_time' || typeof p.unit_amount !== 'number') {
      console.error('Stripe price ' + id + ' is not an active one-time price with a fixed amount. Check STRIPE_PRICE_*.');
      return null;
    }
    if (p.tax_behavior !== 'inclusive') {
      console.error('Stripe price ' + id + ' has tax behaviour "' + p.tax_behavior + '": the site shows prices with VAT included, ' +
        'so set it to "inclusive" (Stripe Dashboard > the product > the price), or VAT is added on top at checkout.');
    }
    return { amount: p.unit_amount, currency: p.currency, taxBehavior: p.tax_behavior };
  }
  function price(id) {
    let e = prices.get(id);
    if (!e) prices.set(id, e = { value: null, at: 0, loading: null });
    if (Date.now() - e.at < PRICE_TTL) return Promise.resolve(e.value);
    if (!e.loading) {
      e.loading = stripe.retrievePrice(id).then((p) => {
        e.value = describe(id, p);
        e.at = Date.now();
      }, (err) => {
        console.error('Stripe price ' + id + ': ' + err.message);
        e.at = Date.now() - PRICE_TTL + MINUTE;   // ask again in a minute, showing the last price known meanwhile
      }).then(() => { e.loading = null; return e.value; });
    }
    return e.loading;
  }
  function soon(p, ms, fallback) {
    let timer;
    return Promise.race([p, new Promise((resolve) => { timer = setTimeout(() => resolve(fallback()), ms); })]).finally(() => clearTimeout(timer));
  }

  // What the pages need to know: each category with a price, what it costs and, for a signed-in user, until
  // when they have it. null when payments are off.
  async function summary(user) {
    if (!pay) return null;
    const cats = Object.keys(pay.prices);
    const values = await Promise.all(cats.map((c) => {
      const id = pay.prices[c];
      return soon(price(id), PRICE_WAIT, () => (prices.get(id) || {}).value || null);
    }));
    const categories = {};
    cats.forEach((c, i) => { categories[c] = { price: values[i], until: user ? until(user.id, c) || null : null }; });
    return { accessDays: pay.accessDays, test: !pay.live, categories };
  }

  // ------------------------------------------------------------------ recording a payment
  // Gives access for a Checkout Session that Stripe reports as paid. Safe to run any number of times, also
  // at once from the webhook and the return page: the session id is UNIQUE. Returns the purchase, or null
  // when the session is not paid (yet), or is not one this site made.
  function fulfil(s) {
    if (!s || s.object !== 'checkout.session' || s.mode !== 'payment') return null;
    // Some payment methods (bank debits) complete the session first and pay days later:
    // checkout.session.async_payment_succeeded then brings the session back, paid.
    if (s.payment_status !== 'paid' && s.payment_status !== 'no_payment_required') return null;
    const md = s.metadata || {};
    const userId = Number(md.user_id), cat = md.category;
    if (!Number.isSafeInteger(userId) || String(userId) !== s.client_reference_id || !CATEGORY.test(cat || '')) return null;
    return store.tx(() => {
      const had = q.bySession.get(s.id);
      if (had) return had;
      if (!store.userById(userId)) {
        console.error('Checkout ' + s.id + ' was paid for account ' + userId + ', which no longer exists. Refund it in the Stripe Dashboard.');
        return null;
      }
      const now = Date.now();
      const from = Math.max(now, until(userId, cat));   // buying again before the end adds on top
      const tax = s.total_details && typeof s.total_details.amount_tax === 'number' ? s.total_details.amount_tax : null;
      const pi = typeof s.payment_intent === 'string' ? s.payment_intent : null;
      // A full refund reported before this payment: recorded, but it opens nothing.
      const status = pi && q.wasRefunded.get(pi) ? 'refunded' : 'paid';
      q.insert.run(userId, cat, s.id, pi, typeof s.amount_total === 'number' ? s.amount_total : null, tax, s.currency || null,
        status, from + pay.accessDays * DAY, now, now);
      if (typeof s.customer === 'string') q.setCustomer.run(s.customer, userId);
      return q.bySession.get(s.id);
    });
  }

  // ------------------------------------------------------------------ routes
  function payments() {
    if (!pay) throw new HttpError(404, 'payments_off');
  }

  // POST /api/billing/checkout { category, return, lang } → { url }: the Stripe Checkout page to send the
  // browser to. `return` is the page to go back to afterwards (a path on this site).
  async function checkout(req, res) {
    const u = ctx.requireUser(req, res);
    payments();
    const body = await readJson(req);
    const cat = body.category;
    if (typeof cat !== 'string' || !Object.hasOwn(pay.prices, cat)) throw new HttpError(400, 'bad_category');
    const key = 'u' + u.id, wait = limits.checkout.wait(key);
    if (wait) throw new HttpError(429, 'rate_limited', { retryAfter: Math.ceil(wait / 1000) });
    limits.checkout.hit(key);

    const back = config.publicUrl + '/account.html?return=' + encodeURIComponent(safeReturn(body.return));
    const meta = { user_id: String(u.id), category: cat };
    const params = {
      mode: 'payment',
      line_items: [{ price: pay.prices[cat], quantity: 1 }],
      // VAT from the buyer's address and the seller's tax registrations (Stripe Dashboard > Tax).
      automatic_tax: { enabled: true },
      client_reference_id: String(u.id),
      metadata: meta,
      payment_intent_data: { metadata: meta },   // so refunds and disputes in the Dashboard show whose it is
      locale: CHECKOUT_LOCALES.has(body.lang) ? body.lang : 'auto',
      // Stripe fills in {CHECKOUT_SESSION_ID}; the account page confirms the payment with it.
      success_url: back + '&paid=' + cat + '&session_id={CHECKOUT_SESSION_ID}',
      cancel_url: back + '&buy=' + cat + '&cancelled=1',
      integration_identifier: INTEGRATION
    };
    const asNew = () => { params.customer_email = u.email; params.customer_creation = 'always'; };
    // A returning buyer keeps one Stripe customer; Checkout updates its address for the VAT.
    if (u.stripe_customer) Object.assign(params, { customer: u.stripe_customer, customer_update: { address: 'auto' } });
    else asNew();

    let s;
    try {
      s = await stripe.createCheckoutSession(params);
    } catch (e) {
      const goneCustomer = e.code === 'resource_missing' && (e.param === 'customer' || /^No such customer\b/.test(e.message));
      if (u.stripe_customer && goneCustomer) {
        // The customer was deleted in the Dashboard: start again with a new one. (Something else missing,
        // such as the price, is not the customer's fault: it keeps its link.)
        q.dropCustomer.run(u.id);
        delete params.customer; delete params.customer_update; asNew();
        try { s = await stripe.createCheckoutSession(params); } catch (e2) { e = e2; }
      }
      if (!s) {
        console.error('Stripe Checkout for account ' + u.id + ': ' + e.message);
        throw new HttpError(502, 'checkout_failed');
      }
    }
    sendJson(res, 200, { url: s.url });
  }

  // POST /api/billing/confirm { sessionId } → { category, until, pending }: run by the account page when
  // Stripe sends the buyer back, so access opens straight away even if the webhook is late.
  async function confirm(req, res) {
    const u = ctx.requireUser(req, res);
    payments();
    const { sessionId } = await readJson(req);
    if (typeof sessionId !== 'string' || !SESSION_ID.test(sessionId)) throw new HttpError(400, 'bad_session');
    let s;
    try {
      s = await stripe.retrieveCheckoutSession(sessionId);
    } catch (e) {
      if (e.status === 404) throw new HttpError(404, 'not_found');
      console.error('Stripe Checkout ' + sessionId + ': ' + e.message);
      throw new HttpError(502, 'stripe_unavailable');
    }
    if (s.client_reference_id !== String(u.id)) throw new HttpError(404, 'not_found');   // someone else's
    fulfil(s);
    const cat = s.metadata && CATEGORY.test(s.metadata.category || '') ? s.metadata.category : null;
    sendJson(res, 200, {
      category: cat,
      until: cat ? until(u.id, cat) || null : null,
      pending: s.status === 'complete' && s.payment_status === 'unpaid'
    });
  }

  // POST /api/stripe/webhook: events from Stripe, sent to the endpoint set up in the Dashboard (see README).
  // Answered 200 once handled, and for events we don't use; an error makes Stripe send the event again later.
  async function webhook(req, res) {
    if (!pay) throw new HttpError(404, 'not_found');
    const raw = await readRaw(req, 1024 * 1024);
    let event;
    try {
      event = verifyWebhook(raw, req.headers['stripe-signature'], pay.webhookSecret);
    } catch (e) {
      throw new HttpError(400, 'bad_signature');
    }
    const o = (event.data && event.data.object) || {};
    const pi = typeof o.payment_intent === 'string' ? o.payment_intent : null;
    const now = Date.now();
    switch (event.type) {
      case 'checkout.session.completed':
      case 'checkout.session.async_payment_succeeded':
        fulfil(o);
        break;
      case 'checkout.session.async_payment_failed':
        console.log('Checkout ' + o.id + ': the delayed payment failed, so no access was given.');
        break;
      case 'charge.refunded':
        // Only a full refund ends access; a partial one (a goodwill discount, say) leaves it. Noted apart too,
        // in case Stripe reports it before the payment (fulfil then records the purchase as refunded).
        if (o.refunded && pi) { q.noteRefund.run(pi, now); q.refund.run(now, pi); }
        break;
      case 'charge.dispute.created':
        if (pi) q.dispute.run(now, pi);
        break;
      case 'charge.dispute.closed':
        if (o.status === 'won' && pi) q.disputeWon.run(now, pi);
        break;
    }
    sendJson(res, 200, { received: true });
  }

  // Reads the prices once at start-up, so the first visitor doesn't wait for Stripe.
  function warm() {
    if (pay) Object.values(pay.prices).forEach((id) => { price(id); });
  }

  return { hasAccess, summary, fulfil, checkout, confirm, webhook, warm };
}

module.exports = { createBilling, INTEGRATION };
