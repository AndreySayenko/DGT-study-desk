'use strict';
// Small helpers for the API: errors, JSON in and out, cookies, security headers and the client's address.

// Thrown by a route to answer with an error. `code` is what the browser translates (see js/auth.js);
// `extra` is merged into the JSON body, for example { fields: { email: 'taken' } }.
class HttpError extends Error {
  constructor(status, code, extra) {
    super(code);
    this.status = status;
    this.code = code;
    this.extra = extra || null;
  }
}

function sendJson(res, status, obj) {
  if (status === 204 || obj === undefined) {
    res.writeHead(status, { 'Cache-Control': 'no-store' });
    return res.end();
  }
  const body = JSON.stringify(obj);
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Content-Length': Buffer.byteLength(body),
    'Cache-Control': 'no-store'
  });
  res.end(body);
}

function redirect(res, location) {
  res.writeHead(302, { Location: location, 'Cache-Control': 'no-store' });
  res.end();
}

// The request body as a JSON object ({} when empty). Bodies over `limit` bytes are refused unread.
async function readJson(req, limit = 16 * 1024) {
  const text = (await readRaw(req, limit)).toString('utf8');
  if (!text.trim()) return {};
  let v;
  try { v = JSON.parse(text); } catch (e) { throw new HttpError(400, 'bad_json'); }
  if (!v || typeof v !== 'object' || Array.isArray(v)) throw new HttpError(400, 'bad_json');
  return v;
}

// The request body as the exact bytes sent (a Buffer): what a webhook signature is computed over.
function readRaw(req, limit = 16 * 1024) {
  return new Promise((resolve, reject) => {
    if (Number(req.headers['content-length']) > limit) { req.resume(); return reject(new HttpError(413, 'too_large')); }
    const chunks = [];
    let size = 0, done = false;
    req.on('data', (c) => {
      if (done) return;
      size += c.length;
      if (size > limit) { done = true; return reject(new HttpError(413, 'too_large')); }
      chunks.push(c);
    });
    req.on('end', () => {
      if (done) return;
      done = true;
      resolve(Buffer.concat(chunks));
    });
    req.on('error', (e) => { if (!done) { done = true; reject(e); } });
  });
}

function parseCookies(header) {
  const out = Object.create(null);
  String(header || '').split(';').forEach((part) => {
    const i = part.indexOf('=');
    if (i < 0) return;
    const k = part.slice(0, i).trim(), v = part.slice(i + 1).trim();
    if (!k || k in out) return;
    try { out[k] = decodeURIComponent(v); } catch (e) { out[k] = v; }
  });
  return out;
}

// Adds a Set-Cookie header, keeping any set before. All our cookies are HttpOnly, SameSite=Lax and site-wide.
function setCookie(res, name, value, { maxAge, secure } = {}) {
  let s = name + '=' + encodeURIComponent(value) + '; Path=/; HttpOnly; SameSite=Lax';
  if (maxAge !== undefined) s += '; Max-Age=' + Math.max(0, Math.floor(maxAge));
  if (secure) s += '; Secure';
  const prev = res.getHeader('Set-Cookie');
  res.setHeader('Set-Cookie', (prev ? [].concat(prev) : []).concat(s));
}

// Pages may load scripts only from this site; styles and fonts also from Google Fonts. Inline style
// attributes are allowed because the figures and progress meters use them; inline scripts are not.
const CSP = [
  "default-src 'self'",
  "script-src 'self'",
  "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
  "font-src 'self' https://fonts.gstatic.com",
  "img-src 'self' data:",
  "connect-src 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
  "base-uri 'self'",
  "object-src 'none'"
].join('; ');

function securityHeaders(res, { https, html }) {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  if (https) res.setHeader('Strict-Transport-Security', 'max-age=31536000');
  if (html) {
    res.setHeader('Content-Security-Policy', CSP);
    res.setHeader('X-Frame-Options', 'DENY');
  }
}

function clientIp(req, header) {
  const fwd = header && req.headers[header];
  if (typeof fwd === 'string' && fwd.trim()) return fwd.split(',')[0].trim();
  return req.socket.remoteAddress || '';
}

// True when a state-changing request comes from a page of this site. Browsers always send Origin with
// fetch() POST/PUT/PATCH/DELETE, and another site cannot fake it. Locally, any address of this server
// counts (localhost, 127.0.0.1, …), since the page may be opened under either.
function sameOrigin(req, config) {
  const origin = req.headers.origin;
  if (!origin) return false;
  if (origin === config.publicUrl) return true;
  if (config.prod) return false;
  try { return new URL(origin).host === req.headers.host; } catch (e) { return false; }
}

module.exports = { HttpError, sendJson, redirect, readJson, readRaw, parseCookies, setCookie, securityHeaders, clientIp, sameOrigin, CSP };
