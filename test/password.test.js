'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('crypto');
const password = require('../server/password');

test('a hash is in PHC format and verifies only the right password', async () => {
  const h = await password.hash('orbit velvet mule 42');
  assert.match(h, /^\$argon2id\$v=19\$m=19456,t=2,p=1\$[A-Za-z0-9+/]{22}\$[A-Za-z0-9+/]{43}$/);
  assert.equal(await password.verify(h, 'orbit velvet mule 42'), true);
  assert.equal(await password.verify(h, 'orbit velvet mule 43'), false);
  assert.equal(await password.verify(h, ''), false);
});

test('the same password hashes differently each time (random salt)', async () => {
  const [a, b] = await Promise.all([password.hash('same password here'), password.hash('same password here')]);
  assert.notEqual(a, b);
});

test('a password typed with a composed or a decomposed ñ is the same password', async () => {
  const composed = 'contraseña de prueba', decomposed = 'contraseña de prueba';
  assert.notEqual(composed, decomposed);
  assert.equal(await password.verify(await password.hash(composed), decomposed), true);
});

test('hashes made with older settings still verify and are flagged for re-hashing', async () => {
  const salt = crypto.randomBytes(16);
  const tag = crypto.argon2Sync('argon2id', { message: Buffer.from('older settings pw'), nonce: salt, memory: 8192, passes: 3, parallelism: 1, tagLength: 32 });
  const b64 = (x) => x.toString('base64').replace(/=+$/, '');
  const old = '$argon2id$v=19$m=8192,t=3,p=1$' + b64(salt) + '$' + b64(tag);
  assert.equal(await password.verify(old, 'older settings pw'), true);
  assert.equal(password.needsRehash(old), true);
  assert.equal(password.needsRehash(await password.hash('x')), false);
});

test('anything that is not a hash never verifies', async () => {
  for (const bad of [null, '', 'plain text', '$2b$12$abcdefghijklmnopqrstuv', '$argon2id$v=19$m=19456,t=2,p=1$short$short']) {
    assert.equal(await password.verify(bad, 'plain text'), false);
  }
});
