/* Prepare building information for the engineer; this does not submit a lead. */
(function () {
  const box = document.getElementById('raschet');
  if (!box) return;
  const steps = Array.from(box.querySelectorAll('.qstep'));
  const dots = Array.from(box.querySelectorAll('.qprog i'));
  const area = document.getElementById('area');
  const height = document.getElementById('building-height');
  const summary = document.getElementById('request-summary');
  const status = document.getElementById('copy-status');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function validBuilding() {
    const a = Number(area.value), h = Number(height.value);
    const areaOK = area.value.trim() !== '' && Number.isFinite(a) && a >= 400;
    const heightOK = height.value.trim() !== '' && Number.isFinite(h) && h >= 1;
    area.setAttribute('aria-invalid', String(!areaOK));
    height.setAttribute('aria-invalid', String(!heightOK));
    document.getElementById('err2').classList.toggle('on', !areaOK || !heightOK);
    if (!areaOK || !heightOK) (areaOK ? height : area).focus();
    return areaOK && heightOK;
  }
  function choice(field) {
    return box.querySelector('[data-field="' + field + '"] [aria-pressed="true"]').textContent.trim();
  }
  function prepareSummary() {
    const location = document.getElementById('location').value.trim();
    const notes = document.getElementById('building-notes').value.trim();
    summary.value = [
      'Расчёт отопления АРПЕЛ',
      'Объект: ' + choice('object'),
      'Общая отапливаемая площадь: ' + Number(area.value).toLocaleString('ru-RU') + ' м²',
      'Высота помещений: ' + Number(height.value).toLocaleString('ru-RU') + ' м',
      'Регион: ' + choice('region'),
      ...(location ? ['Населённый пункт: ' + location] : []),
      'Срок: ' + choice('term'),
      ...(notes ? ['Здание и режим работы: ' + notes] : []),
      'Нужен инженерный расчёт теплопотерь, модели и стоимости.'
    ].join('\n');
    status.textContent = '';
  }
  function show(n) {
    const target = steps.find(step => Number(step.dataset.step) === n);
    if (!target) return;
    steps.forEach(step => { const active = step === target; step.classList.toggle('on', active); step.hidden = !active; });
    dots.forEach((dot, index) => dot.classList.toggle('on', index < Math.min(n, 4)));
    const top = box.getBoundingClientRect().top + window.pageYOffset - 24;
    if (window.pageYOffset > top) window.scrollTo({top, behavior: reduced.matches ? 'auto' : 'smooth'});
    target.querySelector('.qq').focus({preventScroll: true});
  }
  box.querySelectorAll('.chips').forEach(group => {
    group.querySelectorAll('.chip').forEach(button => {
      button.addEventListener('click', () => {
        group.querySelectorAll('.chip').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      });
    });
  });
  box.querySelectorAll('[data-go]').forEach(button => {
    button.addEventListener('click', () => {
      const to = Number(button.dataset.go);
      if (to === 3 && !validBuilding()) return;
      if (to === 5) { if (!validBuilding()) { show(2); return; } prepareSummary(); }
      show(to);
    });
  });
  document.getElementById('copy-request').addEventListener('click', async () => {
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(summary.value);
      status.textContent = 'Параметры скопированы. Их можно вставить в сообщение инженеру.';
    } catch (_) {
      summary.focus(); summary.select();
      status.textContent = 'Текст выделен. Скопируйте его через меню вашего устройства.';
    }
  });
})();
