'use strict';
// Password hashing with Argon2id (Node's built-in crypto.argon2).
//
// A password is never stored, and never encrypted (whatever is encrypted can be decrypted by whoever gets
// the key). It is run through Argon2id, a deliberately slow, memory-hungry one-way function, with a random
// salt per password. The result can only be checked against a password someone types, never turned back.
//
// Stored as one string in the standard PHC format, which carries its own settings:
//   $argon2id$v=19$m=19456,t=2,p=1$<salt>$<hash>
// so the settings can be raised later: old hashes still verify, and are re-hashed at the next sign-in.
const crypto = require('crypto');
const { promisify } = require('util');

const argon2 = promisify(crypto.argon2);

// OWASP's baseline for Argon2id: 19 MiB of memory, 2 passes, 1 lane. About 0.1 s per hash.
const PARAMS = { memory: 19456, passes: 2, parallelism: 1 };
const SALT_BYTES = 16;
const HASH_BYTES = 32;

// The same password typed on different keyboards (composed or decomposed accents, full-width digits…)
// must give the same hash, so it is normalised first.
function normalize(password) { return String(password).normalize('NFKC'); }

function b64(buf) { return buf.toString('base64').replace(/=+$/, ''); }

function derive(password, salt, p, length) {
  return argon2('argon2id', {
    message: Buffer.from(normalize(password), 'utf8'),
    nonce: salt,
    memory: p.memory,
    passes: p.passes,
    parallelism: p.parallelism,
    tagLength: length
  });
}

async function hash(password) {
  const salt = crypto.randomBytes(SALT_BYTES);
  const out = await derive(password, salt, PARAMS, HASH_BYTES);
  return '$argon2id$v=19$m=' + PARAMS.memory + ',t=' + PARAMS.passes + ',p=' + PARAMS.parallelism + '$' + b64(salt) + '$' + b64(out);
}

const PHC = /^\$argon2id\$v=19\$m=(\d{1,7}),t=(\d{1,3}),p=(\d{1,2})\$([A-Za-z0-9+/]{11,})\$([A-Za-z0-9+/]{22,})$/;
function parse(stored) {
  const m = PHC.exec(typeof stored === 'string' ? stored : '');
  if (!m) return null;
  return { memory: +m[1], passes: +m[2], parallelism: +m[3], salt: Buffer.from(m[4], 'base64'), hash: Buffer.from(m[5], 'base64') };
}

async function verify(stored, password) {
  const h = parse(stored);
  if (!h) { await dummy(password); return false; }
  const out = await derive(password, h.salt, h, h.hash.length);
  return crypto.timingSafeEqual(out, h.hash);
}

// True when a hash was made with other settings than today's and should be made again.
function needsRehash(stored) {
  const h = parse(stored);
  return !h || h.memory !== PARAMS.memory || h.passes !== PARAMS.passes || h.parallelism !== PARAMS.parallelism ||
    h.hash.length !== HASH_BYTES || h.salt.length !== SALT_BYTES;
}

// Takes as long as checking a real password. Used when the email has no account (or no password), so the
// response time does not tell an attacker which emails are registered.
let dummyHash = null;
async function dummy(password) {
  if (!dummyHash) dummyHash = hash('there is no account; this only takes time');
  const h = parse(await dummyHash);
  await derive(password, h.salt, h, h.hash.length);
  return false;
}
// Make the dummy hash now, so the first unknown-email sign-in is not slower than the rest.
dummy('').catch(() => {});

module.exports = { hash, verify, needsRehash, dummy, PARAMS };
