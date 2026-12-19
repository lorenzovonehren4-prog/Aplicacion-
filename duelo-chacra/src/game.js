'use strict';
// Duelo en la Chacra: el juego. Controles (teclado y mouse con bloqueo del puntero), menú, pausa,
// HUD (vida, balas, mira, marcador de impacto, mira telescópica), guardado y bucle principal.

const SAVE_KEY = 'duelo_chacra_v1';
const G = {
  state: 'menu', time: 0, shake: 0, swayX: 0, swayY: 0, keys: {}, mouse: { l: false, r: false }, input: {}, locked: false, noLock: false,
  stats: { targets: 0, shots: 0, hits: 0, deaths: 0, barrels: 0, time: 0 }, save: null, fpsT: 0, fpsN: 0, fps: 60, heartT: 0, birdT: 3, hud: {},
};
const $ = s => document.querySelector(s);

function loadSave() {
  let s = null; try { s = JSON.parse(localStorage.getItem(SAVE_KEY)); } catch (e) { /* guardado dañado */ }
  const auto = /CrOS/.test(navigator.userAgent) || (navigator.hardwareConcurrency || 4) <= 4 ? 'baja' : 'media';
  s = Object.assign({ quality: auto, sens: 1.0, vol: 0.8, sound: true, fps: true, best: 0, totalTargets: 0, plays: 0, diff: 'normal', wins: { facil: 0, normal: 0, dificil: 0 }, losses: 0 }, s || {});
  if (!BOT_DIFF[s.diff]) s.diff = 'normal';
  if (!QUALITY[s.quality]) s.quality = 'media';
  return s;
}
function writeSave() { try { localStorage.setItem(SAVE_KEY, JSON.stringify(G.save)); } catch (e) { /* sin espacio */ } }

/* ---------- arranque ---------- */
function boot() {
  G.save = loadSave();
  SFX.vol = G.save.vol; SFX.on = G.save.sound;
  initWorld($('#c'), G.save.quality);
  initFX();
  initWeapons();
  initItems();
  buildBot();
  spawnPlayer();
  bindInput();
  bindMenu();
  window.addEventListener('resize', resizeWorld);
  $('#loading').hidden = true;
  showMenu('main');
  requestAnimationFrame(frame);
}

/* ---------- controles ---------- */
const KEYMAP = { KeyW: 'f', ArrowUp: 'f', KeyS: 'b', ArrowDown: 'b', KeyA: 'l', ArrowLeft: 'l', KeyD: 'r', ArrowRight: 'r', ShiftLeft: 'sprint', ShiftRight: 'sprint', KeyC: 'crouch', Space: 'jump' };
function bindInput() {
  const cv = $('#c');
  addEventListener('keydown', e => {
    if (G.state !== 'play') return;
    if (e.code === 'Space' || e.code.startsWith('Arrow') || e.code === 'Tab') e.preventDefault();
    if (e.repeat) return;
    G.keys[e.code] = true;
    if (e.code === 'KeyR') startReload();
    else if (e.code === 'KeyE') interact();
    else if (e.code === 'KeyQ') startHeal('venda');
    else if (e.code === 'KeyH') startHeal('botiquin');
    else if (e.code.startsWith('Digit')) { const n = +e.code.slice(5); const id = WEAPON_ORDER[n - 1]; if (id) { if (WS.inv[id].owned) switchTo(id); else hint('Todavía no tienes el ' + WEAPONS[id].short.toLowerCase() + ': búscalo en una caja de armas', 'info'); } }
    else if (e.code === 'KeyP' && G.noLock) pauseGame();
  });
  addEventListener('keyup', e => { G.keys[e.code] = false; });
  addEventListener('blur', () => { G.keys = {}; G.mouse.l = G.mouse.r = false; });
  cv.addEventListener('mousedown', e => {
    if (G.state !== 'play') return;
    if (!G.locked && !G.noLock) { lockPointer(); return; }
    if (e.button === 0) G.mouse.l = true; else if (e.button === 2) G.mouse.r = true;
  });
  addEventListener('mouseup', e => { if (e.button === 0) G.mouse.l = false; else if (e.button === 2) G.mouse.r = false; });
  cv.addEventListener('contextmenu', e => e.preventDefault());
  addEventListener('mousemove', e => {
    if (G.state !== 'play' || (!G.locked && !G.noLock) || !P.alive) return;
    const fovK = W.camera.fov / 75, s = 0.0022 * G.save.sens * fovK;
    let dx = e.movementX || 0, dy = e.movementY || 0;
    if (Math.abs(dx) > 300 || Math.abs(dy) > 300) return; // salto raro del puntero
    P.yaw -= dx * s; P.pitch = clamp(P.pitch - dy * s, -1.5, 1.5);
    G.swayX = clamp(G.swayX - dx * 0.00012, -0.02, 0.02); G.swayY = clamp(G.swayY + dy * 0.00012, -0.02, 0.02);
  });
  cv.addEventListener('wheel', e => { if (G.state === 'play') { e.preventDefault(); cycleWeapon(e.deltaY > 0 ? 1 : -1); } }, { passive: false });
  document.addEventListener('pointerlockchange', () => {
    G.locked = document.pointerLockElement === cv;
    if (!G.locked && G.state === 'play') pauseGame();
  });
  document.addEventListener('pointerlockerror', () => { G.noLock = true; G.locked = false; hint('Tu navegador no deja ocultar el mouse aquí: mueve el mouse para mirar, P para pausa', 'info'); });
}
function lockPointer() {
  const cv = $('#c');
  if (!cv.requestPointerLock) { G.noLock = true; return; }
  try { const r = cv.requestPointerLock({ unadjustedMovement: false }); if (r && r.catch) r.catch(() => { G.noLock = true; }); } catch (e) { G.noLock = true; }
}
function readInput() {
  const k = G.keys, inp = G.input;
  for (const a of ['f', 'b', 'l', 'r', 'sprint', 'crouch', 'jump']) inp[a] = false;
  for (const code in KEYMAP) if (k[code]) inp[KEYMAP[code]] = true;
  inp.fire = G.mouse.l; inp.ads = G.mouse.r;
  return inp;
}
function interact() {
  if (!P.alive) return;
  const p = ITEMS.near;
  if (!p) return;
  const r = takePickup(p);
  if (r.fail) hint(r.fail, 'info');
  else feed(r.msg);
}

