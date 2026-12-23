'use strict';
// Serves the site's files: the pages, scripts, styles and PDFs.
const fs = require('fs');
const path = require('path');
const { securityHeaders } = require('./http');

// Never served, besides anything whose name starts with a dot (.env, .git, …): the server's own code and
// database, its tests, installed packages, and progress/ where earlier versions saved progress.
const NOT_SERVED = new Set(['server', 'server.js', 'data', 'test', 'node_modules', 'progress']);

// The study materials: the topic pages, their question banks and the PDFs, except Topic 1 of each category,
// which is open to everyone as a demo. The main screen, the account pages and the shared scripts and styles
// stay open too. `parts` is the path, in lower case, split on /. Returns false for a file anyone may see, and
// for a private one the category it belongs to ('b', 'a', 'am'; PDFs without a letter are category B), or null if
// its name says no category.
function privateCategory(parts) {
  const last = parts[parts.length - 1];
  // Topic 1 only as its files spell it (b-01.html, …_Topic1_…pdf): b-001.html or Topic01 is another file.
  const topic = (cat, n, free) => (n === free ? false : cat);
  let m;
  if (parts.length === 2 && parts[0] === 'topics' && (m = /^([a-z]+)-(\d+)\.html$/.exec(last))) return topic(m[1], m[2], '01');
  if (parts.length === 3 && parts[0] === 'js' && parts[1] === 'topics' && (m = /^([a-z]+)-(\d+)\.js$/.exec(last))) return topic(m[1], m[2], '01');
  if (parts.length === 2 && parts[0] === 'pdf' && (m = /^dgt_(?:([a-z]+)_)?topic(\d+)_[^/]*\.pdf$/.exec(last))) return topic(m[1] || 'b', m[2], '1');
  return parts[0] === 'topics' || parts[0] === 'pdf' || (parts[0] === 'js' && parts[1] === 'topics') ? null : false;
}

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.md': 'text/plain; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
  '.webp': 'image/webp', '.ico': 'image/x-icon', '.pdf': 'application/pdf', '.woff2': 'font/woff2'
};

// `gate(req, res, category)` says whether this browser may open a private file of that category: 'ok',
// 'signin' (nobody is signed in) or 'buy' (signed in, but the category is not paid for).
function createStatic(config, gate) {
  const ROOT = config.root;

  function fail(res, status, text) {
    res.writeHead(status, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
    res.end(text);
  }

  return function serveStatic(req, res, url) {
    let rel;
    try { rel = decodeURIComponent(url.pathname); } catch (e) { return fail(res, 400, 'Bad request'); }
    let file = path.join(ROOT, path.normalize(rel));
    if (file !== ROOT && !file.startsWith(ROOT + path.sep)) return fail(res, 403, 'Forbidden');
    // Compared in lower case: on a case-insensitive disk (macOS, Windows) /Topics/b-01.html is the same file.
    const parts = path.relative(ROOT, file).toLowerCase().split(path.sep);
    if (parts.some((p) => p.startsWith('.')) || NOT_SERVED.has(parts[0])) return fail(res, 404, 'Not found');
    const category = privateCategory(parts), priv = category !== false;
    const may = priv ? gate(req, res, category) : 'ok';
    if (may !== 'ok') {
      // A page goes to sign-in, or to the account page to unlock its category, and comes back here
      // afterwards. Anything else (a topic's script, a PDF) is simply refused.
      if (path.extname(file).toLowerCase() === '.html') {
        const ret = 'return=' + encodeURIComponent(url.pathname + url.search);
        const to = may === 'signin' ? '/login.html?' + ret : '/account.html?' + (category ? 'buy=' + category + '&' : '') + ret;
        res.writeHead(302, { Location: to, 'Cache-Control': 'no-store' });
        return res.end();
      }
      return may === 'signin' ? fail(res, 401, 'Sign in to see this') : fail(res, 403, 'Unlock this category on your account page to see this');
    }
    fs.stat(file, (err, st) => {
      if (!err && st.isDirectory()) { file = path.join(file, 'index.html'); return fs.stat(file, done); }
      done(err, st);
    });
    function done(err, st) {
      if (err || !st.isFile()) return fail(res, 404, 'Not found');
      const ext = path.extname(file).toLowerCase();
      securityHeaders(res, { https: config.secureCookies, html: ext === '.html' });
      res.writeHead(200, {
        'Content-Type': TYPES[ext] || 'application/octet-stream',
        'Content-Length': st.size,
        // Study materials depend on the sign-in and purchases, so no shared cache (a proxy, a CDN) may keep a copy.
        'Cache-Control': priv ? 'private, no-cache' : 'no-cache',
        ...(priv ? { Vary: 'Cookie' } : {})
      });
      if (req.method === 'HEAD') return res.end();
      fs.createReadStream(file).pipe(res);
    }
  };
}

module.exports = { createStatic };
