'use strict';
// Sign-up, sign-in and sign-out with an email address and a password; who is signed in; editing one's name.
const password = require('./password');
const validate = require('./validate');
const { isUnique } = require('./db');
const { HttpError, readJson, sendJson, clientIp } = require('./http');

function createAuth(ctx) {
  const { store, sessions, limits, config } = ctx;
  const ip = (req) => clientIp(req, config.ipHeader);

  function throttle(...waits) {
    const w = Math.max(...waits);
    if (w > 0) throw new HttpError(429, 'rate_limited', { retryAfter: Math.ceil(w / 1000) });
  }
  const taken = () => new HttpError(409, 'validation', { fields: { email: 'taken' } });

  // POST /api/auth/register { firstName, lastName, email, password, passwordConfirm }
  // Creates the account and signs it in on this browser straight away.
  async function register(req, res) {
    const v = validate.registration(await readJson(req));
    if (v.fields) throw new HttpError(400, 'validation', { fields: v.fields });
    // Counted only once the form is valid, so typos don't use up the limit. It mainly stops someone
    // from creating accounts in bulk, or testing which emails have one.
    const addr = ip(req);
    throttle(limits.register.wait(addr));
    limits.register.hit(addr);
    if (store.userByEmail(v.value.emailNorm)) throw taken();
    const hash = await password.hash(v.value.password);
    let user;
    try {
      user = store.createUser({ ...v.value, passwordHash: hash, emailVerified: false });
    } catch (e) {
      if (isUnique(e)) throw taken();   // the same email registered a moment ago, while this one was hashing
      throw e;
    }
    sessions.start(req, res, user.id);
    sendJson(res, 201, { user: store.publicUser(user) });
  }

  // POST /api/auth/login { email, password }
  // A wrong password and an unknown email get the same answer, after the same time.
  async function login(req, res) {
    const body = await readJson(req);
    const email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
    const pw = typeof body.password === 'string' ? body.password : '';
    if (!email || !pw) {
      const fields = {};
      if (!email) fields.email = 'required';
      if (!pw) fields.password = 'required';
      throw new HttpError(400, 'validation', { fields });
    }
    const addr = ip(req), pair = email + ' ' + addr;
    throttle(limits.loginPair.wait(pair), limits.loginIp.wait(addr));
    limits.loginPair.hit(pair);
    limits.loginIp.hit(addr);

    const user = store.userByEmail(email);
    let ok = false;
    if (user && user.password_hash && validate.passwordFits(pw)) ok = await password.verify(user.password_hash, pw);
    else await password.dummy(pw);
    if (!ok) throw new HttpError(401, 'invalid_credentials');

    // Only failures count towards the limits.
    limits.loginPair.clear(pair);
    limits.loginIp.undo(addr);
    if (password.needsRehash(user.password_hash)) store.setPassword(user.id, await password.hash(pw));
    sessions.start(req, res, user.id);
    sendJson(res, 200, { user: store.publicUser(user) });
  }

  // POST /api/auth/logout
  function logout(req, res) {
    sessions.end(req, res);
    sendJson(res, 204);
  }

  // GET /api/auth/me → { user | null, google }: who is signed in, and whether Google sign-in is offered.
  // GET /api/auth/me: who is signed in, whether Google sign-in is on, and (with payments on) what each
  // category costs and until when this user has it.
  async function me(req, res) {
    const u = sessions.user(req, res);
    // Who is signed in matters more than prices: a failure there leaves billing out, not the whole answer.
    const billing = ctx.billing ? await ctx.billing.summary(u).catch((e) => { console.error('Billing summary: ' + e.message); return null; }) : null;
    sendJson(res, 200, { user: u ? store.publicUser(u) : null, google: !!config.google, billing });
  }

  // PATCH /api/account { firstName, lastName }
  async function updateAccount(req, res) {
    const u = ctx.requireUser(req, res);
    const v = validate.names(await readJson(req));
    if (v.fields) throw new HttpError(400, 'validation', { fields: v.fields });
    store.setName(u.id, v.value.firstName, v.value.lastName);
    sendJson(res, 200, { user: store.publicUser(store.userById(u.id)) });
  }

  return { register, login, logout, me, updateAccount };
}

module.exports = { createAuth };
