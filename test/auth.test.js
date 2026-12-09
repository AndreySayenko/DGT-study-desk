'use strict';
// Sign-up, sign-in, sign-out and sessions with an email address and a password.
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('crypto');
const { startServer, newUser } = require('./helpers');
const { open } = require('../server/db');
const { createSessions } = require('../server/sessions');

test('register creates the account, signs it in, and stores only an Argon2id hash', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  const u = newUser({ email: 'Lucia.Reg@Example.com' });

  const r = await c.post('/api/auth/register', u);
  assert.equal(r.status, 201);
  assert.deepEqual(r.json.user, {
    id: r.json.user.id, firstName: 'Lucía', lastName: 'García Ortega', email: 'Lucia.Reg@Example.com',
    emailVerified: false, hasPassword: true, providers: [], needsProfile: false
  });
  const set = r.headers.getSetCookie()[0];
  assert.match(set, /^dgt_sid=[A-Za-z0-9_-]{43}; Path=\/; HttpOnly; SameSite=Lax; Max-Age=2592000$/);

  const row = s.db.prepare('SELECT * FROM users WHERE id = ?').get(r.json.user.id);
  assert.equal(row.email_norm, 'lucia.reg@example.com');
  assert.match(row.password_hash, /^\$argon2id\$/);
  assert.ok(!JSON.stringify(row).includes(u.password));
  assert.ok(!r.text.includes('argon2'));

  // the session is stored as a hash of the cookie's token, not the token
  const token = c.jar.get('dgt_sid');
  const sess = s.db.prepare('SELECT * FROM sessions').all();
  assert.equal(sess.length, 1);
  assert.equal(sess[0].token_hash, crypto.createHash('sha256').update(token).digest('hex'));

  const me = await c.get('/api/auth/me');
  assert.equal(me.json.user.email, 'Lucia.Reg@Example.com');
  assert.equal(me.json.google, false);
});

test('register refuses invalid fields and an email that already has an account, in any case', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();

  const bad = await c.post('/api/auth/register', { firstName: '', lastName: 'X', email: 'nope', password: 'short', passwordConfirm: 'other' });
  assert.equal(bad.status, 400);
  assert.deepEqual(bad.json, { error: 'validation', fields: { firstName: 'required', email: 'invalid', password: 'too_short', passwordConfirm: 'mismatch' } });
  assert.equal(c.jar.size, 0);

  const u = newUser();
  assert.equal((await c.post('/api/auth/register', u)).status, 201);
  const again = await s.client().post('/api/auth/register', newUser({ email: u.email.toUpperCase() }));
  assert.equal(again.status, 409);
  assert.deepEqual(again.json, { error: 'validation', fields: { email: 'taken' } });
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM users').get().n, 1);
});

test('login: right password signs in; wrong password and unknown email get the same answer', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const u = newUser();
  await s.client().post('/api/auth/register', u);

  const c = s.client();
  const ok = await c.post('/api/auth/login', { email: '  ' + u.email.toUpperCase() + ' ', password: u.password });
  assert.equal(ok.status, 200);
  assert.equal(ok.json.user.email, u.email);
  assert.ok(c.jar.get('dgt_sid'));

  const wrong = await s.client().post('/api/auth/login', { email: u.email, password: 'not the password!' });
  const t0 = Date.now();
  const unknown = await s.client().post('/api/auth/login', { email: 'nobody@example.com', password: 'not the password!' });
  const unknownMs = Date.now() - t0;
  assert.equal(wrong.status, 401);
  assert.equal(unknown.status, 401);
  assert.deepEqual(wrong.json, { error: 'invalid_credentials' });
  assert.deepEqual(unknown.json, wrong.json);
  assert.ok(unknownMs >= 40, 'an unknown email still takes a hash\'s time (' + unknownMs + ' ms)');

  const empty = await s.client().post('/api/auth/login', {});
  assert.deepEqual(empty.json, { error: 'validation', fields: { email: 'required', password: 'required' } });
});

test('login is limited to 5 failures per email and address in 15 minutes', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const u = newUser();
  await s.client().post('/api/auth/register', u);
  const c = s.client();

  for (let i = 0; i < 5; i++) assert.equal((await c.post('/api/auth/login', { email: u.email, password: 'wrong password ' + i })).status, 401);
  const blocked = await c.post('/api/auth/login', { email: u.email, password: u.password });
  assert.equal(blocked.status, 429);
  assert.equal(blocked.json.error, 'rate_limited');
  assert.ok(Number(blocked.headers.get('retry-after')) > 800);
  // another email from the same address is not blocked by this one's failures
  const other = newUser();
  await s.client().post('/api/auth/register', other);
  assert.equal((await c.post('/api/auth/login', { email: other.email, password: other.password })).status, 200);
});

