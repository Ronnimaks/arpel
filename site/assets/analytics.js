/* АРПЕЛ — Яндекс Метрика и плашка про cookie. Подключена на всех страницах, включая /rent/.
   Пока номер счётчика пустой, файл ничего не делает. Номер выдаёт Метрика при создании счётчика.
   Цели: lead — заявка отправлена (вызывается из site.js и rent-lead.js), phone — нажали на телефон. */
(function () {
  var YM_ID = 113481333; // номер счётчика Метрики (аккаунт Максима)

  if (!YM_ID) return;
  window.ARPEL_YM = YM_ID;

  (function (m, e, t, r, i, k, a) {
    m[i] = m[i] || function () { (m[i].a = m[i].a || []).push(arguments); };
    m[i].l = 1 * new Date();
    k = e.createElement(t); a = e.getElementsByTagName(t)[0];
    k.async = 1; k.src = r; a.parentNode.insertBefore(k, a);
  })(window, document, 'script', 'https://mc.yandex.ru/metrika/tag.js?id=' + YM_ID, 'ym');
  window.ym(YM_ID, 'init', { ssr: true, webvisor: true, clickmap: true, referrer: document.referrer, url: location.href, accurateTrackBounce: true, trackLinks: true });

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a) window.ym(YM_ID, 'reachGoal', 'phone');
  });

  // плашка про cookie: один раз, пока человек не нажмёт «Понятно»
  var KEY = 'arpel-cookie-ok';
  try { if (localStorage.getItem(KEY)) return; } catch (e) {}
  var root = location.pathname.indexOf('/rent/') === 0 ? '../' : '/';
  var bar = document.createElement('div');
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', 'Уведомление о cookie');
  bar.style.cssText = 'position:fixed;left:12px;right:12px;bottom:12px;z-index:60;max-width:560px;margin:0 auto;' +
    'display:flex;gap:14px;align-items:center;padding:14px 16px;background:#1D2228;border:1px solid #282F35;' +
    'border-radius:6px;color:#E9EDF0;font:400 13px/1.45 Onest,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.4)';
  bar.innerHTML = '<span style="flex:1">Сайт использует cookie и Яндекс Метрику, чтобы становиться удобнее. ' +
    'Подробнее - в <a href="' + root + 'privacy/" style="color:#FFA640">политике конфиденциальности</a>.</span>' +
    '<button type="button" style="flex:none;padding:10px 16px;border:0;border-radius:4px;background:#FF8A00;' +
    'color:#101315;font:600 13px Onest,system-ui,sans-serif;cursor:pointer">Понятно</button>';
  bar.querySelector('button').addEventListener('click', function () {
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    bar.remove();
  });
  document.body.appendChild(bar);
})();
