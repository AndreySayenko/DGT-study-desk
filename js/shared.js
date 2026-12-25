// Shared by the main screen (home.js) and the topic pages (app.js): preferences, saving progress,
// export/import, and the header controls (language, theme, save indicator). Exposed as window.DGT.
//
// Where progress lives: this browser's localStorage, one key per topic ("dgt-progress-b-01") and one for
// preferences ("dgt-prefs"). Export writes every topic to a JSON file; Import merges such a file into
// localStorage and every open page redraws from it, so progress moves between devices without a server.
// A signed-in person also has a remote copy, in their account: on server.js (sign-in with email and password,
// or Google), or in the Claude account when the page runs as a Claude artifact. Each topic then keeps
// whichever copy changed last, and every answer is sent up as well as saved here.
//
// Accounts: when the site is served by server.js, the header also shows "Sign in", or the signed-in person's
// name with a small menu (account page, sign out). With payments on, the server also says which categories
// are paid for and until when the signed-in person has each (DGT.account().billing). Opened from disk or from a static host, there is no API
// and that control does not appear.
(function () {
  'use strict';
  var K_PREFS = 'dgt-prefs', K_LAST = 'dgt-last-topic', K_TOPIC = 'dgt-progress-';
  var K_AUTH_PING = 'dgt-auth-ping';                              // written on sign-in and sign-out, so other tabs notice
  var K_ACCOUNT = 'dgt-account';                                  // {uid}: the account this browser's progress was last synced with
  var K_V1 = 'dgt-topic1-v1', V1_TOPIC = 'b-01';                  // before topics existed, Topic 1 was the only one
  var TOPIC_ID = /^[a-z]{1,2}-\d{2}$/;   // b-01, a-13, am-05
  // Every page has English and Spanish; a page translated further lists its languages in <html data-langs>.
  var LANGS = ['en', 'es', 'uk'];
  var NAMES = { en: 'English', es: 'Español', uk: 'Українська' };

  var TXT = {
    en: { light: 'Light', dark: 'Dark', saveCloud: 'Progress saved to your account', saveLocal: 'Progress saved in this browser', saveOff: 'Progress is not saved: this browser blocks storage',
      signIn: 'Sign in', account: 'Account', signOut: 'Sign out', accountMenu: 'Your account' },
    es: { light: 'Claro', dark: 'Oscuro', saveCloud: 'Progreso guardado en tu cuenta', saveLocal: 'Progreso guardado en este navegador', saveOff: 'El progreso no se guarda: este navegador bloquea el almacenamiento',
      signIn: 'Iniciar sesión', account: 'Cuenta', signOut: 'Cerrar sesión', accountMenu: 'Tu cuenta' },
    uk: { light: 'Світла', dark: 'Темна', saveCloud: 'Прогрес збережено у вашому обліковому записі', saveLocal: 'Прогрес збережено в цьому браузері', saveOff: 'Прогрес не зберігається: цей браузер блокує сховище',
      signIn: 'Увійти', account: 'Обліковий запис', signOut: 'Вийти', accountMenu: 'Ваш обліковий запис' }
  };
  // Shown, in the language the reader chose, on a page that is not translated into it.
  var NOT_HERE = { uk: 'Цю сторінку ще не перекладено українською, тому вона англійською.' };

  // The site's root (where index.html is), worked out from where this script was loaded, so it is right on
  // the main screen and in topics/. The accounts API lives under it, but only when the page came from a web
  // server: opened from disk there is none.
  var ROOT = (function () {
    var s = document.currentScript && document.currentScript.src;
    try { return s ? new URL('../', s).href : null; } catch (e) { return null; }
  })();
  var API = ROOT && /^https?:$/.test(location.protocol) && new URL(ROOT).origin === location.origin ? ROOT + 'api/' : null;

  // ------------------------------------------------------------------ shapes
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function num(x) { return typeof x === 'number' && isFinite(x); }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }
  function freshTopic() { return { v: 1, updated: 0, stats: {}, sessions: [], cur: null, task: null, ai: null }; }
  function saneTopic(o) {
    if (!o || typeof o !== 'object' || o.v !== 1) return null;
    var b = freshTopic();
    Object.keys(b).forEach(function (k) { if (o[k] !== undefined && o[k] !== null) b[k] = o[k]; });
    if (!num(b.updated)) b.updated = 0;
    var stats = {};
    if (b.stats && typeof b.stats === 'object') Object.keys(b.stats).forEach(function (id) {
      var x = b.stats[id];
      if (x && typeof x === 'object' && typeof x.tag === 'string' && num(x.r) && num(x.w)) stats[id] = x;
    });
    b.stats = stats;
    b.sessions = Array.isArray(b.sessions) ? b.sessions.filter(function (s) { return s && num(s.t); }) : [];
    return b;
  }
  function sanePrefs(o) {
    var p = { lang: null, theme: null, updated: 0 };
    if (!o || typeof o !== 'object') return p;
    if (LANGS.indexOf(o.lang) >= 0) p.lang = o.lang;
    if (o.theme === 'light' || o.theme === 'dark') p.theme = o.theme;
    if (num(o.updated)) p.updated = o.updated;
    return p;
  }
  // Reads any progress document: the current format ({topics: {...}}), the old one-topic format ({state}),
  // or a bare old state. Returns {topicId: state} or null.
  function topicsOf(doc) {
    if (!doc || typeof doc !== 'object') return null;
    var out = {};
    if (doc.topics && typeof doc.topics === 'object') {
      Object.keys(doc.topics).forEach(function (id) { var st = TOPIC_ID.test(id) && saneTopic(doc.topics[id]); if (st) out[id] = st; });
      return out;
    }
    var old = saneTopic('state' in doc ? doc.state : doc);
    if (!old) return null;
    out[V1_TOPIC] = old;
    return out;
  }

  // ------------------------------------------------------------------ browser storage
  var mem = {};   // in-memory copy, so the open page keeps working when localStorage is blocked or full
  function lsGet(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  // False when this browser refuses to store anything (some private windows, blocked site data) or a write failed.
  var canStore = lsSet('dgt-probe', 1);
  try { localStorage.removeItem('dgt-probe'); } catch (e) { /* unavailable */ }
  function localIds() {
    var ids = {};
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k && k.indexOf(K_TOPIC) === 0) ids[k.slice(K_TOPIC.length)] = 1; } } catch (e) { /* unavailable */ }
    Object.keys(mem).forEach(function (id) { ids[id] = 1; });
    return Object.keys(ids).filter(function (id) { return TOPIC_ID.test(id); });
  }
  function loadTopic(id) { return mem[id] ? clone(mem[id]) : saneTopic(lsGet(K_TOPIC + id)); }
  function storeTopic(id, st) {
    mem[id] = clone(st);
    if (!lsSet(K_TOPIC + id, st) && canStore) { canStore = false; paintSync(); }
  }
  function dropTopic(id) {
    delete mem[id];
    try { localStorage.removeItem(K_TOPIC + id); } catch (e) { /* unavailable */ }
  }

  // One-time move of the old single-topic key. The old key is left in place as a fallback copy.
  (function migrate() {
    var old = lsGet(K_V1);
    if (!old || lsGet(K_TOPIC + V1_TOPIC)) return;
    var st = saneTopic(old); if (st) lsSet(K_TOPIC + V1_TOPIC, st);
    if (!lsGet(K_PREFS)) lsSet(K_PREFS, sanePrefs({ lang: old.lang, theme: old.theme, updated: num(old.updated) ? old.updated : 0 }));
  })();

  var P = sanePrefs(lsGet(K_PREFS));

  // ------------------------------------------------------------------ change notifications
  var listeners = [];
  function on(fn) { listeners.push(fn); }
  function emit(ev) { listeners.forEach(function (fn) { try { fn(ev); } catch (e) { console.error(e); } }); }

  // ------------------------------------------------------------------ remote copy (a Claude account, or an account on server.js)
  // A remote has kind and put(topicId, state) -> Promise, which rejects with {fatal: true} when retrying cannot help.
  var remote = null, mode = 'local', probing = true;
  var pending = {}, writing = false, timer = null, retryMs = 5000;

  function setMode(m) {
    if (m === mode) return;
    mode = m; paintSync(); emit({ type: 'mode' });
  }
  function queue(key) {
    if (!remote) return;
    pending[key] = true;
    clearTimeout(timer); retryMs = 5000; timer = setTimeout(flush, 700);
  }
  function flush() {
    clearTimeout(timer); timer = null;
    if (!remote || writing) return;
    var keys = Object.keys(pending); if (!keys.length) return;
    pending = {}; writing = true;
    var r = remote, failed = [], fatal = false;
    Promise.all(keys.map(function (k) {
      var data = loadTopic(k);
      if (!data) return null;
      return r.put(k, clone(data)).catch(function (e) { failed.push(k); if (e && e.fatal) fatal = true; });
    })).then(function () {
      writing = false;
      if (fatal) {
        remote = null; setMode('local');
        if (r.kind === 'account') checkAccount();   // the session ended (signed out elsewhere, or expired)
        return;
      }
      if (failed.length) {
        // Temporary problem (network down): try again later, backing off up to a minute.
        failed.forEach(function (k) { pending[k] = true; });
        setMode('local');
        timer = setTimeout(flush, retryMs); retryMs = Math.min(retryMs * 2, 60000);
        return;
      }
      retryMs = 5000; setMode(r.kind);
      if (Object.keys(pending).length) flush();
    });
  }
  // Bring browser and remote in line, topic by topic. how:
  //   'newer'   (the usual) the copy that changed last wins; newer browser copies are sent up.
  //   'merge'   this browser's progress has never been in this account (first sign-in here): both are combined
  //             question by question, as an import does, so nothing answered on either side is lost.
  //   'replace' this browser's progress was synced with another account: the signed-in account's copy replaces it.
  function reconcile(r, remoteTopics, ids, how) {
    var changed = [];
    remote = r;
    ids.forEach(function (id) {
      var loc = loadTopic(id), rem = remoteTopics[id];
      if (how === 'replace') {
        if (rem) { storeTopic(id, rem); changed.push(id); }
        else if (loc) { dropTopic(id); changed.push(id); }
      } else if (how === 'merge' && loc && rem) {
        var m = merge(rem, loc);
        m.updated = Math.max(Date.now(), loc.updated + 1, rem.updated + 1);
        storeTopic(id, m); changed.push(id); queue(id);
      } else if (rem && (!loc || rem.updated > loc.updated)) { storeTopic(id, rem); changed.push(id); }
      else if (loc && loc.updated > (rem ? rem.updated : 0)) queue(id);
    });
    flush();
    setMode(r.kind);
    if (changed.length) emit({ type: 'remote', topics: changed, prefs: false, force: how === 'replace' });
  }
  function withTimeout(p) {
    return Promise.race([p, new Promise(function (_, rej) { setTimeout(function () { rej(new Error('timeout')); }, 10000); })]);
  }

  function connectCloud(ids) {
    return Promise.all([window.claude.use('db'), window.claude.use('user')]).then(function (r) {
      var db = r[0], user = r[1];
      if (!db || !user) throw new Error('no db');
      return user.id().then(function (uid) {
        if (!uid) throw new Error('no user');
        // Topic 1 keeps the document name it had before topics existed.
        function ref(id) { return db.doc('data/users/' + uid + '/' + (id === V1_TOPIC ? 'topic1' : id)); }
        return withTimeout(Promise.all(ids.map(function (id) {
          return ref(id).get().then(function (snap) { return snap.exists ? saneTopic(clone((snap.data() || {}).state || null)) : null; });
        }))).then(function (states) {
          var topics = {}; ids.forEach(function (id, i) { if (states[i]) topics[id] = states[i]; });
          reconcile({
            kind: 'cloud',
            put: function (key, data) {
              return ref(key).set({ state: data }).catch(function (e) {
                throw { fatal: !(e && (e.code === 'unavailable' || e.code === 'resource_exhausted')) };
              });
            }
          }, topics, ids);
        });
      });
    });
  }

  // Another tab of this site changed something (an answer, or an import on the main screen): pick it up, so
  // this page shows it at once and never saves an older copy over it.
  window.addEventListener('storage', function (e) {
    if (!e.key) return;
    if (e.key.indexOf(K_TOPIC) === 0) {
      var id = e.key.slice(K_TOPIC.length); delete mem[id];
      emit({ type: 'remote', topics: [id], prefs: false });
    } else if (e.key === K_PREFS) {
      P = sanePrefs(lsGet(K_PREFS)); applyPrefs(); emit({ type: 'remote', topics: [], prefs: true });
    } else if (e.key === K_AUTH_PING) refreshAccount();
  });

  // ------------------------------------------------------------------ account (only with server.js)
  // server: this page can reach the accounts API. user: who is signed in, or null. google: Google sign-in is on.
  // billing: null, or (payments on) {accessDays, test, categories: {b: {price: {amount, currency} | null, until}}}:
  // the categories that are paid for, what each costs and, signed in, until when the user has it.
  var account = { checked: false, server: false, user: null, google: false, billing: null };

  // One request to the API. Resolves {status, ok, json, data, retryAfter} for any answer the server gives
  // (errors included); rejects {network: true} when there is no answer at all.
  function call(method, path, body) {
    if (!API) return Promise.reject({ network: true });
    var init = { method: method, credentials: 'same-origin', headers: { Accept: 'application/json' } };
    if (body !== undefined) { init.headers['Content-Type'] = 'application/json'; init.body = JSON.stringify(body); }
    return fetch(API + path, init).then(function (r) {
      return r.text().then(function (txt) {
        var data = null;
        try { data = JSON.parse(txt); } catch (e) { /* not JSON */ }
        var json = !!data && typeof data === 'object' && /json/.test(r.headers.get('content-type') || '');
        return { status: r.status, ok: r.ok, json: json, data: json ? data : {}, retryAfter: Number(r.headers.get('Retry-After')) || 0 };
      });
    }, function () { throw { network: true }; });
  }

  // Asks the server who is signed in. A static host answers /api/... with a 404 page, not JSON: no accounts.
  function checkAccount() {
    var p = API ? withTimeout(call('GET', 'auth/me')) : Promise.reject(new Error('no API'));
    return p.then(function (r) {
      if (!r.ok || !r.json) throw new Error('no accounts here');
      account = { checked: true, server: true, user: r.data.user || null, google: !!r.data.google, billing: r.data.billing || null };
    }).catch(function () {
      account = { checked: true, server: false, user: null, google: false, billing: null };
    }).then(function () { paintAccount(); paintMark(); emit({ type: 'account' }); });
  }

  // Signed in: every topic the account holds, reconciled with this browser's copy, and from then on each
  // answer is sent up as well as saved here.
  function connectServer() {
    var uid = account.user.id;
    return withTimeout(call('GET', 'progress')).then(function (r) {
      if (!r.ok || !r.json) throw new Error('progress unavailable');
      var topics = {};
      Object.keys(r.data.topics || {}).forEach(function (id) { var st = TOPIC_ID.test(id) && saneTopic(r.data.topics[id]); if (st) topics[id] = st; });
      var mark = lsGet(K_ACCOUNT);
      var how = !mark || mark.uid === undefined ? 'merge' : mark.uid === uid ? 'newer' : 'replace';
      var ids = localIds();
      Object.keys(topics).forEach(function (id) { if (ids.indexOf(id) < 0) ids.push(id); });
      reconcile({ kind: 'account', uid: uid, put: putServer }, topics, ids, how);
      lsSet(K_ACCOUNT, { uid: uid });
    });
  }
  function putServer(id, state) {
    return call('PUT', 'progress/' + id, { state: state }).then(function (r) {
      if (r.ok) return;
      if (r.status === 401 || r.status === 403) throw { fatal: true };     // no longer signed in
      if (r.status === 400 || r.status === 413) { console.warn('The server did not accept the progress of ' + id + ' (' + r.status + ')'); return; }
      throw { fatal: false };                                               // busy or down: try again later
    }, function () { throw { fatal: false }; });
  }

  // Another tab signed in or out, or the page came back from the browser's back/forward cache.
  function refreshAccount() {
    if (window.claude) return Promise.resolve();
    return checkAccount().then(function () {
      if (account.user && !(remote && remote.kind === 'account' && remote.uid === account.user.id)) return connectServer().catch(function () { /* stay local */ });
      if (!account.user && remote && remote.kind === 'account') { remote = null; pending = {}; setMode('local'); }
    });
  }
  window.addEventListener('pageshow', function (e) { if (e.persisted) refreshAccount(); });
  function ping() { try { localStorage.setItem(K_AUTH_PING, String(Date.now())); } catch (e) { /* unavailable */ } }

  // Progress still on its way to the account goes first (up to 3 s), then the session ends on the server.
  // This browser keeps its copy of the progress.
  function signOut() {
    flush();
    return new Promise(function (done) {
      var until = Date.now() + 3000;
      (function wait() { if ((!writing && !Object.keys(pending).length) || Date.now() > until) done(); else setTimeout(wait, 100); })();
    }).then(function () { return call('POST', 'auth/logout', {}); }).catch(function () { /* signed out on this page anyway */ }).then(function () {
      if (remote && remote.kind === 'account') { remote = null; pending = {}; setMode('local'); }
      account.user = null;
      // What is left of billing is what a guest gets from the server: the prices, and nobody's access.
      if (account.billing) Object.keys(account.billing.categories).forEach(function (c) { account.billing.categories[c].until = null; });
      ping();
      paintAccount();
      paintMark();
      emit({ type: 'account' });
    });
  }

  function here() { return location.pathname + location.search + location.hash; }
  // "Sign in", or the person's name opening a small menu. Not on the sign-in pages themselves (<body data-auth>).
  function paintAccount() {
    var bar = document.querySelector('.bar-in'); if (!bar) return;
    var el = document.getElementById('acct');
    if (!account.server || document.body.hasAttribute('data-auth')) { if (el) el.hidden = true; return; }
    if (!el) { el = document.createElement('div'); el.id = 'acct'; el.className = 'acct'; bar.appendChild(el); }
    el.hidden = false;
    var u = account.user;
    if (!u) {
      el.innerHTML = '<a class="btn" href="' + esc(ROOT + 'login.html?return=' + encodeURIComponent(here())) + '">' + esc(t('signIn')) + '</a>';
      return;
    }
    var short = u.firstName || u.email.split('@')[0];
    var full = (u.firstName + ' ' + u.lastName).trim() || short;
    el.innerHTML = '<details class="acct-menu"><summary class="btn" aria-label="' + esc(t('accountMenu') + ': ' + full) + '"><span class="nm">' + esc(short) + '</span></summary>' +
      '<div class="acct-pop"><p class="acct-who"><b>' + esc(full) + '</b><span>' + esc(u.email) + '</span></p>' +
      '<a href="' + esc(ROOT + 'account.html') + '">' + esc(t('account')) + '</a>' +
      '<button type="button" data-acct="signout">' + esc(t('signOut')) + '</button></div></details>';
  }

  // ------------------------------------------------------------------ watermark
  // No web page can stop screenshots, screen recording or a phone camera. Instead, on a topic that needs an
  // account (not Topic 1, the free demo; the same rule as privateCategory in server/static.js), the signed-in
  // person's email and today's date are laid faintly over the whole window. Every screenshot, recording and
  // printout of the page then shows whose account it came from. It is an SVG, not a CSS background, so that
  // printing keeps it.
  var SVG = 'http://www.w3.org/2000/svg';
  function svgEl(name, attrs) {
    var el = document.createElementNS(SVG, name);
    Object.keys(attrs).forEach(function (k) { el.setAttribute(k, attrs[k]); });
    return el;
  }
  function paintMark() {
    var id = window.DGT_DATA && window.DGT_DATA.topic, u = account.user, old = document.getElementById('wm');
    var d = new Date(), pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var lines = u && TOPIC_ID.test(id || '') && !/-01$/.test(id)
      ? [u.email, 'DGT Study Desk · ' + d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate())] : null;
    var key = lines ? lines.join('\n') : '';
    if (old && old.getAttribute('data-for') === key) return;
    if (old) old.parentNode.removeChild(old);
    if (!lines) return;
    // One tile holds the text; the tiles repeat across the window, slanted. The tile is as wide as the longer
    // line, measured once drawn and again when the web font has loaded (a guess until then).
    var svg = svgEl('svg', { id: 'wm', 'class': 'wm', 'aria-hidden': 'true', focusable: 'false', 'data-for': key });
    var pat = svgEl('pattern', { id: 'wm-tile', width: Math.max(lines[0].length, lines[1].length) * 9 + 94, height: 170,
      patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(-24)' });
    var texts = lines.map(function (s, i) { var tx = svgEl('text', { x: 24, y: 70 + i * 22 }); tx.textContent = s; pat.appendChild(tx); return tx; });
    var defs = svgEl('defs', {}); defs.appendChild(pat); svg.appendChild(defs);
    svg.appendChild(svgEl('rect', { width: '100%', height: '100%', fill: 'url(#wm-tile)' }));
    document.body.appendChild(svg);
    function fit() {
      var n = 0;
      texts.forEach(function (tx) { try { n = Math.max(n, tx.getComputedTextLength()); } catch (e) { /* not drawn */ } });
      if (n > 0) pat.setAttribute('width', Math.max(300, Math.ceil(n) + 94));
    }
    fit();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  }

  // ------------------------------------------------------------------ public: topics
  function saveTopic(id, st) {
    st.updated = Date.now();
    storeTopic(id, st);
    queue(id);
  }
  function topicSummary(id) {
    var st = loadTopic(id); if (!st) return null;
    var aiIds = {};
    if (st.ai && Array.isArray(st.ai.questions)) st.ai.questions.forEach(function (q) { if (q && q.id) aiIds[q.id] = 1; });
    var s = { r: 0, w: 0, seen: 0, open: 0, unfinished: !!st.cur, tests: st.sessions.length, updated: st.updated };
    Object.keys(st.stats).forEach(function (qid) {
      var x = st.stats[qid], ai = qid.indexOf('ai') === 0;
      s.r += x.r; s.w += x.w;
      if (!ai) s.seen++;
      if (x.w > 0 && x.streak < 2 && (!ai || aiIds[qid])) s.open++;
    });
    return s;
  }

  // ------------------------------------------------------------------ public: export / import
  function exportDoc() {
    var topics = {};
    localIds().forEach(function (id) {
      var st = loadTopic(id);
      if (st && (Object.keys(st.stats).length || st.sessions.length || st.cur)) topics[id] = st;
    });
    return { app: 'dgt-study-desk', kind: 'progress', v: 2, saved: new Date().toISOString(), prefs: P, topics: topics };
  }
  // Per question, keep whichever record was answered most recently, so moving back and forth between
  // devices never loses anything. Tests in the history are combined. The unfinished test, study task and
  // Claude's questions come from whichever side changed last.
  function merge(base, inc) {
    var out = clone(base);
    Object.keys(inc.stats).forEach(function (id) {
      var a = out.stats[id], b = inc.stats[id];
      if (!a || (b.last || 0) > (a.last || 0)) out.stats[id] = b;
    });
    var seen = {};
    out.sessions = base.sessions.concat(inc.sessions).filter(function (s) {
      var k = [s.t, s.mode, s.total, s.good].join('|');
      if (seen[k]) return false; seen[k] = true; return true;
    }).sort(function (a, b) { return b.t - a.t; }).slice(0, 30);
    if (inc.updated > base.updated) { out.cur = inc.cur; out.task = inc.task; out.ai = inc.ai; }
    return out;
  }
  // Merges a parsed export (or an old one-topic export, or an old progress/progress.json) into localStorage and
  // tells every page: this one through the 'import' event, other open tabs through the storage event.
  // Language and theme stay as they are. Returns {topics, questions, tests, date} or null when it is not progress.
  function importDoc(doc) {
    var inc = topicsOf(doc);
    if (!inc || !Object.keys(inc).length) return null;
    var sum = { topics: 0, questions: 0, tests: 0, date: 0 };
    Object.keys(inc).forEach(function (id) {
      var st = inc[id];
      saveTopic(id, merge(loadTopic(id) || freshTopic(), st));
      sum.topics++; sum.questions += Object.keys(st.stats).length; sum.tests += st.sessions.length;
      sum.date = Math.max(sum.date, st.updated);
    });
    emit({ type: 'import', topics: Object.keys(inc) });
    return sum;
  }

  // ------------------------------------------------------------------ public: preferences + header
  function pageLangs() { return (document.documentElement.getAttribute('data-langs') || 'en es').split(/\s+/); }
  // The language the reader asked for (or their browser's), whether or not this page has it.
  function wanted() {
    if (P.lang) return P.lang;
    var nav = (navigator.language || 'en').toLowerCase();
    for (var i = 1; i < LANGS.length; i++) if (nav.indexOf(LANGS[i]) === 0) return LANGS[i];
    return 'en';
  }
  // The language this page is shown in: the wanted one, or English when the page is not translated into it.
  function lang() { var w = wanted(); return pageLangs().indexOf(w) >= 0 ? w : 'en'; }
  function locale() { return { en: 'en-GB', es: 'es-ES', uk: 'uk-UA' }[lang()]; }

  // A price from the server ({amount in cents, currency}) as the reader writes it: "19,99 €", "€19.99".
  function money(p) {
    if (!p) return '';
    try { return new Intl.NumberFormat(locale(), { style: 'currency', currency: p.currency.toUpperCase(), currencyDisplay: 'narrowSymbol' }).format(p.amount / 100); }
    catch (e) { return (p.amount / 100).toFixed(2) + ' ' + String(p.currency).toUpperCase(); }
  }
  // How long a pass lasts, in whole years or months when it divides evenly: "1 year", "6 meses", "90 днів".
  var UNITS = {
    en: { year: { one: '{n} year', other: '{n} years' }, month: { one: '{n} month', other: '{n} months' }, day: { one: '{n} day', other: '{n} days' } },
    es: { year: { one: '{n} año', other: '{n} años' }, month: { one: '{n} mes', other: '{n} meses' }, day: { one: '{n} día', other: '{n} días' } },
    uk: {
      year: { one: '{n} рік', few: '{n} роки', many: '{n} років', other: '{n} року' },
      month: { one: '{n} місяць', few: '{n} місяці', many: '{n} місяців', other: '{n} місяця' },
      day: { one: '{n} день', few: '{n} дні', many: '{n} днів', other: '{n} дня' }
    }
  };
  function period(days) {
    var u = days % 365 === 0 ? ['year', days / 365] : days % 30 === 0 ? ['month', days / 30] : ['day', days];
    var forms = (UNITS[lang()] || UNITS.en)[u[0]], form = 'other';
    try { form = new Intl.PluralRules(locale()).select(u[1]); } catch (e) { /* very old browser */ }
    return (forms[form] || forms.other).replace('{n}', u[1]);
  }
  function t(k) { return TXT[lang()][k] || TXT.en[k] || k; }
  function theme() {
    if (P.theme) return P.theme;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  function setPrefs(patch) {
    Object.keys(patch).forEach(function (k) { P[k] = patch[k]; });
    P.updated = Date.now(); lsSet(K_PREFS, P);
    applyPrefs();
  }
  function paintSync() {
    var el = document.getElementById('sync'); if (!el) return;
    el.className = 'sync' + (mode !== 'local' || canStore ? ' on' : '');
    el.lastChild.textContent = t(mode !== 'local' ? 'saveCloud' : canStore ? 'saveLocal' : 'saveOff');
  }
  function paintNote(lg) {
    var w = wanted(), msg = w !== lg ? NOT_HERE[w] : null, el = document.getElementById('langnote');
    if (!msg) { if (el) el.hidden = true; return; }
    var bar = document.querySelector('.bar'); if (!bar) return;
    if (!el) {
      el = document.createElement('p'); el.id = 'langnote'; el.className = 'langnote'; el.setAttribute('role', 'note');
      bar.parentNode.insertBefore(el, bar.nextSibling);
    }
    el.lang = w; el.textContent = msg; el.hidden = false;
  }
  // The language menu shows the reader's choice. On a page not translated into it (a B page when Ukrainian
  // is chosen) the menu gets that language as an extra entry, so it still shows the choice, and picking
  // English or Spanish there is a real change.
  function paintLangMenu() {
    var sel = document.getElementById('lang-select'); if (!sel) return;
    var w = wanted(), extra = sel.querySelector('option[data-extra]');
    if (pageLangs().indexOf(w) < 0) {
      if (!extra) { extra = document.createElement('option'); extra.setAttribute('data-extra', ''); sel.appendChild(extra); }
      extra.value = w; extra.lang = w; extra.textContent = NAMES[w] || w;
    } else if (extra) sel.removeChild(extra);
    sel.value = w;
  }
  function applyPrefs() {
    var root = document.documentElement, lg = lang(), th = theme();
    root.setAttribute('data-lang', lg); root.setAttribute('lang', lg);
    if (P.theme) root.setAttribute('data-theme', P.theme); else root.removeAttribute('data-theme');
    paintLangMenu();
    paintNote(lg);
    ['light', 'dark'].forEach(function (x) { var b = document.getElementById('theme-' + x); if (b) { b.setAttribute('aria-pressed', String(x === th)); b.textContent = t(x); } });
    paintSync();
    paintAccount();
    emit({ type: 'prefs' });
  }
  // A page may set DGT.beforeLang = function (newLang) { return afterFn; } to keep its scroll position.
  document.addEventListener('click', function (ev) {
    var el = ev.target.closest('[data-theme-btn]'); if (el) setPrefs({ theme: el.getAttribute('data-theme-btn') });
    if (ev.target.closest('[data-acct="signout"]')) signOut();
    var menu = document.querySelector('.acct-menu[open]');
    if (menu && !menu.contains(ev.target)) menu.removeAttribute('open');
  });
  document.addEventListener('keydown', function (ev) {
    var menu = ev.key === 'Escape' && document.querySelector('.acct-menu[open]');
    if (menu) { menu.removeAttribute('open'); menu.querySelector('summary').focus(); }
  });
  document.addEventListener('change', function (ev) {
    var el = ev.target; if (!el || el.id !== 'lang-select') return;
    var lg = el.value; if (LANGS.indexOf(lg) < 0 || lg === wanted()) return;
    var after = typeof api.beforeLang === 'function' ? api.beforeLang(lg) : null;
    setPrefs({ lang: lg });
    if (typeof after === 'function') after();
  });

  // ------------------------------------------------------------------ start
  // ids: the topics this page needs from a Claude account.
  function start(ids) {
    applyPrefs();
    var p = window.claude && typeof window.claude.use === 'function' ? connectCloud(ids || [])
      : checkAccount().then(function () { if (account.user) return connectServer(); });
    return p.catch(function () { /* stay on browser storage */ }).then(function () {
      probing = false; emit({ type: 'ready' });
    });
  }

  var api = {
    start: start, on: on,
    lang: lang, locale: locale, theme: theme, setPrefs: setPrefs,
    mode: function () { return mode; }, probing: function () { return probing; }, canStore: function () { return canStore; },
    loadTopic: loadTopic, saveTopic: saveTopic, freshTopic: freshTopic, topicSummary: topicSummary, flush: flush,
    exportDoc: exportDoc, importDoc: importDoc,
    last: function () { try { return localStorage.getItem(K_LAST); } catch (e) { return null; } },
    setLast: function (id) { try { localStorage.setItem(K_LAST, id); } catch (e) { /* unavailable */ } },
    // accounts (js/auth.js): the site root, an API call, who is signed in, and telling other tabs
    root: function () { return ROOT; },
    call: call,
    // billing is a copy: a page that changes what it gets cannot change what the next caller sees
    account: function () { return { checked: account.checked, server: account.server, user: account.user, google: account.google, billing: account.billing && clone(account.billing) }; },
    money: money, period: period,
    refreshAccount: refreshAccount,
    authChanged: ping,
    signOut: signOut,
    beforeLang: null
  };
  window.DGT = api;
})();
