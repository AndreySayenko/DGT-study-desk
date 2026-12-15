// Sign-in (login.html), registration (register.html) and the account page (account.html). Which one is
// drawn comes from <body data-auth="login|register|account">. With payments on, the account page also lists
// the paid categories: until when each is open, and a button that opens Stripe Checkout to buy or extend it.
// Stripe sends the buyer back to account.html?paid=<category>&session_id=…, and the page asks the server to
// confirm that payment (server/billing.js). Talks to the server's /api/ through
// DGT.call (js/shared.js). The server checks everything again; the checks here only give quicker feedback.
// Error codes from the server (server/validate.js) are turned into text here, in English, Spanish and Ukrainian.
(function () {
  'use strict';
  var VIEW = document.body.getAttribute('data-auth');
  var NAME_MAX = 60, PW_MIN = 12, PW_MAX = 128;          // as in server/validate.js

  var TXT = {
    en: {
      eyebrow: 'DGT Study Desk account',
      loginH: 'Sign in', loginLead: 'Sign in to keep your progress in your account and carry on where you left off, on any device.',
      registerH: 'Create your account', registerLead: 'With an account, your progress is saved for you and follows you to every device where you sign in.',
      accountH: 'Your account', accountLead: 'Your name, your email address and how you sign in.',
      completeLead: 'One more step: add your surname to finish setting up your account.',
      google: 'Continue with Google', or: 'or',
      firstName: 'Name', lastName: 'Surname', email: 'Email', password: 'Password', passwordConfirm: 'Confirm password',
      pwHint: 'At least 12 characters. A few unrelated words make a strong password that is easy to remember.',
      showPw: 'Show password', showPws: 'Show passwords',
      loginBtn: 'Sign in', registerBtn: 'Create account', saveBtn: 'Save', signOutBtn: 'Sign out', busy: 'One moment…',
      toRegister: 'New here?', toRegisterLink: 'Create an account', toLogin: 'Already have an account?', toLoginLink: 'Sign in',
      back: '‹ Back to the topics', methods: 'How you sign in', methodPw: 'Email and password', methodGoogle: 'Google account',
      saved: 'Saved.', checking: 'Checking your account…',
      accessH: 'Your study access', onlyDemo: 'Topic 1 only', openUntil: 'All topics open until {u}',
      unlockBtn: 'Unlock', extend: 'Extend',
      passNote: 'One payment per category opens all of its topics for {d}. Buying again before it ends extends it by {d}. Prices include VAT. There is no subscription: nothing renews by itself. You pay on Stripe’s secure page.',
      testMode: 'Test mode: no real money is taken. Pay with the test card 4242 4242 4242 4242, any future date and any CVC.',
      wantBuy: 'Unlock the category below to open the rest of its topics.', cancelled: 'Payment cancelled. Nothing was charged.',
      paidChecking: 'Confirming your payment…', paidOk: '{c}: all topics open until {u}. Payment received, thank you!',
      paidPending: '{c}: your payment is being processed. The topics open as soon as it is confirmed, which can take a few days for a bank debit. You can close this page.',
      paidUnknown: '{c}: we couldn’t confirm the payment yet. If you paid, the topics open within a few minutes; reload this page to check.',
      cont: 'Continue studying',
      noServer: 'Accounts need the DGT Study Desk server, and this copy of the site runs without it. Your progress is still saved in this browser, and Export and Import on the main screen move it to another device.',
      e: {
        required: 'Fill in this field.', too_long: 'This is too long.',
        'firstName.invalid': 'Write your name in letters.', 'lastName.invalid': 'Write your surname in letters.',
        'email.invalid': 'Enter an email address like name@example.com.',
        'email.taken': 'There is already an account with this email.',
        'password.too_short': 'Use at least 12 characters.', 'password.too_long': 'Use no more than 128 characters.',
        'password.common': 'This password is too common or too easy to guess. Choose another one.',
        'password.personal': 'Don’t use your name or your email address in the password.',
        'passwordConfirm.mismatch': 'The passwords don’t match.',
        invalid_credentials: 'The email or the password is not right. If you signed up with Google, use Continue with Google.',
        rate_limited: 'Too many attempts. Try again in {m} min.',
        network: 'Can’t reach the server. Check your connection and try again.',
        server: 'Something went wrong on our side. Please try again.',
        signed_out: 'You have been signed out. Sign in again to continue.',
        google_cancelled: 'Signing in with Google was cancelled.',
        google_failed: 'Signing in with Google didn’t work. Try again, or use your email and password.',
        google_unverified: 'The email address of that Google account is not verified, so it can’t be used to sign in.',
        google_off: 'Signing in with Google is not set up on this server yet.',
        checkout_failed: 'The payment page could not be opened. Please try again in a moment.',
        payments_off: 'Payments are not available on this server.'
      }
    },
    es: {
      eyebrow: 'Cuenta de DGT Study Desk',
      loginH: 'Iniciar sesión', loginLead: 'Inicia sesión para guardar tu progreso en tu cuenta y seguir donde lo dejaste, en cualquier dispositivo.',
      registerH: 'Crea tu cuenta', registerLead: 'Con una cuenta, tu progreso queda guardado y te acompaña en todos los dispositivos en los que inicies sesión.',
      accountH: 'Tu cuenta', accountLead: 'Tu nombre, tu correo electrónico y cómo inicias sesión.',
      completeLead: 'Un último paso: añade tus apellidos para terminar de configurar tu cuenta.',
      google: 'Continuar con Google', or: 'o',
      firstName: 'Nombre', lastName: 'Apellidos', email: 'Correo electrónico', password: 'Contraseña', passwordConfirm: 'Repite la contraseña',
      pwHint: 'Al menos 12 caracteres. Unas cuantas palabras sin relación entre sí forman una contraseña segura y fácil de recordar.',
      showPw: 'Mostrar contraseña', showPws: 'Mostrar contraseñas',
      loginBtn: 'Iniciar sesión', registerBtn: 'Crear cuenta', saveBtn: 'Guardar', signOutBtn: 'Cerrar sesión', busy: 'Un momento…',
      toRegister: '¿Aún no tienes cuenta?', toRegisterLink: 'Crea una', toLogin: '¿Ya tienes cuenta?', toLoginLink: 'Inicia sesión',
      back: '‹ Volver a los temas', methods: 'Cómo inicias sesión', methodPw: 'Correo y contraseña', methodGoogle: 'Cuenta de Google',
      saved: 'Guardado.', checking: 'Comprobando tu cuenta…',
      accessH: 'Tu acceso a los temas', onlyDemo: 'Solo el tema 1', openUntil: 'Todos los temas abiertos hasta el {u}',
      unlockBtn: 'Desbloquear', extend: 'Ampliar',
      passNote: 'Un solo pago por permiso abre todos sus temas durante {d}. Si vuelves a comprar antes de que termine, se amplía {d} más. Los precios incluyen el IVA. No hay suscripción: nada se renueva solo. El pago se hace en la página segura de Stripe.',
      testMode: 'Modo de prueba: no se cobra dinero real. Paga con la tarjeta de prueba 4242 4242 4242 4242, cualquier fecha futura y cualquier CVC.',
      wantBuy: 'Desbloquea el permiso aquí abajo para abrir el resto de sus temas.', cancelled: 'Pago cancelado. No se ha cobrado nada.',
      paidChecking: 'Confirmando tu pago…', paidOk: '{c}: todos los temas abiertos hasta el {u}. Pago recibido, ¡gracias!',
      paidPending: '{c}: tu pago se está procesando. Los temas se abrirán en cuanto se confirme, lo que puede tardar unos días con un adeudo bancario. Puedes cerrar esta página.',
      paidUnknown: '{c}: aún no hemos podido confirmar el pago. Si has pagado, los temas se abrirán en unos minutos; recarga esta página para comprobarlo.',
      cont: 'Seguir estudiando',
      noServer: 'Las cuentas necesitan el servidor de DGT Study Desk, y esta copia del sitio funciona sin él. Tu progreso se sigue guardando en este navegador, y Exportar e Importar, en la pantalla principal, lo llevan a otro dispositivo.',
      e: {
        required: 'Rellena este campo.', too_long: 'Es demasiado largo.',
        'firstName.invalid': 'Escribe tu nombre con letras.', 'lastName.invalid': 'Escribe tus apellidos con letras.',
        'email.invalid': 'Escribe un correo como nombre@ejemplo.com.',
        'email.taken': 'Ya hay una cuenta con este correo.',
        'password.too_short': 'Usa al menos 12 caracteres.', 'password.too_long': 'Usa 128 caracteres como máximo.',
        'password.common': 'Esta contraseña es demasiado común o fácil de adivinar. Elige otra.',
        'password.personal': 'No uses tu nombre ni tu correo en la contraseña.',
        'passwordConfirm.mismatch': 'Las contraseñas no coinciden.',
        invalid_credentials: 'El correo o la contraseña no son correctos. Si te registraste con Google, usa «Continuar con Google».',
        rate_limited: 'Demasiados intentos. Vuelve a intentarlo dentro de {m} min.',
        network: 'No se puede conectar con el servidor. Comprueba tu conexión y vuelve a intentarlo.',
        server: 'Algo ha fallado por nuestra parte. Vuelve a intentarlo.',
        signed_out: 'Se ha cerrado tu sesión. Vuelve a iniciarla para continuar.',
        google_cancelled: 'Se ha cancelado el inicio de sesión con Google.',
        google_failed: 'No se ha podido iniciar sesión con Google. Vuelve a intentarlo o usa tu correo y tu contraseña.',
        google_unverified: 'El correo de esa cuenta de Google no está verificado, así que no sirve para iniciar sesión.',
        google_off: 'El inicio de sesión con Google aún no está configurado en este servidor.',
        checkout_failed: 'No se ha podido abrir la página de pago. Vuelve a intentarlo dentro de un momento.',
        payments_off: 'Los pagos no están disponibles en este servidor.'
      }
    },
    uk: {
      eyebrow: 'Обліковий запис DGT Study Desk',
      loginH: 'Вхід', loginLead: 'Увійдіть, щоб прогрес зберігався у вашому обліковому записі й ви могли продовжити з того самого місця на будь-якому пристрої.',
      registerH: 'Створіть обліковий запис', registerLead: 'З обліковим записом ваш прогрес зберігається автоматично й доступний на кожному пристрої, де ви ввійдете.',
      accountH: 'Ваш обліковий запис', accountLead: 'Ваше ім’я, адреса електронної пошти та спосіб входу.',
      completeLead: 'Залишився один крок: додайте прізвище, щоб завершити налаштування облікового запису.',
      google: 'Продовжити з Google', or: 'або',
      firstName: 'Ім’я', lastName: 'Прізвище', email: 'Електронна пошта', password: 'Пароль', passwordConfirm: 'Повторіть пароль',
      pwHint: 'Щонайменше 12 символів. Кілька не пов’язаних між собою слів — надійний пароль, який легко запам’ятати.',
      showPw: 'Показати пароль', showPws: 'Показати паролі',
      loginBtn: 'Увійти', registerBtn: 'Створити обліковий запис', saveBtn: 'Зберегти', signOutBtn: 'Вийти', busy: 'Зачекайте…',
      toRegister: 'Ще не маєте облікового запису?', toRegisterLink: 'Створіть його', toLogin: 'Уже маєте обліковий запис?', toLoginLink: 'Увійдіть',
      back: '‹ Назад до тем', methods: 'Як ви входите', methodPw: 'Електронна пошта й пароль', methodGoogle: 'Обліковий запис Google',
      saved: 'Збережено.', checking: 'Перевіряємо ваш обліковий запис…',
      accessH: 'Ваш доступ до тем', onlyDemo: 'Лише тема 1', openUntil: 'Усі теми відкрито до {u}',
      unlockBtn: 'Розблокувати', extend: 'Продовжити',
      passNote: 'Один платіж за категорію відкриває всі її теми на {d}. Якщо купити ще раз до завершення, доступ продовжиться ще на {d}. Ціни включають ПДВ. Підписки немає: нічого не поновлюється автоматично. Оплата відбувається на захищеній сторінці Stripe.',
      testMode: 'Тестовий режим: справжні гроші не списуються. Оплачуйте тестовою карткою 4242 4242 4242 4242, будь-якою майбутньою датою та будь-яким кодом безпеки.',
      wantBuy: 'Розблокуйте категорію нижче, щоб відкрити решту її тем.', cancelled: 'Оплату скасовано. Кошти не списано.',
      paidChecking: 'Підтверджуємо оплату…', paidOk: '{c}: усі теми відкрито до {u}. Оплату отримано, дякуємо!',
      paidPending: '{c}: оплата обробляється. Теми відкриються, щойно її буде підтверджено; для банківського списання це може тривати кілька днів. Цю сторінку можна закрити.',
      paidUnknown: '{c}: оплату ще не вдалося підтвердити. Якщо ви заплатили, теми відкриються за кілька хвилин; оновіть сторінку, щоб перевірити.',
      cont: 'Продовжити навчання',
      noServer: 'Для облікових записів потрібен сервер DGT Study Desk, а ця копія сайту працює без нього. Ваш прогрес і далі зберігається в цьому браузері, а експорт та імпорт на головному екрані переносять його на інший пристрій.',
      e: {
        required: 'Заповніть це поле.', too_long: 'Забагато символів.',
        'firstName.invalid': 'Напишіть ім’я літерами.', 'lastName.invalid': 'Напишіть прізвище літерами.',
        'email.invalid': 'Введіть адресу на зразок name@example.com.',
        'email.taken': 'Обліковий запис із цією адресою вже існує.',
        'password.too_short': 'Використайте щонайменше 12 символів.', 'password.too_long': 'Використайте не більше ніж 128 символів.',
        'password.common': 'Цей пароль надто поширений або його легко вгадати. Оберіть інший.',
        'password.personal': 'Не використовуйте в паролі своє ім’я чи адресу електронної пошти.',
        'passwordConfirm.mismatch': 'Паролі не збігаються.',
        invalid_credentials: 'Неправильна адреса або пароль. Якщо ви зареєструвалися через Google, натисніть «Продовжити з Google».',
        rate_limited: 'Забагато спроб. Спробуйте ще раз за {m} хв.',
        network: 'Не вдається з’єднатися із сервером. Перевірте з’єднання та спробуйте ще раз.',
        server: 'Сталася помилка на нашому боці. Спробуйте ще раз.',
        signed_out: 'Ви вийшли з облікового запису. Увійдіть знову, щоб продовжити.',
        google_cancelled: 'Вхід через Google скасовано.',
        google_failed: 'Не вдалося увійти через Google. Спробуйте ще раз або скористайтеся електронною поштою та паролем.',
        google_unverified: 'Адресу електронної пошти цього облікового запису Google не підтверджено, тому ним не можна скористатися для входу.',
        google_off: 'Вхід через Google на цьому сервері ще не налаштовано.',
        checkout_failed: 'Не вдалося відкрити сторінку оплати. Спробуйте ще раз за хвилину.',
        payments_off: 'Оплата на цьому сервері недоступна.'
      }
    }
  };

  // Google's "G", as its sign-in button guidelines ask for.
  var G_LOGO = '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false">' +
    '<path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/>' +
    '<path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/>' +
    '<path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/>' +
    '<path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>';

  // ------------------------------------------------------------------ where we are, where we go next
  var ROOT = DGT.root() || '../';
  var HOME = new URL(ROOT, location.href).pathname;
  var params = new URLSearchParams(location.search);
  // Only a path on this site, so a crafted link can't send someone elsewhere after signing in.
  function safeReturn(r) {
    return typeof r === 'string' && r.length <= 512 && r.charAt(0) === '/' && r.charAt(1) !== '/' && r.charAt(1) !== '\\' &&
      r.indexOf('/api/') !== 0 ? r : HOME;
  }
  var RET = safeReturn(params.get('return'));
  var COMPLETE = params.has('complete');
  var BUY = params.get('buy');                    // a category to unlock: a locked topic sent the reader here
  var SESSION = params.get('session_id');         // back from Stripe Checkout
  var CANCELLED = params.has('cancelled');        // back from Stripe Checkout without paying
  function page(name, ret) { return ROOT + name + (ret ? '?return=' + encodeURIComponent(ret) : ''); }

  // ------------------------------------------------------------------ state
  var vals = {};        // what has been typed, kept across redraws (switching language redraws the form)
  var fields = {};      // field → error code
  var banner = null;    // {k, p, ok}: a message above the form
  var busy = false, showPw = false, ready = false;
  var buying = null;    // the category whose Checkout is being opened
  var accessMsg = null; // {k, p, kind: 'ok'|'no'|'note', err, cont}: a message in the access section
  if (params.get('error')) {
    banner = { k: params.get('error'), ok: false };
    params.delete('error');
    try { history.replaceState(null, '', location.pathname + (params.toString() ? '?' + params : '') + location.hash); } catch (e) { /* fine */ }
  }

  // ------------------------------------------------------------------ helpers
  function lang() { return DGT.lang(); }
  function t(k) { return TXT[lang()][k] || TXT.en[k] || k; }
  function msg(k, p) {
    var s = TXT[lang()].e[k] || TXT.en.e[k] || TXT[lang()].e.server;
    return s.replace(/\{(\w)\}/g, function (_, x) { return p && p[x] !== undefined ? p[x] : ''; });
  }
  function fmt(k, p) { return t(k).replace(/\{(\w)\}/g, function (_, x) { return p && p[x] !== undefined ? p[x] : ''; }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function L(o) { return o ? (o[lang()] || o.en || '') : ''; }
  function day(ms) { return new Date(ms).toLocaleDateString(DGT.locale(), { day: 'numeric', month: 'long', year: 'numeric' }); }
  // The licence categories, from js/catalog.js, that have a price on this server.
  function paidCats() {
    var b = DGT.account().billing, all = (window.DGT_CATALOG || { categories: [] }).categories;
    return b ? all.filter(function (c) { return b.categories[c.id]; }) : [];
  }
  function catName(id) {
    var all = (window.DGT_CATALOG || { categories: [] }).categories;
    for (var i = 0; i < all.length; i++) if (all[i].id === id) return L(all[i].name);
    return String(id || '').toUpperCase();
  }
  function chars(s) { return Array.from(s).length; }

  // ------------------------------------------------------------------ the same rules as the server
  function checkName(v) {
    v = (v || '').trim();
    return !v ? 'required' : chars(v) > NAME_MAX ? 'too_long' : /\p{L}/u.test(v) ? null : 'invalid';
  }
  function checkEmail(v) {
    v = (v || '').trim();
    return !v ? 'required' : /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(v) ? null : 'invalid';
  }
  function checkPassword(v) {
    if (!v) return 'required';
    var n = chars(v.normalize('NFKC'));
    return n < PW_MIN ? 'too_short' : n > PW_MAX ? 'too_long' : null;
  }

  // ------------------------------------------------------------------ drawing
  function band(h1, lead) {
    return '<div class="band"><div class="eyebrow">' + esc(t('eyebrow')) + '</div><h1 tabindex="-1">' + esc(h1) + '</h1>' +
      (lead ? '<p>' + esc(lead) + '</p>' : '') + '</div>';
  }
  function fieldMsg(name, code) {
    var key = name + '.' + code, s = esc(TXT[lang()].e[key] || TXT.en.e[key] ? msg(key) : msg(code));
    if (key === 'email.taken') s += ' <a href="' + esc(page('login.html', RET)) + '">' + esc(t('toLoginLink')) + '</a>';
    return s;
  }
  // One labelled input with its hint and its error, tied together for screen readers.
  function field(name, type, auto, o) {
    o = o || {};
    var id = 'f-' + name, err = fields[name], by = [];
    if (o.hint) by.push(id + '-hint');
    if (err) by.push(id + '-msg');
    var pw = type === 'password';
    return '<div class="field"><label for="' + id + '">' + esc(t(name)) + '</label>' +
      '<input id="' + id + '" name="' + name + '" type="' + (pw && showPw ? 'text' : type) + '" autocomplete="' + auto + '"' +
      (type === 'email' ? ' inputmode="email" autocapitalize="off" spellcheck="false"' : '') +
      (pw ? ' data-pw autocapitalize="off" spellcheck="false"' : '') +
      (o.readonly ? ' readonly' : ' required') + (err ? ' aria-invalid="true"' : '') +
      (by.length ? ' aria-describedby="' + by.join(' ') + '"' : '') + '>' +
      (o.hint ? '<p class="fhint" id="' + id + '-hint">' + esc(o.hint) + '</p>' : '') +
      '<p class="fmsg" id="' + id + '-msg">' + (err ? fieldMsg(name, err) : '') + '</p></div>';
  }
  function showBox(k) {
    return '<label class="check"><input type="checkbox" id="f-show"' + (showPw ? ' checked' : '') + '> ' + esc(t(k)) + '</label>';
  }
  function submitBtn(k) {
    return '<button type="submit" class="btn primary wide"' + (busy ? ' disabled aria-busy="true"' : '') + '>' + esc(busy ? t('busy') : t(k)) + '</button>';
  }
  function bannerHtml() {
    if (!banner) return '';
    return '<p class="xmsg' + (banner.ok ? '' : ' no') + '" role="' + (banner.ok ? 'status' : 'alert') + '" tabindex="-1">' +
      esc(banner.ok ? t(banner.k) : msg(banner.k, banner.p)) + '</p>';
  }
  function googleBtn() {
    if (!DGT.account().google) return '';
    return '<a class="gbtn" href="' + esc(ROOT + 'api/auth/google/start?return=' + encodeURIComponent(RET)) + '">' + G_LOGO +
      '<span>' + esc(t('google')) + '</span></a><div class="or" aria-hidden="true">' + esc(t('or')) + '</div>';
  }

  function viewLogin() {
    return band(t('loginH'), t('loginLead')) + bannerHtml() + '<div class="card">' + googleBtn() +
      '<form data-form="login" novalidate>' +
      field('email', 'email', 'username') + field('password', 'password', 'current-password') + showBox('showPw') + submitBtn('loginBtn') +
      '</form></div><p class="switch">' + esc(t('toRegister')) + ' <a href="' + esc(page('register.html', RET)) + '">' + esc(t('toRegisterLink')) + '</a></p>';
  }
  function viewRegister() {
    return band(t('registerH'), t('registerLead')) + bannerHtml() + '<div class="card">' + googleBtn() +
      '<form data-form="register" novalidate>' +
      '<div class="row2">' + field('firstName', 'text', 'given-name') + field('lastName', 'text', 'family-name') + '</div>' +
      field('email', 'email', 'username') +
      field('password', 'password', 'new-password', { hint: t('pwHint') }) + field('passwordConfirm', 'password', 'new-password') +
      showBox('showPws') + submitBtn('registerBtn') +
      '</form></div><p class="switch">' + esc(t('toLogin')) + ' <a href="' + esc(page('login.html', RET)) + '">' + esc(t('toLoginLink')) + '</a></p>';
  }
  function viewAccount() {
    var u = DGT.account().user;
    var methods = [];
    if (u.hasPassword) methods.push(t('methodPw'));
    if (u.providers.indexOf('google') >= 0) methods.push(t('methodGoogle'));
    return band(t('accountH'), COMPLETE || u.needsProfile ? t('completeLead') : t('accountLead')) + bannerHtml() + '<div class="card">' +
      '<form data-form="account" novalidate>' +
      '<div class="row2">' + field('firstName', 'text', 'given-name') + field('lastName', 'text', 'family-name') + '</div>' +
      field('email', 'email', 'username', { readonly: true }) +
      '<div class="sub">' + esc(t('methods')) + '</div><ul class="methods">' +
      methods.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' +
      submitBtn('saveBtn') + '</form></div>' + viewAccess() +
      '<div class="actions"><button type="button" class="btn" data-signout>' + esc(t('signOutBtn')) + '</button></div>';
  }
  // The paid categories: until when each is open, and a button to buy (or extend) it on Stripe Checkout.
  function viewAccess() {
    var b = DGT.account().billing, cats = paidCats();
    if (!cats.length) return '';
    var h = '<section class="card access" id="access"><div class="sub">' + esc(t('accessH')) + '</div>' + accessMsgHtml() + '<ul class="access-list">';
    cats.forEach(function (c) {
      var x = b.categories[c.id], open = x.until > Date.now();
      var label = buying === c.id ? t('busy') : t(open ? 'extend' : 'unlockBtn') + (x.price ? ' · ' + DGT.money(x.price) : '');
      h += '<li class="access-item' + (BUY === c.id && !open ? ' want' : '') + '"><span class="cat-tag">' + esc(c.tag) + '</span>' +
        '<span class="access-b"><span class="access-t">' + esc(L(c.name)) + '</span>' +
        '<span class="access-s' + (open ? ' open' : '') + '">' + esc(open ? fmt('openUntil', { u: day(x.until) }) : t('onlyDemo')) + '</span></span>' +
        '<button type="button" class="btn' + (open ? '' : ' primary') + '" data-buy="' + esc(c.id) + '"' +
        (buying ? ' disabled' + (buying === c.id ? ' aria-busy="true"' : '') : '') + '>' + esc(label) + '</button></li>';
    });
    h += '</ul><p class="fhint">' + esc(fmt('passNote', { d: DGT.period(b.accessDays) })) + '</p>';
    if (b.test) h += '<p class="fhint">' + esc(t('testMode')) + '</p>';
    return h + '</section>';
  }
  function accessMsgHtml() {
    var m = accessMsg;
    if (!m) return '';
    var cls = m.kind === 'ok' ? 'xmsg' : m.kind === 'no' ? 'xmsg no' : 'note';
    return '<p class="' + cls + '" id="access-msg" role="' + (m.kind === 'no' ? 'alert' : 'status') + '" tabindex="-1">' +
      esc(m.err ? msg(m.k, m.p) : fmt(m.k, m.p)) + (m.cont ? ' <a href="' + esc(RET) + '">' + esc(t('cont')) + '</a>' : '') + '</p>';
  }
  function focusAccess() {
    var el = document.getElementById('access-msg') || document.getElementById('access');
    if (el) { el.scrollIntoView({ block: 'center' }); if (el.id === 'access-msg') el.focus({ preventScroll: true }); }
  }
  function viewNoServer() {
    return band(t(VIEW + 'H')) + '<div class="card"><p>' + esc(t('noServer')) + '</p></div>';
  }

  function render() {
    var el = document.getElementById('auth'); if (!el) return;
    var focused = document.activeElement && el.contains(document.activeElement) ? document.activeElement.id : null;
    var a = DGT.account(), body;
    if (!ready) body = band(t(VIEW + 'H')) + '<p class="note">' + esc(t('checking')) + '</p>';
    else if (!a.server) body = viewNoServer();
    else if (VIEW === 'login') body = viewLogin();
    else if (VIEW === 'register') body = viewRegister();
    else body = viewAccount();
    el.innerHTML = '<a class="back-link" href="' + esc(RET) + '">' + esc(t('back')) + '</a>' + body;
    // What was typed goes back as a property, never as an attribute, so passwords are not in the page's HTML.
    el.querySelectorAll('input[name]').forEach(function (i) { if (vals[i.name] !== undefined) i.value = vals[i.name]; });
    if (focused) { var f = document.getElementById(focused); if (f) f.focus(); }
    document.title = t(VIEW + 'H') + ' · DGT Study Desk';
  }
  function focusProblem() {
    var el = document.querySelector('#auth [aria-invalid="true"]') || document.querySelector('#auth .xmsg[role="alert"]');
    if (el) el.focus();
  }

  // ------------------------------------------------------------------ sending
  function submit(kind) {
    if (busy) return;
    var f = {}, body, e;
    if (kind === 'login') {
      if (!(vals.email || '').trim()) f.email = 'required';
      if (!vals.password) f.password = 'required';
      body = { email: vals.email, password: vals.password };
    } else {
      ['firstName', 'lastName'].forEach(function (k) { var x = checkName(vals[k]); if (x) f[k] = x; });
      body = { firstName: vals.firstName, lastName: vals.lastName };
      if (kind === 'register') {
        if ((e = checkEmail(vals.email))) f.email = e;
        if ((e = checkPassword(vals.password))) f.password = e;
        if (!vals.passwordConfirm) f.passwordConfirm = 'required';
        else if (vals.passwordConfirm.normalize('NFKC') !== (vals.password || '').normalize('NFKC')) f.passwordConfirm = 'mismatch';
        body.email = vals.email; body.password = vals.password; body.passwordConfirm = vals.passwordConfirm;
      }
    }
    fields = f; banner = null;
    if (Object.keys(f).length) { render(); return focusProblem(); }

    busy = true; render();
    var req = kind === 'account' ? DGT.call('PATCH', 'account', body) : DGT.call('POST', 'auth/' + kind, body);
    req.then(function (r) {
      busy = false;
      if (r.ok) return done(kind, r.data.user);
      if (r.data.fields) fields = r.data.fields;
      else if (r.status === 429) banner = { k: 'rate_limited', p: { m: Math.max(1, Math.ceil(r.retryAfter / 60)) }, ok: false };
      else banner = { k: r.json && TXT.en.e[r.data.error] ? r.data.error : 'server', ok: false };
      if (kind === 'login' && r.status === 401) vals.password = '';
      if (kind === 'account' && r.status === 401) return location.replace(page('login.html', location.pathname + location.search));
      render(); focusProblem();
    }, function () {
      busy = false; banner = { k: 'network', ok: false }; render(); focusProblem();
    });
  }
  function done(kind, user) {
    if (kind === 'account') {
      if (COMPLETE) return DGT.refreshAccount().then(function () { location.replace(RET); });
      banner = { k: 'saved', ok: true };
      vals.firstName = user.firstName; vals.lastName = user.lastName;
      render();
      DGT.refreshAccount();   // so the header shows the new name
      return;
    }
    DGT.authChanged();        // other open tabs pick up the new session
    location.replace(user && user.needsProfile ? ROOT + 'account.html?complete=1&return=' + encodeURIComponent(RET) : RET);
  }

  // ------------------------------------------------------------------ paying
  // Opens Stripe Checkout for a category. The page stays busy while the browser leaves for Stripe.
  function buy(cat) {
    if (buying) return;
    buying = cat; accessMsg = null; render();
    DGT.call('POST', 'billing/checkout', { category: cat, return: RET, lang: lang() }).then(function (r) {
      if (r.ok && /^https:\/\//.test(r.data.url || '')) return location.assign(r.data.url);
      buying = null;
      if (r.status === 401) return location.replace(page('login.html', location.pathname + location.search));
      accessMsg = r.status === 429 ? { k: 'rate_limited', p: { m: Math.max(1, Math.ceil(r.retryAfter / 60)) }, kind: 'no', err: true }
        : { k: r.json && TXT.en.e[r.data.error] ? r.data.error : 'server', kind: 'no', err: true };
      render(); focusAccess();
    }, function () {
      buying = null; accessMsg = { k: 'network', kind: 'no', err: true }; render(); focusAccess();
    });
  }
  // Back from Checkout with a session id: the server checks it with Stripe and opens the category if it is
  // paid. The webhook does the same on its own, so this only makes it immediate.
  function confirmPayment() {
    var cat = params.get('paid');
    accessMsg = { k: 'paidChecking', p: { c: catName(cat) }, kind: 'note' };
    render(); focusAccess();
    // The session id has done its job: keep it out of the address bar, bookmarks and history.
    params.delete('session_id'); params.delete('paid');
    try { history.replaceState(null, '', location.pathname + (params.toString() ? '?' + params : '') + location.hash); } catch (e) { /* fine */ }
    DGT.call('POST', 'billing/confirm', { sessionId: SESSION }).then(function (r) {
      var c = catName(r.ok && r.data.category ? r.data.category : cat);
      if (r.ok && r.data.until) accessMsg = { k: 'paidOk', p: { c: c, u: day(r.data.until) }, kind: 'ok', cont: true };
      else if (r.ok && r.data.pending) accessMsg = { k: 'paidPending', p: { c: c }, kind: 'note' };
      else accessMsg = { k: 'paidUnknown', p: { c: c }, kind: 'no' };
      return DGT.refreshAccount();
    }, function () {
      accessMsg = { k: 'paidUnknown', p: { c: catName(cat) }, kind: 'no' };
    }).then(function () { render(); focusAccess(); });
  }

  // ------------------------------------------------------------------ events
  document.addEventListener('input', function (ev) {
    var i = ev.target; if (!i.name || !i.closest('#auth')) return;
    vals[i.name] = i.value;
    if (fields[i.name]) {
      delete fields[i.name];
      i.removeAttribute('aria-invalid');
      var m = document.getElementById(i.id + '-msg'); if (m) m.textContent = '';
    }
  });
  document.addEventListener('change', function (ev) {
    if (ev.target.id !== 'f-show') return;
    showPw = ev.target.checked;
    document.querySelectorAll('#auth input[data-pw]').forEach(function (i) { i.type = showPw ? 'text' : 'password'; });
  });
  document.addEventListener('submit', function (ev) {
    var f = ev.target.closest('form[data-form]'); if (!f) return;
    ev.preventDefault();
    submit(f.getAttribute('data-form'));
  });
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-buy]');
    if (b) buy(b.getAttribute('data-buy'));
    else if (ev.target.closest('[data-signout]')) DGT.signOut();
  });
  // Coming back from Stripe with the browser's Back button may show this page as it was left: busy.
  window.addEventListener('pageshow', function (ev) {
    if (ev.persisted && buying) { buying = null; render(); }
  });
  DGT.on(function (ev) {
    if (ev.type === 'prefs') render();
    else if (ev.type === 'account' && ready) {
      var a = DGT.account();
      if (VIEW === 'account' && a.server && !a.user) return location.replace(HOME);   // signed out here or in another tab
      if (VIEW !== 'account' && a.user) return location.replace(RET);                 // signed in in another tab
      render();
    }
  });

  // ------------------------------------------------------------------ boot
  render();
  DGT.start([]).then(function () {
    ready = true;
    var a = DGT.account();
    if (a.server && a.user && VIEW !== 'account') return location.replace(RET);
    if (a.server && !a.user && VIEW === 'account') return location.replace(page('login.html', location.pathname + location.search));
    if (a.user) { vals.firstName = a.user.firstName; vals.lastName = a.user.lastName; vals.email = a.user.email; }
    if (VIEW === 'account' && a.billing) {
      if (SESSION && /^cs_(test|live)_\w+$/.test(SESSION)) return confirmPayment();
      if (CANCELLED) accessMsg = { k: 'cancelled', kind: 'note' };
      else if (BUY && a.billing.categories[BUY]) accessMsg = { k: 'wantBuy', kind: 'note' };
    }
    render();
    if (banner) focusProblem();   // e.g. coming back from a Google sign-in that failed
    else if (accessMsg) focusAccess();
  });
})();