/* ---------- menú y pausa ---------- */
function bindMenu() {
  document.querySelectorAll('[data-act]').forEach(b => b.addEventListener('click', e => {
    SFX.init(); SFX.play('ui');
    const a = e.currentTarget.dataset.act;
    if (a === 'play') startGame('practica');
    else if (a === 'duel') startGame('duelo');
    else if (a === 'rematch') startGame('duelo');
    else if (a === 'resume') resumeGame();
    else if (a === 'controls') showMenu('controls');
    else if (a === 'options') showMenu('options');
    else if (a === 'back') showMenu(G.state === 'pause' ? 'pause' : 'main');
    else if (a === 'quit') { G.state = 'menu'; SFX.ambience(false); stopBot(); $('#ending').hidden = true; if (document.pointerLockElement) document.exitPointerLock(); showMenu('main'); }
    else if (a === 'restart') { startGame(G.mode); }
  }));
  const setDiff = k => { G.save.diff = k; writeSave(); document.querySelectorAll('[data-diff]').forEach(b => b.setAttribute('aria-checked', b.dataset.diff === k)); };
  document.querySelectorAll('[data-diff]').forEach(b => { b.setAttribute('role', 'radio'); b.addEventListener('click', () => { SFX.init(); SFX.play('ui'); setDiff(b.dataset.diff); }); });
  setDiff(G.save.diff);
  const q = $('#opt-quality'); q.value = G.save.quality;
  q.addEventListener('change', () => { G.save.quality = q.value; writeSave(); $('#opt-note').textContent = 'La calidad nueva se aplica al recargar la página.'; });
  const sens = $('#opt-sens'); sens.value = G.save.sens; $('#sens-v').textContent = (+G.save.sens).toFixed(1);
  sens.addEventListener('input', () => { G.save.sens = +sens.value; $('#sens-v').textContent = (+sens.value).toFixed(1); writeSave(); });
  const vol = $('#opt-vol'); vol.value = G.save.vol;
  vol.addEventListener('input', () => { G.save.vol = +vol.value; SFX.vol = G.save.vol; SFX.setVol(); writeSave(); });
  const snd = $('#opt-sound'); snd.checked = G.save.sound;
  snd.addEventListener('change', () => { G.save.sound = snd.checked; SFX.on = snd.checked; SFX.setVol(); writeSave(); });
  const fps = $('#opt-fps'); fps.checked = G.save.fps;
  fps.addEventListener('change', () => { G.save.fps = fps.checked; writeSave(); });
}
function showMenu(which) {
  $('#menu').hidden = false; $('#hud').hidden = which !== 'pause' && G.state !== 'pause';
  document.querySelectorAll('.panel').forEach(p => { p.hidden = p.id !== 'p-' + which; });
  if (which === 'main') {
    const w = G.save.wins, tot = w.facil + w.normal + w.dificil;
    $('#best').textContent = [tot ? `Victorias contra el bot: ${tot} (fácil ${w.facil} · normal ${w.normal} · difícil ${w.dificil})` : '', G.save.best ? 'Récord de práctica: ' + G.save.best + ' dianas' : ''].filter(Boolean).join(' · ');
  }
  document.body.classList.toggle('in-menu', G.state !== 'play');
}
function startGame(mode = 'practica') {
  SFX.init(); SFX.ambience(true);
  G.mode = mode;
  resetWeapons(); resetItems(); spawnPlayer();
  P.bandages = 0; P.medkits = 0;
  G.stats = { targets: 0, shots: 0, hits: 0, deaths: 0, barrels: 0, time: 0, kills: 0, heads: 0 };
  const duel = mode === 'duelo';
  // en el duelo no hay dianas
  for (const t of ITEMS.targets) { t.g.visible = !duel; t.body.layers.set(duel ? 1 : 0); t.head.layers.set(duel ? 1 : 0); }
  $('#stats').hidden = duel; $('#score').hidden = !duel; $('#ending').hidden = true; $('#xhair').hidden = false;
  if (duel) {
    G.duel = { me: 0, bot: 0, goal: 5, over: false };
    $('#sc-me').textContent = '0'; $('#sc-bot').textContent = '0'; $('#sc-goal').textContent = G.duel.goal; $('#sc-diff').textContent = BOT_DIFF[G.save.diff].name;
    startBot(G.save.diff);
  } else { G.duel = null; stopBot(); }
  G.save.plays++; writeSave();
  G.state = 'play';
  $('#menu').hidden = true; $('#hud').hidden = false; $('#dead').hidden = true;
  document.body.classList.remove('in-menu');
  lockPointer();
  hint(duel ? 'El Forastero está en la casa azul. Busca armas mejores en las cajas y gana 5 bajas' : 'Recoge armas, balas y botiquines con E · Derriba las dianas', 'info', 5);
}
function pauseGame() {
  if (G.state !== 'play') return;
  G.state = 'pause'; G.keys = {}; G.mouse.l = G.mouse.r = false;
  if (document.pointerLockElement) document.exitPointerLock();
  showMenu('pause');
  updateStatsPanel();
}
function resumeGame() {
  G.state = 'play'; $('#menu').hidden = true; $('#hud').hidden = false; document.body.classList.remove('in-menu');
  lockPointer();
}
function updateStatsPanel() {
  const acc = G.stats.shots ? Math.round(G.stats.hits / G.stats.shots * 100) : 0;
  $('#pause-stats').innerHTML = `🎯 <b>${G.stats.targets}</b> dianas · 🔫 ${G.stats.shots} disparos · precisión <b>${acc}%</b> · 💥 ${G.stats.barrels} barriles`;
}