test('parallel guesses are all counted before any password is checked', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const u = newUser();
  await s.client().post('/api/auth/register', u);
  const c = s.client();
  const answers = await Promise.all(Array.from({ length: 12 }, (_, i) => c.post('/api/auth/login', { email: u.email, password: 'guess number ' + i })));
  assert.equal(answers.filter((a) => a.status === 401).length, 5);
  assert.equal(answers.filter((a) => a.status === 429).length, 7);
});

test('logout ends the session on the server, so the old cookie no longer works', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  await c.post('/api/auth/register', newUser());
  const token = c.jar.get('dgt_sid');

  const out = await c.post('/api/auth/logout');
  assert.equal(out.status, 204);
  assert.match(out.headers.getSetCookie()[0], /^dgt_sid=; .*Max-Age=0/);
  assert.equal(c.jar.size, 0);

  const replay = await s.client().get('/api/auth/me', { Cookie: 'dgt_sid=' + token });
  assert.equal(replay.json.user, null);
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM sessions').get().n, 0);
});

test('signing in replaces the session the browser had (no session fixation)', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const u = newUser();
  const c = s.client();
  await c.post('/api/auth/register', u);
  const before = c.jar.get('dgt_sid');
  await c.post('/api/auth/login', { email: u.email, password: u.password });
  assert.notEqual(c.jar.get('dgt_sid'), before);
  assert.equal((await s.client().get('/api/auth/me', { Cookie: 'dgt_sid=' + before })).json.user, null);
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM sessions').get().n, 1);
});

test('sessions expire after 30 days unused and are extended when used', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  await c.post('/api/auth/register', newUser());

  // used two days ago: extended, and the cookie is sent again
  s.db.prepare('UPDATE sessions SET last_seen_at = ?').run(Date.now() - 2 * 86400000);
  const renewed = await c.get('/api/auth/me');
  assert.ok(renewed.json.user);
  assert.match(renewed.headers.getSetCookie()[0], /^dgt_sid=[A-Za-z0-9_-]{43};/);
  assert.ok(s.db.prepare('SELECT last_seen_at FROM sessions').get().last_seen_at > Date.now() - 5000);

  // used a moment ago: nothing to extend
  assert.equal((await c.get('/api/auth/me')).headers.getSetCookie().length, 0);

  s.db.prepare('UPDATE sessions SET expires_at = ?').run(Date.now() - 1);
  const expired = await c.get('/api/auth/me');
  assert.equal(expired.json.user, null);
  assert.equal(c.jar.size, 0);
  assert.equal(s.db.prepare('SELECT COUNT(*) AS n FROM sessions').get().n, 0);
});

test('a hash made with older settings is replaced at the next sign-in', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const u = newUser();
  const r = await s.client().post('/api/auth/register', u);
  const salt = crypto.randomBytes(16);
  const tag = crypto.argon2Sync('argon2id', { message: Buffer.from(u.password), nonce: salt, memory: 8192, passes: 3, parallelism: 1, tagLength: 32 });
  const b64 = (x) => x.toString('base64').replace(/=+$/, '');
  s.db.prepare('UPDATE users SET password_hash = ? WHERE id = ?').run('$argon2id$v=19$m=8192,t=3,p=1$' + b64(salt) + '$' + b64(tag), r.json.user.id);

  assert.equal((await s.client().post('/api/auth/login', { email: u.email, password: u.password })).status, 200);
  assert.match(s.db.prepare('SELECT password_hash FROM users').get().password_hash, /^\$argon2id\$v=19\$m=19456,t=2,p=1\$/);
  assert.equal((await s.client().post('/api/auth/login', { email: u.email, password: u.password })).status, 200);
});

test('editing the name needs a session and follows the name rules', async (t) => {
  const s = await startServer();
  t.after(s.close);
  assert.equal((await s.client().patch('/api/account', { firstName: 'A', lastName: 'B' })).json.error, 'signed_out');

  const c = s.client();
  await c.post('/api/auth/register', newUser());
  assert.deepEqual((await c.patch('/api/account', { firstName: ' ', lastName: 'Шевченко' })).json.fields, { firstName: 'required' });
  const ok = await c.patch('/api/account', { firstName: 'Тарас', lastName: 'Шевченко' });
  assert.equal(ok.status, 200);
  assert.equal(ok.json.user.firstName, 'Тарас');
  assert.equal(ok.json.user.lastName, 'Шевченко');
});

test('over https the session cookie is __Host- and Secure', () => {
  const db = open(':memory:');
  const sessions = createSessions(db, { secureCookies: true });
  db.prepare("INSERT INTO users (id, email, email_norm, created_at, updated_at) VALUES (1, 'a@b.com', 'a@b.com', 0, 0)").run();
  const headers = {};
  const res = { getHeader: (k) => headers[k], setHeader: (k, v) => { headers[k] = v; } };
  sessions.start({ headers: {} }, res, 1);
  assert.match(headers['Set-Cookie'][0], /^__Host-dgt_sid=[A-Za-z0-9_-]{43}; Path=\/; HttpOnly; SameSite=Lax; Max-Age=2592000; Secure$/);
  db.close();
});
