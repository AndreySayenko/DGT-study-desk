#!/usr/bin/env node
// Server for DGT Study Desk: serves the pages and the accounts API (sign-up, sign-in, Google, progress).
// No packages needed, only Node.js 24.7 or newer. Start it with `npm start`.
//
//   PORT=5174 npm start      use another port
//   HOST=0.0.0.0 npm start   listen on the network too (default: this computer only)
//
// Every other setting (Google sign-in, the database file, the public address) is an environment variable;
// see .env.example. `npm start` reads a .env file when there is one.
'use strict';
const http = require('http');
const path = require('path');

// Settings from .env, when there is one. Variables already set in the environment win.
try { process.loadEnvFile(path.join(__dirname, '.env')); } catch (e) {
  if (e.code !== 'ENOENT') { console.error('.env: ' + e.message); process.exit(1); }
}

const { load } = require('./server/config');
const { open } = require('./server/db');
const { createApp } = require('./server/app');

let config, db;
try {
  config = load();
  db = open(config.dbPath);
} catch (e) {
  console.error(e.message);
  process.exit(1);
}
const app = createApp({ config, db });
setInterval(app.maintenance, 60 * 60 * 1000).unref();   // forget expired sessions and old rate-limit counts

let announced = false;
config.hosts.forEach((host, i) => {
  const server = http.createServer(app.handle);
  server.on('error', (e) => {
    // No IPv6 on this machine: the IPv4 address is enough.
    if (i > 0 && (e.code === 'EADDRNOTAVAIL' || e.code === 'EAFNOSUPPORT')) return;
    if (e.code === 'EADDRINUSE') {
      console.error('Port ' + config.port + ' is already in use. Is Live Server or another `npm start` running?\n' +
        'Stop it, or pick another port: PORT=5174 npm start');
    } else console.error(e.message);
    process.exit(1);
  });
  server.listen(config.port, host, () => {
    if (announced) return;
    announced = true;
    const shown = config.hosts.length > 1 ? 'localhost' : host.includes(':') ? '[' + host + ']' : host;
    console.log('Serving DGT Study Desk at http://' + shown + ':' + config.port);
    console.log('Accounts: ' + config.publicUrl + '/login.html · database ' + config.dbPath);
    console.log(config.google ? 'Google sign-in is on.' : 'Google sign-in is off (set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET to turn it on).');
    console.log(config.payments ? 'Payments are on (Stripe ' + (config.payments.live ? 'live' : 'test') + ' mode).'
      : 'Payments are off: every topic opens with a sign-in (set PAYMENTS=on and the STRIPE_* settings to turn them on).');
    console.log('Press Ctrl+C to stop.');
  });
});

function stop() { try { db.close(); } catch (e) { /* already closed */ } process.exit(0); }
process.on('SIGINT', stop);
process.on('SIGTERM', stop);
