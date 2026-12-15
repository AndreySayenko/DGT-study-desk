'use strict';
// The few Stripe API calls the site makes, over plain HTTPS with Node's fetch (no package), and the check
// that a webhook really comes from Stripe. Every call names the API version it was written for, so a newer
// default version on the Stripe account cannot change the answers under us.
const crypto = require('crypto');

const API = 'https://api.stripe.com';
const VERSION = '2026-11-18.endive';
const TOLERANCE_S = 300;   // a signed webhook older (or newer) than 5 minutes is refused, as Stripe's libraries do

class StripeError extends Error {
  constructor(status, type, message, code, param) {
    super(message);
    this.status = status;   // 0 when Stripe could not be reached, or its answer broke off
    this.type = type;       // e.g. invalid_request_error, api_error, network
    this.code = code || null;
    this.param = param || null;   // the request field the error is about, e.g. customer
  }
}

// Stripe takes form-encoded bodies, nested with brackets: line_items[0][price]=price_…
function encode(params) {
  const out = new URLSearchParams();
  (function walk(value, key) {
    if (value === undefined || value === null) return;
    if (Array.isArray(value)) value.forEach((v, i) => walk(v, key + '[' + i + ']'));
    else if (typeof value === 'object') Object.keys(value).forEach((k) => walk(value[k], key ? key + '[' + k + ']' : k));
    else out.append(key, String(value));
  })(params, '');
  return out.toString();
}

function createStripe({ secretKey, fetch }) {
  async function request(method, path, params, { idempotencyKey } = {}) {
    const headers = { Authorization: 'Bearer ' + secretKey, 'Stripe-Version': VERSION };
    const form = params ? encode(params) : '';
    let url = API + path, body;
    if (method === 'GET') url += form ? '?' + form : '';
    else {
      headers['Content-Type'] = 'application/x-www-form-urlencoded';
      // The same key on a retry makes Stripe answer with the first result instead of doing it twice.
      headers['Idempotency-Key'] = idempotencyKey || crypto.randomUUID();
      body = form;
    }
    let res;
    try {
      res = await fetch(url, { method, headers, body, signal: AbortSignal.timeout(20000) });
    } catch (e) {
      throw new StripeError(0, 'network', 'Stripe could not be reached: ' + e.message);
    }
    // An answer that breaks off (or times out) while it is read leaves it unknown whether Stripe did it:
    // that is a network error, like no answer at all, not Stripe's error.
    let text;
    try { text = await res.text(); } catch (e) {
      throw new StripeError(0, 'network', 'Stripe\'s answer (HTTP ' + res.status + ') broke off: ' + e.message);
    }
    let data = null;
    try { data = JSON.parse(text); } catch (e) { /* not JSON */ }
    if (!res.ok || !data) {
      const err = (data && data.error) || {};
      throw new StripeError(res.status, err.type || 'api_error', err.message || 'Stripe answered HTTP ' + res.status, err.code, err.param);
    }
    return data;
  }

  return {
    // opts.idempotencyKey: send the same key again on a retry, and Stripe returns the session it made first.
    createCheckoutSession: (params, opts) => request('POST', '/v1/checkout/sessions', params, opts),
    retrieveCheckoutSession: (id) => request('GET', '/v1/checkout/sessions/' + encodeURIComponent(id)),
    retrievePrice: (id) => request('GET', '/v1/prices/' + encodeURIComponent(id))
  };
}

// The event a webhook request carries, once its Stripe-Signature header is proved to come from Stripe:
//   Stripe-Signature: t=<unix time>,v1=<hex HMAC-SHA256 of "<t>.<raw body>" keyed with the endpoint secret>
// There may be several v1 entries (while a secret is being rolled); one matching is enough. Throws otherwise.
function verifyWebhook(raw, header, secret, now = Date.now()) {
  let t = NaN;
  const sigs = [];
  String(header || '').split(',').forEach((part) => {
    const i = part.indexOf('=');
    if (i < 0) return;
    const k = part.slice(0, i).trim(), v = part.slice(i + 1).trim();
    if (k === 't') t = Number(v);
    else if (k === 'v1' && /^[0-9a-f]{64}$/.test(v)) sigs.push(Buffer.from(v, 'hex'));
  });
  if (!Number.isInteger(t) || !sigs.length) throw new Error('no usable Stripe-Signature header');
  if (Math.abs(now / 1000 - t) > TOLERANCE_S) throw new Error('webhook timestamp outside the tolerance');
  const expected = crypto.createHmac('sha256', secret).update(t + '.').update(raw).digest();
  if (!sigs.some((s) => crypto.timingSafeEqual(s, expected))) throw new Error('webhook signature does not match');
  const event = JSON.parse(raw.toString('utf8'));
  if (!event || typeof event !== 'object' || typeof event.type !== 'string') throw new Error('not a Stripe event');
  return event;
}

module.exports = { createStripe, verifyWebhook, encode, StripeError, API, VERSION };
