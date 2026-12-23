'use strict';
// The server as a whole: database set-up, which files are served, security headers, and the checks every
// API request goes through.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { open } = require('../server/db');
const { load } = require('../server/config');
const { startServer, newUser } = require('./helpers');

test('the database is created with every table and opens again without re-running migrations', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dgt-db-'));
  const file = path.join(dir, 'nested', 'app.db');
  try {
    let db = open(file);
    const tables = db.prepare("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name").all().map((r) => r.name);
    assert.deepEqual(tables, ['identities', 'progress', 'purchases', 'refunds', 'sessions', 'users']);
    assert.equal(db.prepare('PRAGMA user_version').get().user_version, 3);
    db.close();
    db = open(file);
    assert.equal(db.prepare('PRAGMA user_version').get().user_version, 3);
    db.close();
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
});

test('settings: production needs https and a session secret; Google needs both values', () => {
  assert.throws(() => load({ NODE_ENV: 'production', PUBLIC_URL: 'http://example.com', SESSION_SECRET: 'x'.repeat(32) }), /https/);
  assert.throws(() => load({ NODE_ENV: 'production', PUBLIC_URL: 'https://example.com' }), /SESSION_SECRET/);
  assert.throws(() => load({ SESSION_SECRET: 'too short' }), /32/);
  assert.throws(() => load({ GOOGLE_CLIENT_ID: 'id-only' }), /both/);
  const c = load({ NODE_ENV: 'production', PUBLIC_URL: 'https://example.com/', SESSION_SECRET: 'x'.repeat(32) });
  assert.equal(c.publicUrl, 'https://example.com');
  assert.equal(c.secureCookies, true);
  assert.equal(load({}).secureCookies, false);
});

test('static files: pages get a strict CSP; server code, data, tests and dotfiles are never served', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();

  const home = await c.get('/');
  assert.equal(home.status, 200);
  assert.match(home.headers.get('content-type'), /text\/html/);
  assert.match(home.headers.get('content-security-policy'), /script-src 'self'/);
  assert.equal(home.headers.get('x-frame-options'), 'DENY');
  assert.equal(home.headers.get('x-content-type-options'), 'nosniff');

  const js = await c.get('/js/shared.js');
  assert.equal(js.status, 200);
  assert.equal(js.headers.get('content-security-policy'), null);

  for (const p of ['/server.js', '/server/app.js', '/data/app.db', '/test/helpers.js', '/.gitignore', '/.env', '/.git/config', '/progress/progress.json']) {
    assert.equal((await c.get(p)).status, 404, p);
  }
  assert.notEqual((await c.get('/%2e%2e/%2e%2e/etc/passwd')).status, 200);
  assert.equal((await c.post('/index.html', {})).status, 405);
});

test('study materials are served only to someone signed in, except Topic 1 of each category', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  const pdfs = fs.readdirSync(path.join(__dirname, '..', 'pdf'));
  const pdf = (re) => '/pdf/' + pdfs.find((f) => re.test(f));

  // signed out: a topic page goes to sign-in and comes back; its questions and the PDFs are refused
  const page = await c.get('/topics/b-02.html?x=1');
  assert.equal(page.status, 302);
  assert.equal(page.headers.get('location'), '/login.html?return=' + encodeURIComponent('/topics/b-02.html?x=1'));
  assert.equal(page.headers.get('cache-control'), 'no-store');
  for (const p of ['/js/topics/b-02.js', '/js/topics/a-13.js', pdf(/^DGT_Topic2_/), pdf(/^DGT_Topic10_/), pdf(/^DGT_A_Topic13_/),
    '/js/../js/topics/a-02.js', '/JS/Topics/b-02.js', '/js/topics/%62-02.js', '/js/topics/b-010.js',
    // only the exact spelling of Topic 1 is free, not another spelling of the number 1
    '/js/topics/b-001.js', '/js/topics/a-1.js', '/pdf/DGT_Topic01_Definitions_EN_v1.pdf', '/pdf/DGT_A_Topic001_Definitions_EN_v1.pdf',
    '/js/topics/am-02.js', '/pdf/DGT_AM_Topic2_UseOfRoad_EN_v1.pdf', '/js/topics/am-001.js']) {
    assert.equal((await c.get(p)).status, 401, p);
  }
  assert.equal((await c.get('/TOPICS/b-13.html')).status, 302);
  assert.equal((await c.get('/topics/b-001.html')).status, 302);
  // open to everyone: Topic 1 of each category (page, questions, PDFs), the main screen, the account
  // pages and the shared scripts
  for (const p of ['/topics/b-01.html', '/topics/a-01.html', '/js/topics/b-01.js', '/js/topics/a-01.js',
    '/topics/am-01.html', '/js/topics/am-01.js', pdf(/^DGT_AM_Topic1_.*_ES_/),
    pdf(/^DGT_Topic1_.*_EN_/), pdf(/^DGT_A_Topic1_.*_UK_/),
    '/', '/index.html', '/login.html', '/register.html', '/js/shared.js', '/js/catalog.js', '/css/styles.css']) {
    assert.equal((await c.get(p)).status, 200, p);
  }
  assert.equal((await c.get('/topics/b-01.html')).headers.get('vary'), null);

  // signed in: everything, and no shared cache may keep it
  assert.equal((await c.post('/api/auth/register', newUser())).status, 201);
  const ok = await c.get('/topics/b-02.html');
  assert.equal(ok.status, 200);
  assert.equal(ok.headers.get('cache-control'), 'private, no-cache');
  assert.equal(ok.headers.get('vary'), 'Cookie');
  assert.equal((await c.get('/js/topics/b-02.js')).status, 200);
  assert.equal((await c.get(pdf(/^DGT_A_Topic13_/))).status, 200);

  // signed out again: refused again
  assert.equal((await c.post('/api/auth/logout')).status, 204);
  assert.equal((await c.get('/js/topics/b-02.js')).status, 401);
});

test('API requests that change data must come from this site, as JSON', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();

  const missing = await c.get('/api/nothing-here');
  assert.equal(missing.status, 404);
  assert.deepEqual(missing.json, { error: 'not_found' });
  assert.equal(missing.headers.get('cache-control'), 'no-store');

  assert.equal((await c.post('/api/auth/login', {}, { Origin: 'https://evil.example' })).json.error, 'bad_origin');
  assert.equal((await c.req('POST', '/api/auth/login', '{}', { Origin: '' })).status, 403);
  const form = await c.req('POST', '/api/auth/login', 'email=a&password=b', { 'Content-Type': 'application/x-www-form-urlencoded' });
  assert.equal(form.status, 415);
  assert.equal(form.json.error, 'json_only');
});
