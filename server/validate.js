'use strict';
// The rules for each account field. The browser checks the same rules first (js/auth.js) for quick
// feedback, but these are the ones that count. Each failure is a short code that the browser translates:
//   required · too_long · invalid · taken · too_short · common · personal · mismatch
const { BASES, FULL } = require('./common-passwords');

const NAME_MAX = 60;
const EMAIL_MAX = 254;
const PASSWORD_MIN = 12;
const PASSWORD_MAX = 128;

// Characters, not UTF-16 units: "Ñ" or "ї" count as one.
function length(s) { return [...s].length; }

// Control characters, unassigned or private-use code points, and the invisible marks that flip text
// direction (which can make a name display as something else).
const BAD_NAME = /[\p{Cc}\p{Co}\p{Cn}‪-‮⁦-⁩<>]/u;

function name(v) {
  if (typeof v !== 'string') return { error: 'required' };
  const s = v.normalize('NFC').replace(/\s+/gu, ' ').trim();
  if (!s) return { error: 'required' };
  if (length(s) > NAME_MAX) return { error: 'too_long' };
  if (BAD_NAME.test(s) || !/\p{L}/u.test(s)) return { error: 'invalid' };
  return { value: s };
}

// Deliberately loose: something@domain.tld with no spaces. The only real test of an address is mail
// reaching it, which comes with email verification.
const EMAIL = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[^\s@<>()[\]\\,;:".]{2,}$/u;

function email(v) {
  if (typeof v !== 'string' || !v.trim()) return { error: 'required' };
  const s = v.trim();
  if (s.length > EMAIL_MAX) return { error: 'too_long' };
  if (!EMAIL.test(s)) return { error: 'invalid' };
  return { value: s, norm: s.toLowerCase() };
}

// Each character one more (or one less) than the one before: abcdef, 34567890, 9876543210.
function isRun(s) {
  const c = [...s];
  if (c.length < 4) return false;
  const step = (a, b) => {
    if (/\d/.test(a) && /\d/.test(b)) { const d = (b - a + 10) % 10; return d === 1 ? 1 : d === 9 ? -1 : 0; }
    const d = b.codePointAt(0) - a.codePointAt(0);
    return d === 1 || d === -1 ? d : 0;
  };
  const dir = step(c[0], c[1]);
  if (!dir) return false;
  for (let i = 2; i < c.length; i++) if (step(c[i - 1], c[i]) !== dir) return false;
  return true;
}

// 'common', 'personal' or null. No rules like "one capital and one symbol": length is what makes a password
// strong, and such rules only push people to Password1!. What is refused is what an attacker tries first.
function weakness(pw, words) {
  const low = pw.toLowerCase();
  if (new Set(low).size < 5) return 'common';                       // aaaaaaaaaaaa, abababababab, 121212121212
  if (FULL.has(low) || isRun(low)) return 'common';
  const letters = low.replace(/[^\p{L}]+/gu, '');
  if (letters) {
    const rest = length(low) - length(letters);
    const unit = /^(.+?)\1+$/u.exec(letters);                         // passwordpassword → password
    const core = unit ? unit[1] : letters;
    if (rest <= 6 && (BASES.has(core) || (length(core) >= 4 && isRun(core)))) return 'common';
  }
  for (const w of words) if (w && length(w) >= 4 && low.includes(w)) return 'personal';
  return null;
}

// words: the person's email name and names, which must not be in the password.
function password(v, words = []) {
  if (typeof v !== 'string' || !v) return { error: 'required' };
  const s = v.normalize('NFKC');
  const n = length(s);
  if (n < PASSWORD_MIN) return { error: 'too_short' };
  if (n > PASSWORD_MAX) return { error: 'too_long' };
  const weak = weakness(s, words.map((w) => String(w || '').toLowerCase()));
  if (weak) return { error: weak };
  return { value: v };
}

// Short enough to be worth hashing at sign-in. Longer ones can't be anyone's password.
function passwordFits(v) {
  return typeof v === 'string' && v.length > 0 && length(v.normalize('NFKC')) <= PASSWORD_MAX;
}

function collect(checks) {
  const fields = {}, value = {};
  for (const [k, r] of Object.entries(checks)) {
    if (r.error) fields[k] = r.error;
    else value[k] = r.value;
  }
  return { fields, value };
}

// POST /api/auth/register: { firstName, lastName, email, password, passwordConfirm }
function registration(b) {
  const fn = name(b.firstName), ln = name(b.lastName), em = email(b.email);
  const local = em.norm ? em.norm.split('@')[0] : '';
  const pw = password(b.password, [local, fn.value, ln.value]);
  let confirm = { value: true };
  if (typeof b.passwordConfirm !== 'string' || !b.passwordConfirm) confirm = { error: 'required' };
  else if (typeof b.password === 'string' && b.passwordConfirm.normalize('NFKC') !== b.password.normalize('NFKC')) confirm = { error: 'mismatch' };
  const { fields, value } = collect({ firstName: fn, lastName: ln, email: em, password: pw, passwordConfirm: confirm });
  if (Object.keys(fields).length) return { fields };
  return { value: { firstName: value.firstName, lastName: value.lastName, email: value.email, emailNorm: em.norm, password: value.password } };
}

// PATCH /api/account: { firstName, lastName }
function names(b) {
  const { fields, value } = collect({ firstName: name(b.firstName), lastName: name(b.lastName) });
  return Object.keys(fields).length ? { fields } : { value };
}

module.exports = { name, email, password, passwordFits, registration, names, isRun, NAME_MAX, PASSWORD_MIN, PASSWORD_MAX };
