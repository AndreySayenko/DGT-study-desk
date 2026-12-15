'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const v = require('../server/validate');

test('names: trimmed, any alphabet, no control or direction marks', () => {
  assert.deepEqual(v.name('  Ana   María '), { value: 'Ana María' });
  assert.deepEqual(v.name('Олександр'), { value: 'Олександр' });
  assert.deepEqual(v.name("O'Connor-Núñez"), { value: "O'Connor-Núñez" });
  assert.deepEqual(v.name('Ї'), { value: 'Ї' });
  assert.equal(v.name('').error, 'required');
  assert.equal(v.name('   ').error, 'required');
  assert.equal(v.name(undefined).error, 'required');
  assert.equal(v.name(42).error, 'required');
  assert.equal(v.name('a'.repeat(61)).error, 'too_long');
  assert.deepEqual(v.name('ñ'.repeat(60)), { value: 'ñ'.repeat(60) });
  assert.equal(v.name('12345').error, 'invalid');
  assert.equal(v.name('Bob‮evil').error, 'invalid');
  assert.equal(v.name('Ana\u0007').error, 'invalid');
  assert.equal(v.name('<script>').error, 'invalid');
});

test('emails: loose shape check, compared in lower case', () => {
  assert.deepEqual(v.email(' Lucia.Garcia@Example.ES '), { value: 'Lucia.Garcia@Example.ES', norm: 'lucia.garcia@example.es' });
  assert.equal(v.email('first+tag@sub.domain.com').norm, 'first+tag@sub.domain.com');
  for (const bad of ['plain', 'a@b', 'a@b.c', 'a b@c.com', '@c.com', 'a@.com', 'a@b.com.', '"a"@b.com']) {
    assert.equal(v.email(bad).error, 'invalid', bad);
  }
  assert.equal(v.email('').error, 'required');
  assert.equal(v.email('a'.repeat(250) + '@b.com').error, 'too_long');
});

test('passwords: 12 to 128 characters, nothing an attacker tries first', () => {
  for (const ok of ['orbit velvet mule 42', 'кіт сидить на вікні', 'Tres tristes tigres!', 'x7#Lq9!vR2$m', 'P@ssw0rd is not it, this is']) {
    assert.deepEqual(v.password(ok), { value: ok }, ok);
  }
  assert.equal(v.password('').error, 'required');
  assert.equal(v.password('short pw').error, 'too_short');
  assert.equal(v.password('ñ'.repeat(11)).error, 'too_short');
  assert.equal(v.password('x'.repeat(129)).error, 'too_long');
  for (const common of ['Password2024!', 'password1234', 'qwertyuiop12', '123456789012', '098765432109', 'aaaaaaaaaaaa',
    'abababababab', 'passwordpassword', 'abcdefghijklmn', 'Contraseña2024', 'йцукенгшщзхї', 'Barcelona1899', '1q2w3e4r5t6y', 'iloveyou!!!!']) {
    assert.equal(v.password(common).error, 'common', common);
  }
  assert.equal(v.password('andrii loves spain', ['andsay93', 'Andrii', 'Saienko']).error, 'personal');
  assert.equal(v.password('my mail andsay93 x', ['andsay93']).error, 'personal');
  assert.deepEqual(v.password('ana goes driving 7', ['ana']), { value: 'ana goes driving 7' });   // names under 4 letters are not checked
});

test('registration: every field checked, confirmation must match', () => {
  const ok = v.registration({ firstName: 'Lucía', lastName: 'García', email: 'Lucia@Example.com', password: 'orbit velvet mule 42', passwordConfirm: 'orbit velvet mule 42' });
  assert.deepEqual(ok.value, { firstName: 'Lucía', lastName: 'García', email: 'Lucia@Example.com', emailNorm: 'lucia@example.com', password: 'orbit velvet mule 42' });

  assert.deepEqual(v.registration({}).fields, { firstName: 'required', lastName: 'required', email: 'required', password: 'required', passwordConfirm: 'required' });
  const bad = v.registration({ firstName: 'Lucía', lastName: 'García', email: 'lucia@example.com', password: 'orbit velvet mule 42', passwordConfirm: 'orbit velvet mule 43' });
  assert.deepEqual(bad.fields, { passwordConfirm: 'mismatch' });
  const personal = v.registration({ firstName: 'Lucía', lastName: 'García', email: 'luciag@example.com', password: 'luciag drives well', passwordConfirm: 'luciag drives well' });
  assert.deepEqual(personal.fields, { password: 'personal' });
});
