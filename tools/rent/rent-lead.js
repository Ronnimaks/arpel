/* АРПЕЛ — отправка заявки из расчёта на странице аренды (/rent/).
   Подключается при сборке tools/build_deploy.py; исходник аренды в ../АРПЕЛ не меняется.
   Заявка уходит в /api/lead.php вместе с параметрами здания из квиза. */
(function () {
  var send = document.getElementById('rl-send');
  if (!send) return;
  var store = {
    get: function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  };
  // источник визита, если человек пришёл сразу на аренду
  var params = new URLSearchParams(location.search), utm = {};
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function (k) {
    if (params.get(k)) utm[k] = params.get(k);
  });
  if (Object.keys(utm).length) store.set('arpel-utm', JSON.stringify(utm));
  if (!store.get('arpel-ref')) store.set('arpel-ref', document.referrer || 'прямой заход');
  if (!store.get('arpel-landing')) store.set('arpel-landing', location.pathname);

  var phone = document.getElementById('rl-phone');
  var status = document.getElementById('rl-status');
  phone.addEventListener('input', function () {
    var d = phone.value.replace(/\D/g, '');
    if (d.charAt(0) === '8') d = '7' + d.slice(1);
    if (d && d.charAt(0) !== '7') d = '7' + d;
    d = d.slice(0, 11);
    var out = d ? '+7' : '';
    if (d.length > 1) out += ' ' + d.slice(1, 4);
    if (d.length > 4) out += ' ' + d.slice(4, 7);
    if (d.length > 7) out += '-' + d.slice(7, 9);
    if (d.length > 9) out += '-' + d.slice(9, 11);
    phone.value = out;
  });

  send.addEventListener('click', function () {
    if (phone.value.replace(/\D/g, '').length !== 11) {
      status.textContent = 'Проверьте номер телефона: нужно 10 цифр после +7.';
      phone.focus(); return;
    }
    if (!document.getElementById('rl-consent').checked) {
      status.textContent = 'Отметьте согласие на обработку персональных данных - без него мы не можем принять заявку.';
      return;
    }
    var lead = {
      name: document.getElementById('rl-name').value,
      phone: phone.value,
      interest: 'Аренда котельной',
      details: document.getElementById('request-summary').value,
      page: location.pathname,
      landing: store.get('arpel-landing'),
      referrer: store.get('arpel-ref'),
      utm: JSON.parse(store.get('arpel-utm') || '{}'),
      consent: true,
      website: document.getElementById('rl-website').value
    };
    var label = send.textContent;
    send.disabled = true; send.textContent = 'Отправляем…'; status.textContent = '';
    fetch('/api/lead.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(lead) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || !j.ok) throw j; }); })
      .then(function () {
        status.textContent = 'Спасибо! Параметры у инженера, он перезвонит вам с расчётом.';
        send.textContent = 'Отправлено';
        if (window.ym && window.ARPEL_YM) window.ym(window.ARPEL_YM, 'reachGoal', 'lead');
      })
      .catch(function () {
        status.innerHTML = 'Заявка пока не ушла - позвоните инженеру: <a href="tel:+79295768740">+7 929 576-87-40</a>';
        send.disabled = false; send.textContent = label;
      });
  });
})();
