(() => {
  'use strict';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const scenes = [...document.querySelectorAll('[data-scene]')];
  const state = new Map();
  const saveData = navigator.connection?.saveData;
  document.documentElement.classList.toggle('save-data', Boolean(saveData));
  const warehouseFrame = document.querySelector('[data-scene=warehouse] .scene-frame');
  let warehouseTick = 0;
  function updateWarehouse() {
    warehouseTick = 0;
    if (!warehouseFrame) return;
    const top = warehouseFrame.getBoundingClientRect().top;
    const winH = window.WIN_H || innerHeight;
    const progress = Math.max(0, Math.min(1, (winH * .75 - top) / (winH * .9)));
    // Threefold scroll sensitivity; anchor is the centre of the open gates.
    const scale = reduced.matches || saveData ? 1 : 1 + .035 * 3 * progress;
    warehouseFrame.style.setProperty('--warehouse-scale', scale.toFixed(5));
  }
  function scheduleWarehouse() {
    if (!warehouseTick) warehouseTick = requestAnimationFrame(updateWarehouse);
  }
  addEventListener('scroll', scheduleWarehouse, {passive:true});
  addEventListener('resize', scheduleWarehouse);
  addEventListener('load', scheduleWarehouse);
  scheduleWarehouse();
  document.querySelectorAll('[data-view]').forEach(button => {
    button.addEventListener('click', () => {
      document.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      document.querySelector('#outside-view').hidden = button.dataset.view !== 'outside';
      document.querySelector('#inside-view').hidden = button.dataset.view !== 'inside';
    });
  });

  const mapRegions = document.querySelectorAll('[data-region]');
  function selectRegion(region) {
    mapRegions.forEach(item => {
      item.classList.toggle('is-selected', item === region);
      item.setAttribute('aria-pressed', String(item === region));
    });
    document.getElementById('map-region-title').textContent = region.dataset.name;
    document.getElementById('map-region-copy').textContent = region.classList.contains('core')
      ? 'Основная зона доставки, монтажа и сезонного обслуживания.'
      : 'Возможность доставки и условия обслуживания согласуем индивидуально под ваш объект.';
  }
  mapRegions.forEach(region => {
    region.addEventListener('click', () => selectRegion(region));
    region.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault(); selectRegion(region);
      }
    });
  });
  const manifest = window.ARPEL_MEDIA || {};
  function play(s) {
    if (!s.video || !s.visible || document.hidden || reduced.matches || saveData) return;
    s.video.play().catch(() => { s.scene.classList.remove('has-video'); });
  }
  scenes.forEach(scene => {
    const s = {scene, video:null, visible:false};
    state.set(scene, s);
  });
  const near = new IntersectionObserver(entries => {
    entries.forEach(({target,isIntersecting}) => {
      const s = state.get(target), asset = manifest[target.dataset.scene];
      if (!isIntersecting || s.video || !asset || reduced.matches || saveData) return;
      const v = document.createElement('video');
      v.className = 'scene-video'; v.muted = true; v.loop = true; v.playsInline = true;
      v.setAttribute('aria-hidden','true'); v.preload = 'metadata';
      v.poster = target.querySelector('img').getAttribute('src');
      v.src = typeof asset === 'string' ? asset : (matchMedia('(max-width:760px)').matches ? asset.mobile : asset.desktop || asset.mobile);
      const frame = target.querySelector('.scene-frame,.hero-bg');
      frame.insertBefore(v,frame.firstChild); s.video = v;
      v.addEventListener('playing', () => target.classList.add('has-video'));
      v.addEventListener('error', () => {target.classList.remove('has-video');});
      v.addEventListener('loadeddata', () => play(s));
      play(s);
    });
  }, {rootMargin:'400px 0px'});
  // Observe the visible sticky frame rather than its longer scroll track.
  const visible = new IntersectionObserver(entries => {
    entries.forEach(({target,isIntersecting,intersectionRatio}) => {
      const scene = target.closest('[data-scene]'), s = state.get(scene);
      s.visible = isIntersecting && intersectionRatio > .18;
      scene.classList.toggle('is-visible', s.visible);
      if (s.visible) {
        scene.style.setProperty('--copy-opacity','1');
        scene.style.setProperty('--copy-y','0px');
        play(s);
      } else s.video?.pause();
    });
  },{threshold:[0,.18,.3,.6]});
  scenes.forEach(scene => {
    near.observe(scene);
    visible.observe(scene.querySelector('.scene-frame,.hero-bg'));
  });
  document.addEventListener('visibilitychange',() => {
    document.documentElement.classList.toggle('page-hidden', document.hidden);
    state.forEach(s => document.hidden ? s.video?.pause() : play(s));
  });
  reduced.addEventListener('change',() => {
    scheduleWarehouse();
    state.forEach(s => reduced.matches ? s.video?.pause() : play(s));
  });

  const modelDialog = document.getElementById('model-dialog');
  const modelData = {
    50: {name:'АРПЕЛ‑50К', power:'50 кВт', area:'примерно 400–600 м²', fuel:'Рассчитывается по объекту', image:'assets/arpel-50k-nameplate.jpg'},
    75: {name:'АРПЕЛ‑75К', power:'75 кВт', area:'примерно 600–900 м²', fuel:'Рассчитывается по объекту', image:'assets/arpel-75k-nameplate.jpg'},
    100: {name:'АРПЕЛ‑100К', power:'100 кВт', area:'примерно 900–1 200 м²', fuel:'ориентир — около 3 т/месяц', image:'assets/arpel-100k-nameplate.jpg'},
    125: {name:'АРПЕЛ‑125К', power:'125 кВт', area:'примерно 1 200–1 500 м²', fuel:'Рассчитывается по объекту', image:'assets/arpel-125k-nameplate.jpg'},
    150: {name:'АРПЕЛ‑150К', power:'150 кВт', area:'примерно 1 500–1 800 м²', fuel:'Рассчитывается по объекту', image:'assets/arpel-150k-nameplate.jpg'}
  };
  let modelTrigger = null;
  function closeModelDialog() {
    if (!modelDialog?.open) return;
    modelDialog.close();
    modelTrigger?.focus();
  }
  document.querySelectorAll('[data-model]').forEach(button => {
    button.addEventListener('click', () => {
      const model = modelData[button.dataset.model];
      if (!modelDialog || !model) return;
      modelTrigger = button;
      document.getElementById('model-dialog-title').textContent = model.name;
      document.getElementById('model-dialog-power').textContent = model.power;
      document.getElementById('model-dialog-area').textContent = model.area;
      document.getElementById('model-dialog-fuel').textContent = model.fuel;
      const image = document.getElementById('model-dialog-image');
      image.src = model.image;
      image.alt = `${model.name} — мощность ${model.power}`;
      modelDialog.showModal();
    });
  });
  modelDialog?.querySelector('.model-dialog-close')?.addEventListener('click', closeModelDialog);
  modelDialog?.addEventListener('click', event => {
    if (event.target === modelDialog) closeModelDialog();
  });
  modelDialog?.querySelector('a[href="#raschet"]')?.addEventListener('click', () => modelDialog.close());
})();
