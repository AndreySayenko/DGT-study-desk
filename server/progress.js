'use strict';
// Study progress kept in the account: the same per-topic state the browser keeps in localStorage
// (js/shared.js), so it follows the person to every device where they sign in.
const { HttpError, readJson, sendJson } = require('./http');

const TOPIC_ID = /^[a-z]{1,2}-\d{2}$/;   // b-01, a-13, am-05
const MAX_STATE = 256 * 1024;   // a topic with every question answered and a full test history is ~30 KB

function createProgress(ctx) {
  const { store } = ctx;

  // GET /api/progress → { topics: { "b-01": state, … } }
  function list(req, res) {
    const u = ctx.requireUser(req, res);
    const topics = {};
    for (const r of store.progressOf(u.id)) {
      try { topics[r.topic_id] = JSON.parse(r.state); } catch (e) { /* unreadable row: leave it out */ }
    }
    sendJson(res, 200, { topics });
  }

  // PUT /api/progress/b-01 { state }. An older copy than the one stored is ignored (see store.putProgress).
  async function put(req, res, topicId) {
    const u = ctx.requireUser(req, res);
    if (!TOPIC_ID.test(topicId)) throw new HttpError(404, 'not_found');
    const s = (await readJson(req, MAX_STATE + 1024)).state;
    if (!s || typeof s !== 'object' || Array.isArray(s) || s.v !== 1 || !Number.isFinite(s.updated) ||
      !s.stats || typeof s.stats !== 'object' || !Array.isArray(s.sessions)) throw new HttpError(400, 'bad_state');
    const text = JSON.stringify(s);
    if (Buffer.byteLength(text) > MAX_STATE) throw new HttpError(413, 'too_large');
    store.putProgress(u.id, topicId, text, s.updated);
    sendJson(res, 204);
  }

  return { list, put };
}

module.exports = { createProgress };
