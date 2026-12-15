'use strict';
// Starts the real server on a free port with a fresh in-memory database, and gives tests a small browser
// stand-in: it keeps cookies between requests and sends this site's Origin, as a page would.
const http = require('http');
const { load } = require('../server/config');
const { open } = require('../server/db');
const { createApp } = require('../server/app');

async function startServer(env = {}, { fetch } = {}) {
  const server = http.createServer();
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const base = 'http://127.0.0.1:' + server.address().port;
  const config = load(Object.assign({ PUBLIC_URL: base }, env));
  const db = open(':memory:');
  const app = createApp({ config, db, fetch });
  server.on('request', app.handle);
  return {
    base, config, db, app,
    client: () => new Client(base),
    close: () => new Promise((resolve) => { server.closeAllConnections(); server.close(() => { db.close(); resolve(); }); })
  };
}

class Client {
  constructor(base) {
    this.base = base;
    this.jar = new Map();
  }
  keep(res) {
    for (const c of res.headers.getSetCookie()) {
      const [pair, ...attrs] = c.split(';').map((s) => s.trim());
      const i = pair.indexOf('=');
      const k = pair.slice(0, i), v = pair.slice(i + 1);
      const age = attrs.find((a) => /^max-age=/i.test(a));
      if (!v || (age && Number(age.split('=')[1]) <= 0)) this.jar.delete(k);
      else this.jar.set(k, v);
    }
  }
  async req(method, path, body, headers = {}) {
    const h = Object.assign({ Origin: this.base }, headers);
    if (this.jar.size) h.Cookie = [...this.jar].map(([k, v]) => k + '=' + v).join('; ');
    let payload;
    if (body !== undefined) {
      payload = typeof body === 'string' ? body : JSON.stringify(body);
      if (!Object.keys(h).some((k) => k.toLowerCase() === 'content-type')) h['Content-Type'] = 'application/json';
    }
    const url = /^https?:/.test(path) ? path : this.base + path;
    const res = await fetch(url, { method, headers: h, body: payload, redirect: 'manual' });
    this.keep(res);
    const text = await res.text();
    let json = null;
    try { json = JSON.parse(text); } catch (e) { /* not JSON */ }
    return { status: res.status, headers: res.headers, json, text };
  }
  get(path, headers) { return this.req('GET', path, undefined, headers); }
  post(path, body, headers) { return this.req('POST', path, body === undefined ? {} : body, headers); }
  put(path, body, headers) { return this.req('PUT', path, body, headers); }
  patch(path, body, headers) { return this.req('PATCH', path, body, headers); }
}

// A user that passes every rule, with a counter so each test gets its own email.
let n = 0;
function newUser(over = {}) {
  n++;
  return Object.assign({
    firstName: 'Lucía', lastName: 'García Ortega', email: 'lucia' + n + '@example.com',
    password: 'orbit velvet mule 42', passwordConfirm: 'orbit velvet mule 42'
  }, over);
}

module.exports = { startServer, Client, newUser };
