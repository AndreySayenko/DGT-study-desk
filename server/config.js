'use strict';
// Settings, read once at start-up from environment variables. .env.example lists them all, and `npm start`
// also reads a .env file when there is one. Nothing has to be set to run the site on this computer.
const crypto = require('crypto');
const path = require('path');

const ROOT = path.join(__dirname, '..');

function load(env = process.env) {
  const prod = env.NODE_ENV === 'production';

  const port = env.PORT === undefined || env.PORT === '' ? 5173 : Number(env.PORT);
  if (!Number.isInteger(port) || port < 0 || port > 65535) throw new Error('PORT must be a port number, not "' + env.PORT + '"');

  let publicUrl;
  try { publicUrl = new URL(env.PUBLIC_URL || 'http://localhost:' + port); } catch (e) { throw new Error('PUBLIC_URL is not a URL: "' + env.PUBLIC_URL + '"'); }
  if (prod && publicUrl.protocol !== 'https:') throw new Error('PUBLIC_URL must start with https:// when NODE_ENV=production');

  let sessionSecret = env.SESSION_SECRET || '';
  if (!sessionSecret) {
    if (prod) throw new Error('Set SESSION_SECRET (at least 32 random characters) when NODE_ENV=production');
    // Fine locally: it only signs the cookie that lives for the 10 minutes of a Google sign-in.
    sessionSecret = crypto.randomBytes(32).toString('hex');
  } else if (sessionSecret.length < 32) throw new Error('SESSION_SECRET must be at least 32 characters long');

  const clientId = env.GOOGLE_CLIENT_ID || '', clientSecret = env.GOOGLE_CLIENT_SECRET || '';
  if (!clientId !== !clientSecret) throw new Error('Set both GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET, or neither');

  return {
    payments: payments(env, prod),
    prod,
    port,
    hosts: env.HOST ? [env.HOST] : ['127.0.0.1', '::1'],
    root: ROOT,
    publicUrl: publicUrl.origin,
    // Secure cookies need https; on http://localhost they would be dropped by some browsers.
    secureCookies: publicUrl.protocol === 'https:',
    dbPath: env.DB_PATH || path.join(ROOT, 'data', 'app.db'),
    sessionSecret,
    google: clientId ? { clientId, clientSecret } : null,
    // Behind a hosting proxy every request comes from the proxy; this names the header holding the real
    // client address (for example fly-client-ip). Left empty, the socket address is used.
    ipHeader: (env.TRUST_PROXY || '').toLowerCase()
  };
}

// Paid access through Stripe (server/billing.js). Off unless PAYMENTS=on: then the Stripe settings are
// ignored, even when they are set, and every topic but Topic 1 needs only a sign-in, as before. Turning it
// off keeps the code, the purchases table and its records. On, a category with a price needs a purchase too;
// a category without one stays open to every signed-in user.
function payments(env, prod) {
  const sw = (env.PAYMENTS || 'off').toLowerCase();
  if (sw !== 'on' && sw !== 'off') throw new Error('PAYMENTS must be "on" or "off", not "' + env.PAYMENTS + '"');
  if (sw === 'off') return null;
  const key = env.STRIPE_SECRET_KEY || '', hook = env.STRIPE_WEBHOOK_SECRET || '';
  const prices = {};
  if (env.STRIPE_PRICE_B) prices.b = env.STRIPE_PRICE_B;
  if (env.STRIPE_PRICE_A) prices.a = env.STRIPE_PRICE_A;
  if (env.STRIPE_PRICE_AM) prices.am = env.STRIPE_PRICE_AM;
  if (!key) throw new Error('PAYMENTS=on needs STRIPE_SECRET_KEY, a Stripe restricted key (rk_…)');
  const m = /^(rk|sk)_(test|live)_[A-Za-z0-9]+$/.exec(key);
  if (!m) throw new Error('STRIPE_SECRET_KEY must be a Stripe restricted key (rk_…) or secret key (sk_…)');
  const live = m[2] === 'live';
  if (live && !prod) throw new Error('STRIPE_SECRET_KEY is a live key: use a test or sandbox key unless NODE_ENV=production');
  if (!/^whsec_[A-Za-z0-9]+$/.test(hook)) throw new Error('Set STRIPE_WEBHOOK_SECRET (whsec_…), the signing secret of the webhook endpoint');
  if (!Object.keys(prices).length) throw new Error('Set STRIPE_PRICE_B, STRIPE_PRICE_A and/or STRIPE_PRICE_AM (price_…), the price of each category');
  for (const [cat, id] of Object.entries(prices)) {
    if (!/^price_[A-Za-z0-9]+$/.test(id)) throw new Error('STRIPE_PRICE_' + cat.toUpperCase() + ' must be a Stripe price id (price_…)');
  }
  const days = env.ACCESS_DAYS === undefined || env.ACCESS_DAYS === '' ? 365 : Number(env.ACCESS_DAYS);
  if (!Number.isInteger(days) || days < 1 || days > 3650) throw new Error('ACCESS_DAYS must be a whole number of days from 1 to 3650');
  return { secretKey: key, webhookSecret: hook, prices, accessDays: days, live };
}

module.exports = { load };
