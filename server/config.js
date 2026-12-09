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

module.exports = { load };