/* ---------- avisos del HUD ---------- */
let hintTimer = 0;
function hint(txt, kind = 'info', secs = 2.4) {
  const h = $('#hint'); if (h.textContent === txt && !h.hidden) { hintTimer = secs; return; }
  h.textContent = txt; h.className = kind; h.hidden = false; hintTimer = secs;
}
G.hint = hint;
function feed(txt) {
  const d = document.createElement('div'); d.className = 'fi'; d.textContent = txt;
  $('#feed').prepend(d);
  setTimeout(() => d.classList.add('out'), 2600); setTimeout(() => d.remove(), 3100);
  while ($('#feed').children.length > 5) $('#feed').lastChild.remove();
}
G.hitmarker = (kill, head, what = 'diana') => {
  const h = $('#hitm'); h.className = kill ? 'kill' : head ? 'head' : ''; h.style.opacity = 1; h.dataset.t = performance.now();
  if (kill && what === 'diana') feed(head ? '🎯 ¡Diana derribada de un tiro a la cabeza!' : '🎯 Diana derribada');
};
// Marcador del duelo
function scorePop(id) { const e = $(id); e.classList.remove('pop'); void e.offsetWidth; e.classList.add('pop'); }
G.onBotDown = head => {
  G.stats.kills++; if (head) G.stats.heads++;
  feed(head ? '💀 ¡Eliminaste al Forastero de un tiro a la cabeza!' : '💀 Eliminaste al Forastero');
  if (!G.duel) return;
  G.duel.me++; $('#sc-me').textContent = G.duel.me; scorePop('#sc-me');
  checkDuelEnd();
};
function checkDuelEnd() {
  const d = G.duel; if (!d || d.over) return;
  if (d.me < d.goal && d.bot < d.goal) return;
  d.over = true;
  const win = d.me >= d.goal;
  if (win) G.save.wins[G.save.diff]++; else G.save.losses++;
  writeSave();
  setTimeout(() => {
    if (G.state === 'menu' || G.duel !== d) return;
    $('#menu').hidden = true; $('#hud').hidden = false;
    const acc = G.stats.shots ? Math.round(G.stats.hits / G.stats.shots * 100) : 0;
    $('#end-title').textContent = win ? '¡Ganaste!' : 'Perdiste';
    $('#ending').classList.toggle('lose', !win);
    $('#end-score').textContent = `Tú ${d.me} — ${d.bot} Forastero (${BOT_DIFF[G.save.diff].name})`;
    $('#end-stats').textContent = `${G.stats.kills} bajas · ${G.stats.heads} a la cabeza · precisión ${acc}% · ${Math.round(G.stats.time)} s` + (win && G.save.diff !== 'dificil' ? ' · Prueba una dificultad más alta' : '');
    $('#ending').hidden = false; $('#dead').hidden = true; $('#xhair').hidden = true;
    G.state = 'end'; G.keys = {}; G.mouse.l = G.mouse.r = false;
    if (document.pointerLockElement) document.exitPointerLock();
    SFX.play(win ? 'pickupGun' : 'hurt');
  }, 1600);
}
G.damageFlash = (n, pos) => {
  $('#dmg').style.opacity = Math.min(1, 0.35 + n / 60);
  if (pos) { const a = Math.atan2(pos.x - P.pos.x, pos.z - P.pos.z); const rel = a - Math.atan2(-Math.sin(P.yaw), -Math.cos(P.yaw)); const el = $('#dmgdir'); el.style.transform = `translate(-50%,-50%) rotate(${-rel}rad)`; el.style.opacity = 1; }
};
G.onDeath = from => {
  const why = from === 'caída' ? 'Te caíste de muy alto' : from === 'explosión' ? 'Te alcanzó la explosión de un barril' : from === 'bot' ? 'Te eliminó el Forastero' : 'Te eliminaron';
  $('#dead-why').textContent = why; $('#dead').hidden = false;
  // en el duelo cualquier muerte le da el punto al rival
  if (G.duel && !G.duel.over) { G.duel.bot++; $('#sc-bot').textContent = G.duel.bot; scorePop('#sc-bot'); checkDuelEnd(); }
};

