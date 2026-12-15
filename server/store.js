'use strict';
// Every query on accounts, identities and progress, prepared once. Sessions have their own module.
const { tx } = require('./db');

function createStore(db) {
  const q = {
    userById: db.prepare('SELECT * FROM users WHERE id = ?'),
    userByEmail: db.prepare('SELECT * FROM users WHERE email_norm = ?'),
    insertUser: db.prepare(`INSERT INTO users (email, email_norm, first_name, last_name, password_hash, email_verified, created_at, updated_at)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?)`),
    setPassword: db.prepare('UPDATE users SET password_hash = ?, updated_at = ? WHERE id = ?'),
    setName: db.prepare('UPDATE users SET first_name = ?, last_name = ?, updated_at = ? WHERE id = ?'),
    setVerified: db.prepare('UPDATE users SET email_verified = 1, updated_at = ? WHERE id = ?'),
    identity: db.prepare('SELECT * FROM identities WHERE provider = ? AND subject = ?'),
    providers: db.prepare('SELECT provider FROM identities WHERE user_id = ? ORDER BY provider'),
    insertIdentity: db.prepare('INSERT INTO identities (user_id, provider, subject, email, created_at) VALUES (?, ?, ?, ?, ?)'),
    progressOf: db.prepare('SELECT topic_id, state FROM progress WHERE user_id = ?'),
    // A device that was offline may send an older copy later; it never replaces a newer one.
    putProgress: db.prepare(`INSERT INTO progress (user_id, topic_id, state, updated) VALUES (?, ?, ?, ?)
      ON CONFLICT (user_id, topic_id) DO UPDATE SET state = excluded.state, updated = excluded.updated
      WHERE excluded.updated >= progress.updated`)
  };

  const store = {
    tx: (fn) => tx(db, fn),

    userById: (id) => q.userById.get(id) || null,
    userByEmail: (emailNorm) => q.userByEmail.get(emailNorm) || null,
    createUser({ email, emailNorm, firstName, lastName, passwordHash, emailVerified }) {
      const now = Date.now();
      const r = q.insertUser.run(email, emailNorm, firstName || '', lastName || '', passwordHash || null, emailVerified ? 1 : 0, now, now);
      return store.userById(Number(r.lastInsertRowid));
    },
    setPassword: (id, hash) => { q.setPassword.run(hash, Date.now(), id); },
    setName: (id, firstName, lastName) => { q.setName.run(firstName, lastName, Date.now(), id); },
    markVerified: (id) => { q.setVerified.run(Date.now(), id); },

    identity: (provider, subject) => q.identity.get(provider, subject) || null,
    addIdentity: (userId, provider, subject, email) => { q.insertIdentity.run(userId, provider, subject, email || null, Date.now()); },

    progressOf: (userId) => q.progressOf.all(userId),
    putProgress: (userId, topicId, stateJson, updated) => { q.putProgress.run(userId, topicId, stateJson, updated); },

    // What the browser gets to know about an account. Never the password hash.
    publicUser(u) {
      return {
        id: u.id,
        firstName: u.first_name,
        lastName: u.last_name,
        email: u.email,
        emailVerified: !!u.email_verified,
        hasPassword: !!u.password_hash,
        providers: q.providers.all(u.id).map((r) => r.provider),
        needsProfile: !u.first_name || !u.last_name
      };
    }
  };
  return store;
}

module.exports = { createStore };
