'use strict';
// The SQLite database (Node's built-in node:sqlite): accounts, sign-in sessions, study progress and purchases.
// The schema grows by appending to MIGRATIONS; PRAGMA user_version records how many have run.
const fs = require('fs');
const path = require('path');
const { DatabaseSync } = require('node:sqlite');

const MIGRATIONS = [
  `
  CREATE TABLE users (
    id             INTEGER PRIMARY KEY,
    email          TEXT    NOT NULL,            -- as typed, for display
    email_norm     TEXT    NOT NULL UNIQUE,     -- lower-cased, for look-ups
    first_name     TEXT    NOT NULL DEFAULT '',
    last_name      TEXT    NOT NULL DEFAULT '',
    password_hash  TEXT,                        -- Argon2id (server/password.js); NULL for Google-only accounts
    email_verified INTEGER NOT NULL DEFAULT 0,
    created_at     INTEGER NOT NULL,            -- milliseconds since 1970, like Date.now()
    updated_at     INTEGER NOT NULL
  );
  CREATE TABLE identities (                     -- sign-in through another provider (Google)
    id         INTEGER PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    provider   TEXT    NOT NULL,
    subject    TEXT    NOT NULL,                -- the provider's permanent id for the person (Google's "sub")
    email      TEXT,
    created_at INTEGER NOT NULL,
    UNIQUE (provider, subject)
  );
  CREATE INDEX identities_user ON identities(user_id);
  CREATE TABLE sessions (
    token_hash   TEXT    PRIMARY KEY,           -- SHA-256 of the cookie's token; the token itself is not stored
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at   INTEGER NOT NULL,
    expires_at   INTEGER NOT NULL,
    last_seen_at INTEGER NOT NULL,
    user_agent   TEXT
  );
  CREATE INDEX sessions_user ON sessions(user_id);
  CREATE INDEX sessions_expiry ON sessions(expires_at);
  CREATE TABLE progress (                       -- one row per user and topic, the same state as in localStorage
    user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    topic_id TEXT    NOT NULL,
    state    TEXT    NOT NULL,                  -- JSON
    updated  INTEGER NOT NULL,                  -- the state's own "updated" time, set by the browser
    PRIMARY KEY (user_id, topic_id)
  );
  `,
  `
  ALTER TABLE users ADD COLUMN stripe_customer TEXT;   -- cus_…, made by the first Checkout, reused by the next
  CREATE TABLE purchases (                      -- one paid Stripe Checkout: access to one category for a while
    id               INTEGER PRIMARY KEY,
    user_id          INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category         TEXT    NOT NULL,          -- catalog id: b, a
    checkout_session TEXT    NOT NULL UNIQUE,   -- cs_…: Stripe may report a payment more than once, it counts once
    payment_intent   TEXT,                      -- pi_…: how refunds and disputes find the purchase
    amount_total     INTEGER,                   -- in the currency's smallest unit (cents), VAT included
    amount_tax       INTEGER,                   -- the VAT inside amount_total
    currency         TEXT,
    status           TEXT    NOT NULL,          -- paid | refunded | disputed; only paid gives access
    expires_at       INTEGER NOT NULL,          -- access ends then (ms since 1970)
    created_at       INTEGER NOT NULL,
    updated_at       INTEGER NOT NULL
  );
  CREATE INDEX purchases_user ON purchases(user_id, category);
  CREATE INDEX purchases_payment ON purchases(payment_intent);
  `,
  `
  CREATE TABLE refunds (                        -- payments Stripe reported as fully refunded. Kept apart from
    payment_intent TEXT    PRIMARY KEY,         -- purchases because the refund can arrive before the payment does
    refunded_at    INTEGER NOT NULL
  );
  `
];

function open(file) {
  if (file !== ':memory:') fs.mkdirSync(path.dirname(file), { recursive: true });
  const db = new DatabaseSync(file);
  db.exec('PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 5000;');
  migrate(db);
  return db;
}

function migrate(db) {
  let v = db.prepare('PRAGMA user_version').get().user_version;
  if (v > MIGRATIONS.length) throw new Error('The database ' + db.location() + ' is newer than this server (schema ' + v + ')');
  for (; v < MIGRATIONS.length; v++) {
    tx(db, () => {
      db.exec(MIGRATIONS[v]);
      db.exec('PRAGMA user_version = ' + (v + 1));
    });
  }
}

// Runs fn (synchronous) in one transaction: all of its writes happen, or none.
function tx(db, fn) {
  db.exec('BEGIN IMMEDIATE');
  try {
    const r = fn();
    db.exec('COMMIT');
    return r;
  } catch (e) {
    db.exec('ROLLBACK');
    throw e;
  }
}

function isUnique(e) {
  return !!e && /UNIQUE constraint failed/.test(String(e.message));
}

module.exports = { open, tx, isUnique, MIGRATIONS };