/* ---------- bucle ---------- */
let last = performance.now();
function frame(now) {
  const raw = (now - last) / 1000, dt = Math.min(0.05, raw); last = now;
  G.time += dt;
  if (G.state === 'play') { adaptResolution(raw); update(dt); }
  else if (G.state !== 'end' && G.state !== 'pause') menuCamera(dt);
  W.windU.value = G.time; W.skyU.time.value = G.time;
  updateFX(dt);
  render();
  // FPS
  G.fpsN++; G.fpsT += raw;
  if (G.fpsT >= 0.5) { G.fps = Math.round(G.fpsN / G.fpsT); G.fpsN = 0; G.fpsT = 0; const f = $('#fps'); f.hidden = !G.save.fps || G.state !== 'play'; f.textContent = G.fps + ' FPS' + (PERF.scale < 1 ? ' · ' + Math.round(PERF.scale * 100) + '%' : ''); }
  requestAnimationFrame(frame);
}
function update(dt) {
  G.stats.time += dt;
  const inp = readInput();
  movePlayer(dt, inp);
  updateHeal(dt, inp);
  updateWeapons(dt, inp);
  updateItems(dt);
  updateBot(dt);
  // muerte y reaparición
  if (!P.alive) {
    P.deadT -= dt;
    $('#dead-t').textContent = Math.max(1, Math.ceil(P.deadT));
    if (P.deadT <= 0 && !(G.duel && G.duel.over)) { $('#dead').hidden = true; resetWeapons(); spawnPlayer(); P.bandages = 0; P.medkits = 0; hint('Reapareciste en tu casa con la pistola', 'info'); }
  }
  // objeto para recoger
  const dir = new THREE.Vector3(-Math.sin(P.yaw), 0, -Math.cos(P.yaw));
  ITEMS.near = P.alive ? findNearPickup(P.pos, dir) : null;
  // cámara
  G.swayX *= Math.pow(0.002, dt); G.swayY *= Math.pow(0.002, dt);
  G.shake = Math.max(0, G.shake - dt * 2.2);
  const w = WEAPONS[WS.cur], scoped = w.scope && WS.adsT > 0.85;
  let sx = 0, sy = 0;
  if (scoped) { const amp = WS.holdBreath ? 0.0008 : 0.005; sx = Math.sin(G.time * 0.9) * amp; sy = Math.sin(G.time * 1.37) * amp * 0.8; }
  const sh = G.shake * G.shake;
  W.camera.position.set(P.pos.x + (Math.random() - 0.5) * sh * 0.3, P.camY + (Math.random() - 0.5) * sh * 0.3, P.pos.z);
  W.camera.rotation.order = 'YXZ';
  W.camera.rotation.set(clamp(P.pitch + WS.kick + sy, -1.55, 1.55), P.yaw + sx, P.alive ? 0 : 0.5);
  const baseFov = 75 + (P.sprinting ? 6 : 0);
  const fov = lerp(baseFov, w.adsFov, WS.adsT);
  if (Math.abs(W.camera.fov - fov) > 0.01) { W.camera.fov += (fov - W.camera.fov) * Math.min(1, dt * 14); W.camera.updateProjectionMatrix(); }
  W.sun.position.set(P.pos.x, 0, P.pos.z).addScaledVector(W.sunDir, 90); W.sun.target.position.set(P.pos.x, 0, P.pos.z);
  // adaptación del ojo: dentro de las casas se aclara la imagen, como una cámara real
  const inHouse = [W.houseA, W.houseB].some(h => Math.abs(P.pos.x - h.cx) < h.hw && Math.abs(P.pos.z - h.cz) < h.hd);
  G.eye = lerp(G.eye ?? 0, inHouse ? 1 : 0, Math.min(1, dt * 1.6));
  W.renderer.toneMappingExposure = 1 + G.eye * 0.85; W.hemi.intensity = 0.85 + G.eye * 1.1; W.hemi.groundColor.setHex(0x6e5a3c).lerp(G.hemiIn || (G.hemiIn = new THREE.Color(0xb89870)), G.eye);
  // ambiente
  G.birdT -= dt; if (G.birdT <= 0) { G.birdT = 3 + Math.random() * 7; SFX.play('bird'); }
  if (P.alive && P.hp < 30) { G.heartT -= dt; if (G.heartT <= 0) { G.heartT = 1.1; SFX.play('heart'); } }
  updateHUD(dt);
}
function menuCamera(dt) {
  const t = G.time * 0.05, R = 46;
  W.camera.position.set(Math.cos(t) * R, 15 + Math.sin(t * 2) * 2, Math.sin(t) * R * 0.75);
  W.camera.lookAt(0, 2, 0);
  if (W.camera.fov !== 60) { W.camera.fov = 60; W.camera.updateProjectionMatrix(); }
  W.sun.position.copy(W.sunDir).multiplyScalar(90); W.sun.target.position.set(0, 0, 0);
  W.renderer.toneMappingExposure = 1; W.hemi.intensity = 0.85; W.hemi.groundColor.setHex(0x6e5a3c);
}
function render() {
  const r = W.renderer;
  r.clear();
  r.render(W.scene, W.camera);
  if (G.state === 'play' || G.state === 'pause') {
    r.clearDepth();
    W.vmSun.position.copy(W.sunDir).applyQuaternion(W.camera.quaternion.clone().invert());
    r.render(W.vmScene, W.vmCam);
  }
}

