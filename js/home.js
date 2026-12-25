// Main screen: choose a licence category, then one of its topics. Shows progress per topic and holds
// Export / Import for the progress of all topics (a JSON file, to back it up or move it to another device). Categories and topics come from js/catalog.js.
//   index.html      categories
//   index.html#b    topics of category B (#a for A1 / A2, #am for AM)
(function () {
  'use strict';
  var CATS = window.DGT_CATALOG.categories;

  var TXT = {
    en: {
      eyebrow: 'Spanish driving theory · DGT exam', chooseH: 'Choose your licence',
      chooseLead: 'Pick the category you are studying for, then a topic. Each topic has study notes and tests, and your progress is saved as you go.',
      catReady: '{r} of {n} topics ready', catAnswers: '{a} answers given', cont: 'Continue: {c}, Topic {n}',
      allCats: '‹ All categories', topicsLead: '{n} topics. Topics marked “Coming soon” are not written yet.',
      topic: 'Topic', soon: 'Coming soon', notStarted: 'Not started', inProgress: 'In progress', unfinished: 'Unfinished test',
      qs: '{q} questions', seen: '{s} of {q} seen', acc: '{p} % correct', openErr: '{o} open mistakes',
      xfer: 'Back up or move your progress', export: 'Export progress', import: 'Import progress',
      xferNote: 'Export saves the progress of every topic to one file. On another device or browser, open this main screen and import that file. It is merged with any progress already there, keeping the most recent result for each question.',
      xferLocal: 'Progress is kept in this browser only: clearing its site data, or switching to another browser, starts you from zero. Export now and then to keep a backup.',
      exported: 'Progress exported to {f}. Look in your Downloads folder.',
      imported: 'Imported progress from {d} (topics: {k}, questions: {n}, finished tests: {m}) and merged it with the progress here.',
      importBad: 'That file is not a DGT Study Desk progress file, so nothing was changed.',
      xferAccount: 'With an account, your progress is saved for you and follows you to every device where you sign in, with no files to move.',
      xferSignIn: 'Sign in', xferRegister: 'Create an account',
      locked: 'Topic 1 is open to everyone. Sign in to open the other topics. An account is free and keeps your progress on every device.',
      lockedStatic: 'Topic 1 is a free demo. The other topics are for registered users of the full site.', fullSite: 'Open the full site',
      signInChip: 'Sign in', accountOnly: 'Account only',
      lockedPaid: 'Topic 1 is open to everyone. The other topics of this category need an account and a one-time pass.',
      lockedBuy: 'Topic 1 is open to everyone. Unlock the other topics of this category with a one-time pass.',
      pass: 'Pass: {p} for {d}, VAT included. One payment, no subscription.', passNoPrice: 'Pass: {d} of access. One payment, no subscription.',
      unlock: 'Unlock {c}', lockedChip: 'Locked',
      xferSynced: 'Signed in as {n}: your progress is saved to your account and is there on every device where you sign in. Export still makes an extra copy.'
    },
    es: {
      eyebrow: 'Teoría del permiso de conducir · Examen de la DGT', chooseH: 'Elige tu permiso',
      chooseLead: 'Elige el permiso que estás preparando y después un tema. Cada tema tiene apuntes y tests, y tu progreso se guarda sobre la marcha.',
      catReady: '{r} de {n} temas disponibles', catAnswers: '{a} respuestas dadas', cont: 'Continuar: {c}, tema {n}',
      allCats: '‹ Todos los permisos', topicsLead: '{n} temas. Los marcados como «Próximamente» aún no están escritos.',
      topic: 'Tema', soon: 'Próximamente', notStarted: 'Sin empezar', inProgress: 'En curso', unfinished: 'Test sin terminar',
      qs: '{q} preguntas', seen: '{s} de {q} vistas', acc: '{p} % de aciertos', openErr: '{o} errores pendientes',
      xfer: 'Copia de seguridad y traslado del progreso', export: 'Exportar progreso', import: 'Importar progreso',
      xferNote: 'Exportar guarda el progreso de todos los temas en un archivo. En otro dispositivo o navegador, abre esta pantalla principal e importa ese archivo. Se combina con el progreso que ya haya allí y se conserva el resultado más reciente de cada pregunta.',
      xferLocal: 'El progreso se guarda solo en este navegador: si borras sus datos de sitios o cambias de navegador, empiezas de cero. Exporta de vez en cuando para tener una copia.',
      exported: 'Progreso exportado a {f}. Búscalo en tu carpeta de Descargas.',
      imported: 'Progreso del {d} importado (temas: {k}, preguntas: {n}, tests terminados: {m}) y combinado con el progreso de aquí.',
      importBad: 'Ese archivo no es un archivo de progreso de DGT Study Desk, así que no se ha cambiado nada.',
      xferAccount: 'Con una cuenta, tu progreso queda guardado y te acompaña en todos los dispositivos en los que inicies sesión, sin mover archivos.',
      xferSignIn: 'Iniciar sesión', xferRegister: 'Crear una cuenta',
      locked: 'El tema 1 está abierto a todos. Inicia sesión para abrir los demás temas. La cuenta es gratuita y guarda tu progreso en todos tus dispositivos.',
      lockedStatic: 'El tema 1 es una demo gratuita. Los demás temas son para usuarios registrados del sitio completo.', fullSite: 'Abrir el sitio completo',
      signInChip: 'Inicia sesión', accountOnly: 'Solo con cuenta',
      lockedPaid: 'El tema 1 está abierto a todos. Los demás temas de este permiso necesitan una cuenta y un pase de pago único.',
      lockedBuy: 'El tema 1 está abierto a todos. Desbloquea los demás temas de este permiso con un pase de pago único.',
      pass: 'Pase: {p} por {d}, IVA incluido. Un solo pago, sin suscripción.', passNoPrice: 'Pase: {d} de acceso. Un solo pago, sin suscripción.',
      unlock: 'Desbloquear {c}', lockedChip: 'Bloqueado',
      xferSynced: 'Has iniciado sesión como {n}: tu progreso se guarda en tu cuenta y lo tienes en todos los dispositivos en los que inicies sesión. Exportar sigue haciendo una copia adicional.'
    },
    uk: {
      eyebrow: 'Теорія іспиту на посвідчення водія в Іспанії · Іспит DGT', chooseH: 'Оберіть категорію',
      chooseLead: 'Оберіть категорію, до якої готуєтеся, а потім тему. У кожній темі є конспект і тести, а ваш прогрес зберігається автоматично.',
      catReady: 'Готово тем: {r} з {n}', catAnswers: 'відповідей: {a}', cont: 'Продовжити: {c}, тема {n}',
      allCats: '‹ Усі категорії', topicsLead: 'Тем: {n}. Теми з позначкою «Незабаром» ще не написані.',
      topic: 'Тема', soon: 'Незабаром', notStarted: 'Не розпочато', inProgress: 'Триває', unfinished: 'Незавершений тест',
      qs: 'Питань: {q}', seen: 'переглянуто {s} з {q}', acc: 'правильних {p} %', openErr: 'невиправлених помилок: {o}',
      xfer: 'Резервна копія та перенесення прогресу', export: 'Експортувати прогрес', import: 'Імпортувати прогрес',
      xferNote: 'Експорт зберігає прогрес усіх тем в один файл. На іншому пристрої чи в іншому браузері відкрийте цей головний екран та імпортуйте файл. Його буде об’єднано з наявним там прогресом: для кожного питання залишиться найсвіжіший результат.',
      xferLocal: 'Прогрес зберігається лише в цьому браузері: якщо очистити дані сайту чи перейти в інший браузер, усе почнеться з нуля. Час від часу робіть експорт, щоб мати резервну копію.',
      exported: 'Прогрес експортовано у файл {f}. Шукайте його в папці «Завантаження».',
      imported: 'Імпортовано прогрес від {d} (тем: {k}, питань: {n}, завершених тестів: {m}) і об’єднано з тутешнім.',
      importBad: 'Цей файл не є файлом прогресу DGT Study Desk, тому нічого не змінено.',
      onlyEnEs: 'Теми цієї категорії поки є лише англійською та іспанською.', enEs: 'англійською та іспанською',
      xferAccount: 'З обліковим записом ваш прогрес зберігається автоматично й доступний на кожному пристрої, де ви ввійдете, без перенесення файлів.',
      xferSignIn: 'Увійти', xferRegister: 'Створити обліковий запис',
      locked: 'Тема 1 відкрита для всіх. Увійдіть, щоб відкрити інші теми. Обліковий запис безкоштовний і зберігає ваш прогрес на всіх пристроях.',
      lockedStatic: 'Тема 1 — безкоштовна демоверсія. Інші теми доступні зареєстрованим користувачам повної версії сайту.', fullSite: 'Відкрити повну версію сайту',
      signInChip: 'Увійдіть', accountOnly: 'Лише з обліковим записом',
      lockedPaid: 'Тема 1 відкрита для всіх. Для інших тем цієї категорії потрібні обліковий запис і разова оплата доступу.',
      lockedBuy: 'Тема 1 відкрита для всіх. Відкрийте інші теми цієї категорії разовою оплатою доступу.',
      pass: 'Доступ: {p} на {d}, ПДВ включено. Один платіж, без підписки.', passNoPrice: 'Доступ на {d}. Один платіж, без підписки.',
      unlock: 'Відкрити доступ: {c}', lockedChip: 'Закрито',
      xferSynced: 'Ви ввійшли як {n}: прогрес зберігається у вашому обліковому записі й доступний на кожному пристрої, де ви ввійдете. Експорт і далі створює додаткову копію.'
    }
  };

  var xferMsg = null;   // {k, p, ok}: result of the last export or import

  function lang() { return DGT.lang(); }
  function t(k) { return TXT[lang()][k] || TXT.en[k] || k; }
  // Categories whose topics are not all in the reader's language say so (their titles fall back to English).
  function translated(c) { return c.topics.every(function (tp) { return !tp.page || (tp.langs || []).indexOf(lang()) >= 0; }); }
  function fmt(k, p) { return t(k).replace(/\{(\w)\}/g, function (_, x) { return p && p[x] !== undefined ? p[x] : ''; }); }
  function L(o) { return o ? (o[lang()] || o.en || '') : ''; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pct(r, w) { return r + w ? Math.round(100 * r / (r + w)) : 0; }
  function findCat(id) { for (var i = 0; i < CATS.length; i++) if (CATS[i].id === id) return CATS[i]; return null; }
  function route() { return findCat(location.hash.slice(1)); }
  function title(tp) { return tp.title ? L(tp.title) : t('topic') + ' ' + tp.n; }
  function band(eyebrow, h1, lead) {
    return '<div class="band"><div class="eyebrow">' + esc(eyebrow) + '</div><h1 tabindex="-1">' + esc(h1) + '</h1><p>' + esc(lead) + '</p></div>';
  }
  function lastTopic() {
    var id = DGT.last();
    for (var i = 0; i < CATS.length; i++) for (var j = 0; j < CATS[i].topics.length; j++) {
      var tp = CATS[i].topics[j];
      if (tp.id === id && tp.page) return { c: CATS[i], tp: tp };
    }
    return null;
  }

  // ------------------------------------------------------------------ screens
  function renderCats() {
    var h = band(t('eyebrow'), t('chooseH'), t('chooseLead'));
    var last = lastTopic();
    if (last) h += '<div class="actions"><a class="btn primary" href="' + esc(last.tp.page) + '">' + esc(fmt('cont', { c: L(last.c.name), n: last.tp.n })) + '</a></div>';
    h += '<div class="cats">';
    CATS.forEach(function (c) {
      var ready = 0, answers = 0;
      c.topics.forEach(function (tp) {
        if (tp.page) ready++;
        var s = DGT.topicSummary(tp.id); if (s) answers += s.r + s.w;
      });
      h += '<a class="cat" href="#' + esc(c.id) + '"><span class="cat-tag">' + esc(c.tag) + '</span>' +
        '<span class="cat-name">' + esc(L(c.name)) + '</span><span class="cat-sub">' + esc(L(c.sub)) + '</span>' +
        '<span class="cat-meta">' + esc(fmt('catReady', { r: ready, n: c.topics.length })) + (answers ? ' · ' + esc(fmt('catAnswers', { a: answers })) : '') +
        (translated(c) ? '' : ' · ' + esc(t('enEs'))) + '</span></a>';
    });
    return h + '</div>';
  }

  // Who may open topics 2 to 13 of category c here: null (everything is open: signed in with access, or
  // opened from disk), 'server' (a guest on the real site: sign in first), 'paid' (a guest, and the category
  // also needs a pass), 'buy' (signed in, but the category's pass is not bought) or 'static' (a copy on a
  // static host, without accounts).
  function locking(c) {
    var a = DGT.account();
    if (!a.checked || !/^https?:$/.test(location.protocol)) return null;
    if (!a.server) return 'static';
    var pass = a.billing && a.billing.categories[c.id];
    if (!a.user) return pass ? 'paid' : 'server';
    return pass && !(pass.until > Date.now()) ? 'buy' : null;
  }
  function passText(c) {
    var b = DGT.account().billing, pass = b.categories[c.id], d = DGT.period(b.accessDays);
    return pass.price ? fmt('pass', { p: DGT.money(pass.price), d: d }) : fmt('passNoPrice', { d: d });
  }
  // The full site's address, for a static copy: <meta name="dgt-full-site"> in index.html, filled in when
  // GitHub Pages is published (deploy-pages.yml). Only an https:// address is used.
  function fullSite() {
    var m = document.querySelector('meta[name="dgt-full-site"]'), v = m && m.getAttribute('content');
    return v && /^https:\/\/[^\s"<>]+$/.test(v) ? v : '';
  }

  function renderTopics(c) {
    var h = '<a class="back-link" href="#">' + esc(t('allCats')) + '</a>';
    h += band(L(c.sub) + ' · DGT', L(c.name), fmt('topicsLead', { n: c.topics.length }) + (translated(c) ? '' : ' ' + t('onlyEnEs')));
    // The server opens only Topic 1 of each category to guests (privateCategory in server/static.js); say so before
    // they click another. On the server the link still works and leads through sign-in. A static copy
    // (GitHub Pages) has no server and only publishes Topic 1, so the others are not links there.
    // With payments on, a category with a price also needs its pass (server/billing.js); the topics still link,
    // and the server sends the reader to the account page to buy it.
    var lock = locking(c), back = encodeURIComponent(location.pathname + location.hash);
    if (lock === 'server' || lock === 'paid') {
      h += '<p class="note">' + esc(t(lock === 'paid' ? 'lockedPaid' : 'locked')) + (lock === 'paid' ? ' ' + esc(passText(c)) : '') +
        ' <a href="login.html?return=' + back + '">' + esc(t('xferSignIn')) + '</a> · ' +
        '<a href="register.html?return=' + back + '">' + esc(t('xferRegister')) + '</a></p>';
    } else if (lock === 'buy') {
      h += '<p class="note">' + esc(t('lockedBuy')) + ' ' + esc(passText(c)) + '</p><div class="actions">' +
        '<a class="btn primary" href="account.html?buy=' + encodeURIComponent(c.id) + '&amp;return=' + back + '">' + esc(fmt('unlock', { c: L(c.name) })) + '</a></div>';
    } else if (lock === 'static') {
      var full = fullSite();
      h += '<p class="note">' + esc(t('lockedStatic')) + (full ? ' <a href="' + esc(full) + '">' + esc(t('fullSite')) + '</a>' : '') + '</p>';
    }
    h += '<ol class="topics">';
    c.topics.forEach(function (tp) {
      if (tp.page && lock === 'static' && tp.n !== 1) {
        h += '<li><div class="topic soon"><span class="tn">' + tp.n + '</span><span class="tb"><span class="tt">' + esc(title(tp)) + '</span></span>' +
          '<span class="chip new">' + esc(t('accountOnly')) + '</span></div></li>';
        return;
      }
      if (!tp.page) {
        h += '<li><div class="topic soon"><span class="tn">' + tp.n + '</span><span class="tb"><span class="tt">' + esc(title(tp)) + '</span></span>' +
          '<span class="chip new">' + esc(t('soon')) + '</span></div></li>';
        return;
      }
      var s = DGT.topicSummary(tp.id), n = s ? s.r + s.w : 0, q = tp.questions;
      var chip = (lock === 'server' || lock === 'paid') && tp.n !== 1 ? ['new', 'signInChip'] : lock === 'buy' && tp.n !== 1 ? ['new', 'lockedChip'] :
        !n ? ['new', 'notStarted'] : s.unfinished ? ['mid', 'unfinished'] : ['go', 'inProgress'];
      var facts = [fmt('qs', { q: q })];
      if (n) {
        facts.push(fmt('seen', { s: Math.min(s.seen, q), q: q }), fmt('acc', { p: pct(s.r, s.w) }));
        if (s.open) facts.push(fmt('openErr', { o: s.open }));
      }
      h += '<li><a class="topic ready" href="' + esc(tp.page) + '"><span class="tn">' + tp.n + '</span><span class="tb">' +
        '<span class="tt">' + esc(title(tp)) + '</span><span class="ts">' + esc(facts.join(' · ')) + '</span>' +
        (n ? '<span class="meter" aria-hidden="true"><span style="width:' + Math.round(100 * Math.min(s.seen, q) / (q || 1)) + '%"></span></span>' : '') +
        '</span><span class="chip ' + chip[0] + '">' + esc(t(chip[1])) + '</span><span class="arrow" aria-hidden="true">›</span></a></li>';
    });
    return h + '</ol>';
  }

  function renderXfer() {
    var has = Object.keys(DGT.exportDoc().topics).length > 0;
    var h = '<section class="xfer"><div class="sub">' + esc(t('xfer')) + '</div><p class="note">' + esc(t('xferNote')) + '</p>';
    if (!DGT.probing() && DGT.mode() === 'local' && !window.claude) h += '<p class="note">' + esc(t('xferLocal')) + '</p>';
    var acct = DGT.account(), back = encodeURIComponent(location.pathname + location.hash);
    if (acct.server && !acct.user) {
      h += '<p class="note">' + esc(t('xferAccount')) + ' <a href="login.html?return=' + back + '">' + esc(t('xferSignIn')) + '</a> · ' +
        '<a href="register.html?return=' + back + '">' + esc(t('xferRegister')) + '</a></p>';
    } else if (acct.user && DGT.mode() === 'account') h += '<p class="note">' + esc(fmt('xferSynced', { n: acct.user.email })) + '</p>';
    h += '<div class="actions">';
    if (has) h += '<button class="btn" data-act="export">' + esc(t('export')) + '</button>';
    h += '<button class="btn" data-act="import">' + esc(t('import')) + '</button></div>';
    if (xferMsg) h += '<p class="xmsg ' + (xferMsg.ok ? 'ok' : 'no') + '" role="status">' + esc(fmt(xferMsg.k, xferMsg.p)) + '</p>';
    return h + '</section>';
  }

  function render() {
    var el = document.getElementById('home'); if (!el) return;
    var c = route();
    el.innerHTML = (c ? renderTopics(c) : renderCats()) + renderXfer();
    document.title = (c ? L(c.name) + ' · ' : '') + 'DGT Study Desk';
  }

  // ------------------------------------------------------------------ export / import
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function exportFile() {
    var d = new Date(), name = 'dgt-progress-' + d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate()) + '.json';
    var url = URL.createObjectURL(new Blob([JSON.stringify(DGT.exportDoc(), null, 2) + '\n'], { type: 'application/json' }));
    var a = document.createElement('a'); a.href = url; a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
    xferMsg = { k: 'exported', p: { f: name }, ok: true }; render();
  }
  // Reads the chosen file and merges it into localStorage (DGT.importDoc). The screen is drawn again from the
  // merged progress straight away; topic pages open in other tabs update themselves through the storage event.
  function importText(text) {
    var doc = null;
    try { doc = JSON.parse(String(text)); } catch (e) { /* not JSON */ }
    var sum = DGT.importDoc(doc);
    if (!sum) { xferMsg = { k: 'importBad', ok: false }; return render(); }
    var d = sum.date ? new Date(sum.date).toLocaleDateString(DGT.locale(), { day: 'numeric', month: 'short', year: 'numeric' }) : '–';
    xferMsg = { k: 'imported', p: { d: d, k: sum.topics, n: sum.questions, m: sum.tests }, ok: true };
    render();
  }
  // One hidden file input that stays in the page: Safari (and iOS) may never report the chosen file to an
  // input that is not in the document. Clearing it after each pick lets the same file be chosen again.
  var picker = null;
  function importFile() {
    if (!picker) {
      picker = document.createElement('input');
      picker.type = 'file'; picker.accept = '.json,application/json';
      picker.className = 'picker'; picker.tabIndex = -1; picker.setAttribute('aria-hidden', 'true');
      picker.addEventListener('change', function () {
        var f = picker.files && picker.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () { importText(rd.result); };
        rd.onerror = function () { xferMsg = { k: 'importBad', ok: false }; render(); };
        rd.readAsText(f);
        picker.value = '';
      });
      document.body.appendChild(picker);
    }
    picker.click();
  }

  // ------------------------------------------------------------------ events + boot
  document.addEventListener('click', function (ev) {
    var el = ev.target.closest('[data-act]'); if (!el) return;
    var act = el.getAttribute('data-act');
    if (act === 'export') exportFile();
    else if (act === 'import') importFile();
  });
  window.addEventListener('hashchange', function () {
    xferMsg = null; render(); window.scrollTo(0, 0);
    var h1 = document.querySelector('#home h1'); if (h1) h1.focus({ preventScroll: true });
  });
  DGT.on(function (ev) { if (ev.type !== 'import') render(); });

  var ids = [];
  CATS.forEach(function (c) { c.topics.forEach(function (tp) { if (tp.page) ids.push(tp.id); }); });
  DGT.start(ids);
  render();
})();
