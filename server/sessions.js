'use strict';
// Sign-in sessions. The browser holds a random token in an HttpOnly cookie (page scripts can't read it);
// the database keeps only the token's SHA-256, so a copy of the database does not let anyone sign in.
const crypto = require('crypto');
const { parseCookies, setCookie } = require('./http');

const DAY = 24 * 60 * 60 * 1000;
const LIFETIME = 30 * DAY;   // a session ends after 30 days without a visit
const RENEW = DAY;           // and is extended, at most once a day, whenever it is used

function digest(token) { return crypto.createHash('sha256').update(token).digest('hex'); }

function createSessions(db, config) {
  // __Host- makes the browser refuse the cookie unless it is Secure, for this exact host, and site-wide.
  const name = config.secureCookies ? '__Host-dgt_sid' : 'dgt_sid';
  const q = {
    insert: db.prepare('INSERT INTO sessions (token_hash, user_id, created_at, expires_at, last_seen_at, user_agent) VALUES (?, ?, ?, ?, ?, ?)'),
    get: db.prepare(`SELECT u.*, s.expires_at AS s_expires, s.last_seen_at AS s_seen
      FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token_hash = ?`),
    touch: db.prepare('UPDATE sessions SET last_seen_at = ?, expires_at = ? WHERE token_hash = ?'),
    remove: db.prepare('DELETE FROM sessions WHERE token_hash = ?'),
    removeUser: db.prepare('DELETE FROM sessions WHERE user_id = ?'),
    removeOthers: db.prepare('DELETE FROM sessions WHERE user_id = ? AND token_hash <> ?'),
    purge: db.prepare('DELETE FROM sessions WHERE expires_at <= ?')
  };

  function token(req) {
    const v = parseCookies(req.headers.cookie)[name];
    return typeof v === 'string' && /^[A-Za-z0-9_-]{43}$/.test(v) ? v : null;
  }
  function cookie(res, value, maxAgeMs) { setCookie(res, name, value, { maxAge: maxAgeMs / 1000, secure: config.secureCookies }); }

  return {
    cookieName: name,

    // Signs the user in on this browser with a brand-new session. A session the browser already had is
    // ended first, so nobody can plant a session id before sign-in and use it after (session fixation).
    start(req, res, userId) {
      const old = token(req);
      if (old) q.remove.run(digest(old));
      const t = crypto.randomBytes(32).toString('base64url');
      const now = Date.now();
      q.insert.run(digest(t), userId, now, now + LIFETIME, now, String(req.headers['user-agent'] || '').slice(0, 300));
      cookie(res, t, LIFETIME);
    },

    // The signed-in user's row from `users` (plus `sid`, the session's hash), or null.
    user(req, res) {
      const t = token(req);
      if (!t) return null;
      const h = digest(t), row = q.get.get(h), now = Date.now();
      if (!row || row.s_expires <= now) {
        if (row) q.remove.run(h);
        cookie(res, '', 0);
        return null;
      }
      if (now - row.s_seen > RENEW) {
        q.touch.run(now, now + LIFETIME, h);
        cookie(res, t, LIFETIME);
      }
      delete row.s_expires;
      delete row.s_seen;
      row.sid = h;
      return row;
    },

    end(req, res) {
      const t = token(req);
      if (t) q.remove.run(digest(t));
      cookie(res, '', 0);
    },
    endAll(userId) { q.removeUser.run(userId); },
    endOthers(userId, keepSid) { q.removeOthers.run(userId, keepSid); },
    purge() { q.purge.run(Date.now()); }
  };
}

module.exports = { createSessions, LIFETIME };