/* ---------- HUD ---------- */
function setText(id, v) { const h = G.hud; if (h[id] !== v) { h[id] = v; $(id).textContent = v; } }
function updateHUD(dt) {
  const w = WEAPONS[WS.cur], inv = WS.inv[WS.cur];
  // vida
  const hp = Math.ceil(P.hp);
  if (G.hud.hp !== hp) { G.hud.hp = hp; $('#hp-fill').style.width = hp + '%'; $('#hp-fill').style.background = hp > 60 ? '#5bd46a' : hp > 30 ? '#f2c14e' : '#e5493a'; $('#hp-n').textContent = hp; $('#hud').classList.toggle('low', hp < 30); }
  setText('#n-venda', '×' + P.bandages); setText('#n-botiquin', '×' + P.medkits);
  $('#i-venda').classList.toggle('off', !P.bandages); $('#i-botiquin').classList.toggle('off', !P.medkits);
  // balas
  setText('#w-name', w.name);
  setText('#w-mag', String(inv.mag)); setText('#w-res', String(inv.reserve));
  $('#w-mag').classList.toggle('empty', inv.mag === 0);
  $('#w-mag').classList.toggle('low', inv.mag > 0 && inv.mag <= Math.ceil(w.mag * 0.25));
  const slots = WEAPON_ORDER.map(id => (WS.inv[id].owned ? '1' : '0') + (id === WS.cur ? 'c' : '')).join('');
  if (G.hud.slots !== slots) { G.hud.slots = slots; document.querySelectorAll('#slots .sl').forEach((el, i) => { const id = WEAPON_ORDER[i]; el.classList.toggle('own', WS.inv[id].owned); el.classList.toggle('cur', id === WS.cur); }); }
  let st = '';
  if (WS.reloading) st = 'Recargando…'; else if (inv.mag === 0 && inv.reserve === 0) st = 'Sin balas'; else if (inv.mag === 0) st = 'R para recargar';
  setText('#w-state', st);
  // mira
  const spread = currentSpread(), pxPerRad = window.innerHeight / (2 * Math.tan(W.camera.fov * Math.PI / 360));
  const gap = clamp(spread * pxPerRad, 4, 90);
  const xh = $('#xhair');
  xh.style.setProperty('--gap', gap.toFixed(1) + 'px');
  xh.style.opacity = WS.adsT > 0.5 || !P.alive || P.sprinting ? 0 : 1;
  $('#scope').hidden = !(w.scope && WS.adsT > 0.85);
  $('#breath').hidden = $('#scope').hidden;
  if (!$('#scope').hidden) $('#breath-fill').style.width = (WS.breath / 4 * 100) + '%';
  // marcador de impacto
  const hm = $('#hitm'); if (hm.style.opacity > 0) { const t = (performance.now() - (+hm.dataset.t || 0)) / 1000; hm.style.opacity = Math.max(0, 1 - t / 0.35); }
  // daño
  const dm = $('#dmg'); const o = +dm.style.opacity || 0; if (o > 0) dm.style.opacity = Math.max(P.hp < 30 ? 0.35 : 0, o - dt * 1.2);
  const dd = $('#dmgdir'); const od = +dd.style.opacity || 0; if (od > 0) dd.style.opacity = Math.max(0, od - dt * 0.8);
  // curación
  const hb = $('#healbar');
  if (P.healing) { hb.hidden = false; $('#heal-fill').style.width = (P.healing.t / P.healing.dur * 100) + '%'; setText('#heal-txt', P.healing.kind === 'venda' ? 'Poniéndote vendas…' : 'Usando el botiquín…'); } else hb.hidden = true;
  // recoger
  const near = ITEMS.near;
  if (near) { setText('#prompt-txt', pickupLabel(near)); $('#prompt').hidden = false; ITEMS.glow.visible = true; ITEMS.glow.position.set(near.x, near.y + 0.55 + Math.sin(G.time * 4) * 0.05, near.z); }
  else { $('#prompt').hidden = true; ITEMS.glow.visible = false; }
  // marcador de dianas
  setText('#s-targets', String(G.stats.targets));
  const acc = G.stats.shots ? Math.round(G.stats.hits / G.stats.shots * 100) + '%' : '—';
  setText('#s-acc', acc);
  if (G.stats.targets > G.save.best) { G.save.best = G.stats.targets; if (G.stats.targets % 3 === 0) writeSave(); }
  if (hintTimer > 0) { hintTimer -= dt; if (hintTimer <= 0) $('#hint').hidden = true; }
}

// Para las pruebas automáticas
window.DUELO = { BOT, NAV, findPath, hitBot,  step: sec => { for (let t = 0; t < sec; t += 1 / 60) { G.time += 1 / 60; update(1 / 60); } },  G, P, W, WS, ITEMS, fire: () => fire(), giveWeapon, startGame, takePickup, findNearPickup, explodeBarrel, damagePlayer };
window.addEventListener('load', () => {
  try { boot(); }
  catch (e) { console.error(e); $('#loading').innerHTML = '<b>No se pudo iniciar el juego.</b><br>Tu navegador no tiene WebGL activado o la tarjeta de video no es compatible.<br><small>' + String(e.message || e) + '</small>'; }
});
