'use strict';
// Study progress kept in the account.
const test = require('node:test');
const assert = require('node:assert/strict');
const { startServer, newUser } = require('./helpers');

function state(updated, stats = {}) {
  return { v: 1, updated, stats, sessions: [], cur: null, task: null, ai: null };
}

test('progress needs a session', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  assert.equal((await c.get('/api/progress')).json.error, 'signed_out');
  assert.equal((await c.put('/api/progress/b-01', { state: state(1) })).status, 401);
});

test('a topic sent up comes back down, and each account sees only its own', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const a = s.client(), b = s.client();
  await a.post('/api/auth/register', newUser());
  await b.post('/api/auth/register', newUser());

  const st = state(1000, { q1: { tag: 'defs', r: 2, w: 1, last: 999, streak: 1 } });
  assert.equal((await a.put('/api/progress/b-01', { state: st })).status, 204);
  assert.equal((await a.put('/api/progress/a-13', { state: state(2000) })).status, 204);
  assert.equal((await a.put('/api/progress/am-05', { state: state(3000) })).status, 204, 'Category AM topics too');
  assert.deepEqual((await a.get('/api/progress')).json.topics, { 'b-01': st, 'a-13': state(2000), 'am-05': state(3000) });
  assert.deepEqual((await b.get('/api/progress')).json.topics, {});
});

test('an older copy (a device that was offline) never replaces a newer one', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  await c.post('/api/auth/register', newUser());
  await c.put('/api/progress/b-02', { state: state(5000, { new: { tag: 'x', r: 1, w: 0 } }) });
  assert.equal((await c.put('/api/progress/b-02', { state: state(4000, { old: { tag: 'x', r: 0, w: 1 } }) })).status, 204);
  assert.deepEqual(Object.keys((await c.get('/api/progress')).json.topics['b-02'].stats), ['new']);
  await c.put('/api/progress/b-02', { state: state(6000, { newer: { tag: 'x', r: 1, w: 0 } }) });
  assert.deepEqual(Object.keys((await c.get('/api/progress')).json.topics['b-02'].stats), ['newer']);
});

test('only real topics and well-formed progress are stored', async (t) => {
  const s = await startServer();
  t.after(s.close);
  const c = s.client();
  await c.post('/api/auth/register', newUser());
  for (const id of ['b-1', 'B-01', 'b-001', '..', 'x', 'b-01.json', 'abc-01', 'am-1', 'AM-01']) {
    assert.equal((await c.put('/api/progress/' + id, { state: state(1) })).status, 404, id);
  }
  for (const bad of [null, [], 'text', { v: 2, updated: 1, stats: {}, sessions: [] }, { v: 1, stats: {}, sessions: [] }, { v: 1, updated: 1, sessions: [] }, { v: 1, updated: 1, stats: {} }]) {
    assert.equal((await c.put('/api/progress/b-01', { state: bad })).json.error, 'bad_state', JSON.stringify(bad));
  }
  const huge = state(1, { q: { tag: 'x'.repeat(300 * 1024), r: 0, w: 0 } });
  assert.equal((await c.put('/api/progress/b-01', { state: huge })).status, 413);
  assert.deepEqual((await c.get('/api/progress')).json.topics, {});
});
