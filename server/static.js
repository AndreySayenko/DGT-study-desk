'use strict';
// Serves the site's files: the pages, scripts, styles and PDFs.
const fs = require('fs');
const path = require('path');
const { securityHeaders } = require('./http');

// Never served, besides anything whose name starts with a dot (.env, .git, …): the server's own code and
// database, its tests, installed packages, and progress/ where earlier versions saved progress.
const NOT_SERVED = new Set(['server', 'server.js', 'data', 'test', 'node_modules', 'progress']);

// The study materials: served only to someone signed in. The topic pages, their question banks and the
// PDFs, except Topic 1 of each category, which is open to everyone as a demo. The main screen, the account
// pages and the shared scripts and styles stay open too. `parts` is the path, in lower case, split on /.
function isPrivate(parts) {
  const last = parts[parts.length - 1];
  if (parts.length === 2 && parts[0] === 'topics') return !/^[a-z]+-01\.html$/.test(last);
  if (parts.length === 3 && parts[0] === 'js' && parts[1] === 'topics') return !/^[a-z]+-01\.js$/.test(last);
  if (parts.length === 2 && parts[0] === 'pdf') return !/^dgt_(?:[a-z]+_)?topic1_[^/]*\.pdf$/.test(last);
  return parts[0] === 'topics' || parts[0] === 'pdf' || (parts[0] === 'js' && parts[1] === 'topics');
}

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.md': 'text/plain; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
  '.webp': 'image/webp', '.ico': 'image/x-icon', '.pdf': 'application/pdf', '.woff2': 'font/woff2'
};

// `signedIn(req, res)` says whether the request comes from a signed-in browser.
function createStatic(config, signedIn) {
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
    const priv = isPrivate(parts);
    if (priv && !signedIn(req, res)) {
      // A page opened while signed out goes to sign-in, which comes back here afterwards. Anything else
      // (a topic's script, a PDF) is simply refused.
      if (path.extname(file).toLowerCase() === '.html') {
        res.writeHead(302, { Location: '/login.html?return=' + encodeURIComponent(url.pathname + url.search), 'Cache-Control': 'no-store' });
        return res.end();
      }
      return fail(res, 401, 'Sign in to see this');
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
        // Study materials depend on the sign-in, so no shared cache (a proxy, a CDN) may keep a copy.
        'Cache-Control': priv ? 'private, no-cache' : 'no-cache',
        ...(priv ? { Vary: 'Cookie' } : {})
      });
      if (req.method === 'HEAD') return res.end();
      fs.createReadStream(file).pipe(res);
    }
  };
}

module.exports = { createStatic };
