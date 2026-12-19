'use strict';
// Duelo en la Chacra: el bot rival, "el Forastero". Cuerpo animado, mapa de navegación en rejilla
// (A*), vista con línea de visión y camuflaje (maíz, agacharse), oído (disparos y pasos), búsqueda,
// combate con ráfagas y movimiento lateral, coberturas para curarse y tres dificultades.

const BOT_DIFF = {
  facil: { name: 'Fácil', react: 1.0, acc: 0.3, dmg: 0.55, speed: 3.3, view: 45, fov: 0.45, burst: [2, 3], pause: [0.8, 1.4], cover: false, head: 0.04, hunt: 0.3, turn: 4 },
  normal: { name: 'Normal', react: 0.6, acc: 0.48, dmg: 0.75, speed: 3.9, view: 65, fov: 0.3, burst: [3, 5], pause: [0.5, 0.9], cover: true, head: 0.08, hunt: 0.5, turn: 6 },
  dificil: { name: 'Difícil', react: 0.32, acc: 0.66, dmg: 0.95, speed: 4.4, view: 85, fov: 0.15, burst: [4, 7], pause: [0.3, 0.6], cover: true, head: 0.14, hunt: 0.75, turn: 8 },
};
const BOT = {
  g: null, body: null, spine: null, head: null, legs: [], knees: [], arms: [], guns: {}, hit: [],
  pos: new THREE.Vector3(), vel: new THREE.Vector3(), yaw: 0, pitch: 0, hp: 100, alive: false, on: false,
  diff: BOT_DIFF.normal, state: 'patrulla', path: [], pathI: 0, goal: null, repathT: 0,
  seeT: 0, visible: false, lastSeen: new THREE.Vector3(), lastSeenT: -99, percT: 0, engageT: 0,
  shootT: 0, burstN: 0, wpn: 'pistola', mag: 12, reloadT: 0, strafe: 1, strafeT: 0, deadT: 0, dieT: 0,
  hideT: 0, cover: null, lastHitT: -99, walk: 0, stepT: 0, crouch: 0, lookT: 0, flinch: 0, stuckT: 0, lastPos: new THREE.Vector3(),
};
const NAV = { cell: 0.8, x0: -41.2, z0: -31.2, nx: 0, nz: 0, ok: null };

/* ---------- mapa de navegación: rejilla de celdas por donde cabe una persona ---------- */
function buildNav() {
  NAV.nx = Math.ceil(82.4 / NAV.cell); NAV.nz = Math.ceil(62.4 / NAV.cell);
  NAV.ok = new Uint8Array(NAV.nx * NAV.nz);
  // obstáculos a la altura del cuerpo (los escalones bajos y los pisos no cuentan)
  const cols = W.colliders.filter(c => c.on && !c.thin && c.y0 < 1.5 && c.y1 > 0.5);
  for (let j = 0; j < NAV.nz; j++) for (let i = 0; i < NAV.nx; i++) {
    const x = NAV.x0 + (i + 0.5) * NAV.cell, z = NAV.z0 + (j + 0.5) * NAV.cell;
    if (Math.abs(x) > BOUND.x - 0.5 || Math.abs(z) > BOUND.z - 0.5) continue;
    let free = true;
    for (const c of cols) { if (Math.abs(x - c.x) > c.hx + c.hz + 1 || Math.abs(z - c.z) > c.hx + c.hz + 1) continue; if (pushOut(x, z, 0.42, c)) { free = false; break; } }
    if (free) NAV.ok[j * NAV.nx + i] = 1;
  }
}
const navCell = (x, z) => [Math.floor((x - NAV.x0) / NAV.cell), Math.floor((z - NAV.z0) / NAV.cell)];
const navOk = (i, j) => i >= 0 && j >= 0 && i < NAV.nx && j < NAV.nz && NAV.ok[j * NAV.nx + i] === 1;
const navPos = (i, j) => [NAV.x0 + (i + 0.5) * NAV.cell, NAV.z0 + (j + 0.5) * NAV.cell];
function navNearest(x, z) {
  const [ci, cj] = navCell(x, z);
  if (navOk(ci, cj)) return [ci, cj];
  for (let r = 1; r < 14; r++) for (let dj = -r; dj <= r; dj++) for (let di = -r; di <= r; di++) {
    if (Math.max(Math.abs(di), Math.abs(dj)) !== r) continue;
    if (navOk(ci + di, cj + dj)) return [ci + di, cj + dj];
  }
  return null;
}
// ¿se puede caminar en línea recta de a a b? (para acortar el camino)
function navLine(ax, az, bx, bz) {
  const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / (NAV.cell * 0.4));
  for (let k = 1; k < n; k++) { const t = k / n, [i, j] = navCell(lerp(ax, bx, t), lerp(az, bz, t)); if (!navOk(i, j)) return false; }
  return true;
}
// A* con montículo binario
function findPath(fx, fz, tx, tz) {
  const s = navNearest(fx, fz), e = navNearest(tx, tz);
  if (!s || !e) return [];
  const N = NAV.nx * NAV.nz, si = s[1] * NAV.nx + s[0], ei = e[1] * NAV.nx + e[0];
  const gS = new Float32Array(N).fill(1e9), from = new Int32Array(N).fill(-1), closed = new Uint8Array(N);
  const heap = [], hv = [];
  const push = (n, f) => { heap.push(n); hv.push(f); let i = heap.length - 1; while (i > 0) { const p = (i - 1) >> 1; if (hv[p] <= hv[i]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; [hv[p], hv[i]] = [hv[i], hv[p]]; i = p; } };
  const pop = () => { const top = heap[0], lh = heap.pop(), lv = hv.pop(); if (heap.length) { heap[0] = lh; hv[0] = lv; let i = 0; for (;;) { const l = i * 2 + 1, r = l + 1; let m = i; if (l < heap.length && hv[l] < hv[m]) m = l; if (r < heap.length && hv[r] < hv[m]) m = r; if (m === i) break; [heap[m], heap[i]] = [heap[i], heap[m]]; [hv[m], hv[i]] = [hv[i], hv[m]]; i = m; } } return top; };
  const h = n => { const dx = Math.abs(n % NAV.nx - e[0]), dz = Math.abs((n / NAV.nx | 0) - e[1]); return Math.max(dx, dz) + 0.414 * Math.min(dx, dz); };
  gS[si] = 0; push(si, h(si));
  let iter = 0;
  while (heap.length && iter++ < 12000) {
    const n = pop(); if (n === ei) break; if (closed[n]) continue; closed[n] = 1;
    const ni = n % NAV.nx, nj = n / NAV.nx | 0;
    for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) {
      if (!di && !dj) continue;
      const i = ni + di, j = nj + dj; if (!navOk(i, j)) continue;
      if (di && dj && (!navOk(ni + di, nj) || !navOk(ni, nj + dj))) continue;
      const m = j * NAV.nx + i, g = gS[n] + (di && dj ? 1.414 : 1);
      if (g < gS[m]) { gS[m] = g; from[m] = n; push(m, g + h(m)); }
    }
  }
  if (from[ei] === -1 && si !== ei) return [];
  const cells = []; for (let n = ei; n !== -1; n = from[n]) cells.push(n);
  cells.reverse();
  const pts = cells.map(n => navPos(n % NAV.nx, n / NAV.nx | 0));
  // acortar: saltar puntos mientras se pueda ir en línea recta
  const out = []; let a = [fx, fz], k = 0;
  while (k < pts.length - 1) { let far = k + 1; for (let t = pts.length - 1; t > k + 1; t--) if (navLine(a[0], a[1], pts[t][0], pts[t][1])) { far = t; break; } out.push(pts[far]); a = pts[far]; k = far; }
  if (!out.length && pts.length) out.push(pts[pts.length - 1]);
  return out;
}

/* ---------- cuerpo ---------- */
function buildBot() {
  const mat = (c, r = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: r });
  const skin = mat(0xb98466, 0.7), jacket = mat(0x6a4a34, 0.8), jeans = mat(0x34404f, 0.95), boots = mat(0x2a2018, 0.6),
    cap = mat(0x3d4a2c), band = mat(0x9a2a22, 0.9), vest = mat(0x4a4f36, 0.9), belt = mat(0x2a1e14, 0.6), dark = mat(0x111111, 0.4);
  const cap0 = (r, len) => new THREE.CapsuleGeometry(r, len, 3, 10);
  const m = (geo, mt, x = 0, y = 0, z = 0, par) => { const me = new THREE.Mesh(geo, mt); me.position.set(x, y, z); me.castShadow = true; me.receiveShadow = true; par.add(me); return me; };
  const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
  const hips = new THREE.Group(); hips.position.y = 0.95; body.add(hips);
  // piernas
  for (const s of [-1, 1]) {
    const leg = new THREE.Group(); leg.position.set(s * 0.1, 0, 0); hips.add(leg);
    m(cap0(0.078, 0.3), jeans, 0, -0.22, 0, leg);
    const knee = new THREE.Group(); knee.position.y = -0.45; leg.add(knee);
    m(cap0(0.066, 0.3), jeans, 0, -0.21, 0, knee);
    m(new THREE.BoxGeometry(0.12, 0.1, 0.26), boots, 0, -0.44, -0.04, knee);
    BOT.legs.push(leg); BOT.knees.push(knee);
  }
  // tronco (se inclina para apuntar)
  const spine = new THREE.Group(); spine.position.y = 0.95; body.add(spine);
  const torso = m(cap0(0.17, 0.32), jacket, 0, 0.3, 0, spine); torso.scale.set(1.15, 1, 0.72);
  const vs = m(new THREE.BoxGeometry(0.34, 0.34, 0.27), vest, 0, 0.32, 0, spine);
  for (const s of [-1, 1]) m(new THREE.BoxGeometry(0.09, 0.1, 0.03), vest, s * 0.08, 0.26, -0.15, spine); // bolsillos
  m(new THREE.CylinderGeometry(0.19, 0.19, 0.06, 14), belt, 0, 0.04, 0, spine).scale.z = 0.75;
  // cabeza: gorra, pañuelo en la cara y ojos
  const head = new THREE.Group(); head.position.y = 0.62; spine.add(head);
  m(new THREE.CylinderGeometry(0.06, 0.07, 0.1, 10), skin, 0, 0.0, 0, head);
  const sk = m(new THREE.SphereGeometry(0.12, 16, 12), skin, 0, 0.12, 0, head); sk.scale.set(0.95, 1.1, 1);
  m(new THREE.SphereGeometry(0.126, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), cap, 0, 0.15, 0, head);
  m(new THREE.BoxGeometry(0.2, 0.014, 0.13), cap, 0, 0.165, -0.12, head);
  const bd = m(new THREE.CylinderGeometry(0.125, 0.12, 0.1, 14, 1, false, Math.PI * 0.55, Math.PI * 0.9), band, 0, 0.07, 0, head); bd.rotation.y = Math.PI;
  m(new THREE.ConeGeometry(0.06, 0.1, 4), band, 0, 0.0, -0.09, head).rotation.x = Math.PI;
  for (const s of [-1, 1]) m(new THREE.SphereGeometry(0.014, 8, 6), dark, s * 0.042, 0.135, -0.105, head);
  // brazos en posición de tiro
  const arm = (s, rx, ry, erx) => {
    const a = new THREE.Group(); a.position.set(s * 0.24, 0.5, 0); a.rotation.order = 'YXZ'; a.rotation.set(rx, ry, 0); spine.add(a);
    m(cap0(0.065, 0.2), jacket, 0, -0.15, 0, a);
    const el = new THREE.Group(); el.position.y = -0.3; el.rotation.x = erx; a.add(el);
    m(cap0(0.056, 0.2), jacket, 0, -0.13, 0, el);
    m(new THREE.SphereGeometry(0.05, 10, 8), skin, 0, -0.29, 0, el);
    BOT.arms.push(a); return a;
  };
  arm(1, 1.15, 0.35, 0.45); arm(-1, 1.35, -0.6, 0.3);
  // armas (se ve la que lleva)
  for (const id of ['pistola', 'rifle', 'escopeta']) {
    const R = buildGun(id); R.g.position.set(0.06, 0.4, -0.38); spine.add(R.g); R.g.visible = false;
    R.g.traverse(o => { if (o.isMesh) o.castShadow = true; });
    BOT.guns[id] = R;
  }
  // zonas de impacto (invisibles)
  const hb = new THREE.MeshBasicMaterial({ visible: false });
  const zone = (w, h, d, x, y, z, par, part) => { const z0 = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), hb); z0.position.set(x, y, z); z0.userData = { kind: 'bot', part }; par.add(z0); BOT.hit.push(z0); ITEMS.hitList.push(z0); };
  zone(0.27, 0.3, 0.28, 0, 0.13, -0.01, head, 'head');
  zone(0.48, 0.62, 0.34, 0, 0.32, 0, spine, 'body');
  zone(0.38, 0.95, 0.3, 0, -0.47, 0, hips, 'legs');
  BOT.g = g; BOT.body = body; BOT.spine = spine; BOT.head = head; BOT.hips = hips;
  g.visible = false; W.scene.add(g);
  setBotHittable(false);
}
function setBotHittable(on) { for (const h of BOT.hit) h.layers.set(on ? 0 : 1); }
function showBotGun() { for (const id in BOT.guns) BOT.guns[id].g.visible = id === BOT.wpn; }

/* ---------- partida ---------- */
function startBot(diffKey) {
  if (!NAV.ok) buildNav();
  BOT.diff = BOT_DIFF[diffKey] || BOT_DIFF.normal;
  BOT.on = true; spawnBot();
}
function stopBot() { BOT.on = false; BOT.alive = false; BOT.g.visible = false; setBotHittable(false); }
function spawnBot() {
  // aparece en su lado (casa B o junto a ella), lejos del jugador
  const opts = [W.houseB.spawn, [30.5, 12], [31, -14], [24, -6]];
  let best = opts[0], bd = -1;
  for (const o of opts) { const d = Math.hypot(o[0] - P.pos.x, o[1] - P.pos.z) + Math.random() * 6; if (d > bd) { bd = d; best = o; } }
  BOT.pos.set(best[0], 0.06, best[1]); BOT.vel.set(0, 0, 0); BOT.yaw = Math.PI / 2; BOT.pitch = 0;
  BOT.hp = 100; BOT.alive = true; BOT.state = 'patrulla'; BOT.path = []; BOT.goal = null; BOT.seeT = 0; BOT.visible = false;
  BOT.wpn = 'pistola'; BOT.mag = WEAPONS.pistola.mag; BOT.reloadT = 0; BOT.shootT = 0.5; BOT.burstN = 0; BOT.cover = null; BOT.lastSeenT = -99;
  BOT.dieT = 0; BOT.flinch = 0; BOT.crouch = 0;
  BOT.g.visible = true; BOT.body.rotation.set(0, 0, 0); BOT.body.position.set(0, 0, 0);
  setBotHittable(true); showBotGun();
}
function killBot(head) {
  BOT.alive = false; BOT.deadT = 4; BOT.dieT = 0.001; setBotHittable(false);
  SFX.play('targetDown');
  if (G.onBotDown) G.onBotDown(head);
}
// El jugador le dio al bot (lo llama fire())
function hitBot(point, dmg, headMul, part) {
  if (!BOT.alive) return { kill: false, head: false };
  const head = part === 'head';
  BOT.hp -= dmg * (head ? headMul : part === 'legs' ? 0.75 : 1);
  BOT.lastHitT = G.time; BOT.flinch = 1;
  // se entera de dónde vienen los tiros
  BOT.lastSeen.copy(P.pos); BOT.lastSeenT = G.time; BOT.seeT = Math.max(BOT.seeT, BOT.diff.react * 0.7);
  if (BOT.state === 'patrulla') { BOT.state = 'buscar'; BOT.path = []; BOT.searchSet = false; }
  if (BOT.hp <= 0) { killBot(head); return { kill: true, head }; }
  SFX.play(head ? 'headshot' : 'hitTarget');
  return { kill: false, head };
}
// Oye un disparo o pasos del jugador
function botHear(pos, loud) {
  if (!BOT.on || !BOT.alive) return;
  const d = Math.hypot(pos.x - BOT.pos.x, pos.z - BOT.pos.z);
  if (d > loud) return;
  if (!BOT.visible) {
    const err = d * 0.12;
    BOT.lastSeen.set(pos.x + (Math.random() - 0.5) * err, 0, pos.z + (Math.random() - 0.5) * err); BOT.lastSeenT = G.time;
    if (BOT.state === 'patrulla' || BOT.state === 'buscar') { BOT.state = 'buscar'; BOT.path = []; BOT.searchSet = false; }
  }
}

/* ---------- sentidos ---------- */
const _be = new THREE.Vector3(), _pe = new THREE.Vector3(), _bd = new THREE.Vector3(), _bray = new THREE.Raycaster();
let _losMeshes = null;
function losClear(a, b) {
  if (!_losMeshes) _losMeshes = W.hitMeshes.filter(m => !m.userData.ground);
  _bd.subVectors(b, a); const d = _bd.length(); _bd.divideScalar(d);
  _bray.set(a, _bd); _bray.near = 0.1; _bray.far = d - 0.25;
  return _bray.intersectObjects(_losMeshes, false).length === 0;
}
const botEye = () => _be.set(BOT.pos.x, BOT.pos.y + 1.6 - BOT.crouch * 0.45, BOT.pos.z);
const playerEye = () => _pe.set(P.pos.x, P.pos.y + P.eye * 0.92, P.pos.z);
function perceive() {
  const d = BOT.diff;
  if (!P.alive) { BOT.visible = false; BOT.seeT = 0; return; }
  const e = botEye().clone(), t = playerEye();
  const dx = t.x - e.x, dz = t.z - e.z, dist = Math.hypot(dx, dz);
  let can = dist < d.view;
  if (can && dist > 3.5) {
    const dot = (-Math.sin(BOT.yaw) * dx - Math.cos(BOT.yaw) * dz) / dist;
    can = dot > (BOT.state === 'combate' ? -0.3 : d.fov);
  }
  if (can) can = losClear(e, t) || losClear(e, _pe.set(P.pos.x, P.pos.y + 0.9, P.pos.z));
  if (can) {
    // camuflaje: en el maíz, agachado o muy lejos cuesta más reconocerte
    let gain = 0.2;
    if (dist > 6 && inPoly(P.pos.x, P.pos.z, ZONES.huerto)) gain *= 0.35;
    if (P.crouch) gain *= 0.7;
    if (dist > 40) gain *= 0.7;
    if (G.time - BOT.lastSeenT < 2) gain *= 1.6; // te acaba de ver: te sigue con la vista
    BOT.visible = true; BOT.seeT += gain; BOT.lastSeen.copy(P.pos); BOT.lastSeenT = G.time;
    if (BOT.state !== 'combate' && BOT.state !== 'cubrirse') { BOT.state = 'combate'; BOT.engageT = 0; BOT.path = []; }
  } else { BOT.visible = false; BOT.seeT = Math.max(0, BOT.seeT - 0.12); }
  // pasos del jugador corriendo cerca
  if (P.sprinting && P.onGround && P.hspeed > 3) botHear(P.pos, 14);
}

/* ---------- disparo del bot ---------- */
const _bm = new THREE.Vector3(), _bt = new THREE.Vector3(), _bmiss = new THREE.Vector3();
function botShoot() {
  const w = WEAPONS[BOT.wpn], d = BOT.diff, R = BOT.guns[BOT.wpn];
  BOT.mag--;
  R.muzzle.getWorldPosition(_bm);
  _bt.set(P.pos.x, P.pos.y + (P.crouch ? 0.75 : 1.15), P.pos.z);
  const dist = _bm.distanceTo(_bt);
  SFX.play('shot', BOT.wpn, BOT.pos);
  W.flash.position.copy(_bm); W.flash.intensity = 6;
  for (let i = 0; i < 4; i++) emit(FX.sys.sparks, _bm.x, _bm.y, _bm.z, (Math.random() - 0.5) * 3, Math.random() * 2, (Math.random() - 0.5) * 3, 0.12, 0.08, 0.02, 1, 1, 0.75, 0.35, 0, 0.5);
  let p = d.acc * clamp(1.15 - dist / 70, 0.3, 1);
  if (P.sprinting) p *= 0.65; else if (P.hspeed > 1) p *= 0.85;
  if (P.crouch) p *= 0.85;
  if (BOT.vel.lengthSq() > 1) p *= 0.8;
  if (BOT.engageT < 0.7) p *= 0.55; // el primer tiro casi siempre falla un poco
  if (BOT.wpn === 'escopeta') p = clamp(p * 1.8 - dist / 30, 0.05, 0.95);
  const f = w.fall, fall = dist <= f[0] ? 1 : dist >= f[1] ? f[2] : lerp(1, f[2], (dist - f[0]) / (f[1] - f[0]));
  let dmg = 0, hits = 0;
  for (let k = 0; k < w.pellets; k++) if (Math.random() < p) { hits++; dmg += w.dmg * fall * d.dmg * (Math.random() < d.head ? w.head : 1); }
  if (hits) damagePlayer(Math.round(dmg), 'bot', BOT.pos);
  // trazadora y balas que pasan cerca e impactan alrededor
  const misses = Math.min(3, w.pellets - hits);
  if (hits) tracerFX(_bm, _bt);
  for (let k = 0; k < (hits ? Math.min(1, misses) : Math.max(1, misses)); k++) {
    const off = 0.5 + Math.random() * 1.2, a = Math.random() * Math.PI * 2;
    _bmiss.set(_bt.x + Math.cos(a) * off, _bt.y + Math.sin(a) * off * 0.6, _bt.z + Math.sin(a) * off * 0.8);
    _bd.subVectors(_bmiss, _bm).normalize();
    _bray.set(_bm, _bd); _bray.near = 0.2; _bray.far = dist + 25;
    const h = _bray.intersectObjects(W.hitMeshes, false)[0];
    const end = h ? h.point : _bm.clone().addScaledVector(_bd, dist + 25);
    if (k === 0) tracerFX(_bm, end);
    if (h) {
      const n = h.face ? h.face.normal.clone().transformDirection(h.object.matrixWorld) : _bd.clone().negate();
      let surf = h.object.userData.surf || (h.object.material && h.object.material.userData.surf) || 'tierra';
      if (h.object.userData.ground) surf = groundSurf(h.point.x, h.point.z);
      impactFX(h.point, n, surf); SFX.play('impact', surf, h.point);
    }
  }
}

/* ---------- movimiento ---------- */
function botGoTo(x, z) {
  BOT.path = findPath(BOT.pos.x, BOT.pos.z, x, z); BOT.pathI = 0; BOT.goal = [x, z]; BOT.repathT = 1.2;
}
function pickPatrol() {
  // primero un arma mejor que la pistola
  if (BOT.wpn === 'pistola') {
    let best = null, bd = 1e9;
    for (const p of ITEMS.pickups) if (p.t === 'arma' && p.active && p.w !== 'francotirador') { const d = Math.hypot(p.x - BOT.pos.x, p.z - BOT.pos.z); if (d < bd) { bd = d; best = p; } }
    if (best) { botGoTo(best.x, best.z + (best.z > 0 ? -1.2 : 1.2)); return; }
  }
  if (Math.random() < BOT.diff.hunt && P.alive) { botGoTo(P.pos.x + (Math.random() - 0.5) * 22, P.pos.z + (Math.random() - 0.5) * 18); return; }
  const spots = [[0, 0], [-8, 4], [8, -6], [4, -12], [-12, -10], [12, 10], [-2, -21], [12, -20], [-10, 20], [8, 22], [-18, 0], [18, 0], [-20, 14], [20, -14]];
  const s = spots[Math.random() * spots.length | 0];
  botGoTo(s[0] + (Math.random() - 0.5) * 3, s[1] + (Math.random() - 0.5) * 3);
}
// busca un lugar cercano donde el jugador no lo vea
function pickCover() {
  const t = playerEye().clone();
  for (let k = 0; k < 16; k++) {
    const a = Math.random() * Math.PI * 2, r = 4 + Math.random() * 9;
    const x = BOT.pos.x + Math.cos(a) * r, z = BOT.pos.z + Math.sin(a) * r;
    const c = navNearest(x, z); if (!c) continue;
    const [cx, cz] = navPos(c[0], c[1]);
    if (Math.hypot(cx - P.pos.x, cz - P.pos.z) < 6) continue;
    if (!losClear(new THREE.Vector3(cx, 1.3, cz), t)) return [cx, cz];
  }
  return null;
}
function followPath(speed) {
  if (!BOT.path.length) return null;
  const wp = BOT.path[BOT.pathI];
  const dx = wp[0] - BOT.pos.x, dz = wp[1] - BOT.pos.z, d = Math.hypot(dx, dz);
  if (d < 0.45) { BOT.pathI++; if (BOT.pathI >= BOT.path.length) { BOT.path = []; return null; } return followPath(speed); }
  return [dx / d * speed, dz / d * speed];
}

/* ---------- cerebro ---------- */
function updateBot(dt) {
  if (!BOT.on) return;
  if (!BOT.alive) { animateBot(dt, 0); BOT.deadT -= dt; if (BOT.deadT <= 0 && !(G.duel && G.duel.over)) spawnBot(); return; }
  const d = BOT.diff, w = WEAPONS[BOT.wpn];
  BOT.percT -= dt; if (BOT.percT <= 0) { BOT.percT = 0.2; perceive(); }
  BOT.shootT -= dt; BOT.repathT -= dt; BOT.engageT += dt; BOT.flinch = Math.max(0, BOT.flinch - dt * 3);
  // recarga
  if (BOT.reloadT > 0) { BOT.reloadT -= dt; if (BOT.reloadT <= 0) { BOT.mag = w.mag; SFX.play('magIn', BOT.wpn, BOT.pos); } }
  else if (BOT.mag <= 0) { BOT.reloadT = w.reload * (w.perShell ? w.mag * 0.6 : 1.1); SFX.play('magOut', null, BOT.pos); }
  // se cura si nadie lo molesta un rato
  if (BOT.hp < 100 && G.time - BOT.lastHitT > 6 && !BOT.visible) BOT.hp = Math.min(100, BOT.hp + 9 * dt);

  let vx = 0, vz = 0, face = null, speed = d.speed;
  const dist = Math.hypot(P.pos.x - BOT.pos.x, P.pos.z - BOT.pos.z);
  if (BOT.state === 'combate') {
    if (BOT.visible) {
      face = P.pos;
      const maxR = BOT.wpn === 'escopeta' ? 16 : BOT.wpn === 'pistola' ? 40 : 90;
      // moverse de lado y acercarse o alejarse según el arma
      BOT.strafeT -= dt; if (BOT.strafeT <= 0) { BOT.strafeT = 0.6 + Math.random() * 1.4; BOT.strafe = Math.random() < 0.5 ? -1 : 1; BOT.crouch = d === BOT_DIFF.facil ? 0 : Math.random() < 0.25 ? 1 : 0; }
      const fx = (P.pos.x - BOT.pos.x) / (dist || 1), fz = (P.pos.z - BOT.pos.z) / (dist || 1);
      let adv = dist > maxR * 0.8 ? 1 : dist < (BOT.wpn === 'escopeta' ? 3 : 7) ? -0.7 : 0;
      const sp = BOT.crouch ? 1.4 : speed * 0.55;
      vx = (-fz * BOT.strafe + fx * adv) * sp; vz = (fx * BOT.strafe + fz * adv) * sp;
      const [ni, nj] = navCell(BOT.pos.x + vx * 0.4, BOT.pos.z + vz * 0.4);
      if (!navOk(ni, nj)) { BOT.strafe *= -1; vx *= -0.5; vz *= -0.5; }
      // disparar si ya te reconoció, te tiene en la mira y está a distancia
      const want = Math.atan2(-(P.pos.x - BOT.pos.x), -(P.pos.z - BOT.pos.z));
      const aimed = Math.abs(Math.atan2(Math.sin(want - BOT.yaw), Math.cos(want - BOT.yaw))) < 0.12;
      if (BOT.seeT >= d.react && aimed && BOT.reloadT <= 0 && BOT.mag > 0 && BOT.shootT <= 0 && dist < maxR) {
        botShoot();
        BOT.burstN++;
        const rate = BOT.wpn === 'pistola' ? 0.42 : BOT.wpn === 'escopeta' ? w.rate * 1.25 : w.rate * 1.15;
        if (BOT.burstN >= d.burst[0] + Math.random() * (d.burst[1] - d.burst[0])) { BOT.burstN = 0; BOT.shootT = d.pause[0] + Math.random() * (d.pause[1] - d.pause[0]); }
        else BOT.shootT = rate;
      }
      if (BOT.hp < 40 && d.cover && Math.random() < dt * 1.5) { const c = pickCover(); if (c) { BOT.cover = c; BOT.state = 'cubrirse'; BOT.hideT = 0; botGoTo(c[0], c[1]); BOT.crouch = 0; } }
      if (BOT.mag <= 0 && d.cover && Math.random() < dt * 2) { const c = pickCover(); if (c) { BOT.cover = c; BOT.state = 'cubrirse'; BOT.hideT = 0; botGoTo(c[0], c[1]); } }
    } else {
      BOT.crouch = 0;
      if (G.time - BOT.lastSeenT > 1.2) { BOT.state = 'buscar'; BOT.path = []; BOT.searchSet = false; }
      else face = BOT.lastSeen;
    }
  } else if (BOT.state === 'cubrirse') {
    const v = followPath(speed * 1.1); if (v) { vx = v[0]; vz = v[1]; }
    else { BOT.hideT += dt; BOT.crouch = 1; if (BOT.hp < 100) BOT.hp = Math.min(100, BOT.hp + 14 * dt); face = BOT.lastSeen; }
    if (BOT.visible && BOT.seeT >= d.react && BOT.reloadT <= 0 && !v) { BOT.state = 'combate'; }
    if (BOT.hideT > 6 || (BOT.hp > 80 && BOT.reloadT <= 0 && BOT.hideT > 1.5)) { BOT.state = 'buscar'; BOT.path = []; BOT.crouch = 0; BOT.searchSet = false; }
  } else if (BOT.state === 'buscar') {
    if (!BOT.searchSet) { BOT.searchSet = true; BOT.lookT = 0; botGoTo(BOT.lastSeen.x, BOT.lastSeen.z); }
    const v = followPath(speed); if (v) { vx = v[0]; vz = v[1]; }
    else { BOT.lookT += dt; BOT.yaw += dt * 1.6; if (BOT.lookT > 2.5) { BOT.lookT = 0; BOT.state = 'patrulla'; } }
    if (G.time - BOT.lastSeenT > 14) BOT.state = 'patrulla';
  } else {
    if (!BOT.path.length) pickPatrol();
    const v = followPath(speed * 0.85); if (v) { vx = v[0]; vz = v[1]; }
  }
  // recoger armas al pasar
  if (BOT.wpn !== 'rifle') for (const p of ITEMS.pickups) {
    if (p.t !== 'arma' || !p.active || p.w === 'francotirador' || (BOT.wpn === 'escopeta' && p.w !== 'rifle')) continue;
    if (Math.hypot(p.x - BOT.pos.x, p.z - BOT.pos.z) < 1.6) { setPickup(p, false); p.t2 = PICK_RESPAWN.arma; BOT.wpn = p.w; BOT.mag = WEAPONS[p.w].mag; BOT.reloadT = 0; showBotGun(); SFX.play('pickupGun', null, BOT.pos); if (BOT.state === 'patrulla') BOT.path = []; }
  }
  // integrar movimiento con choques
  BOT.vel.x += (vx - BOT.vel.x) * Math.min(1, dt * 10); BOT.vel.z += (vz - BOT.vel.z) * Math.min(1, dt * 10);
  BOT.pos.x += BOT.vel.x * dt; BOT.pos.z += BOT.vel.z * dt;
  for (const c of W.colliders) {
    if (!c.on || c.y1 <= BOT.pos.y + STEP || c.y0 > BOT.pos.y + 1.7) continue;
    const r = pushOut(BOT.pos.x, BOT.pos.z, 0.36, c); if (r) { BOT.pos.x += r[0]; BOT.pos.z += r[1]; }
  }
  { const dx = BOT.pos.x - P.pos.x, dz = BOT.pos.z - P.pos.z, dd = Math.hypot(dx, dz); if (P.alive && dd < 0.7 && dd > 1e-4 && Math.abs(P.pos.y - BOT.pos.y) < 1.5) { BOT.pos.x += dx / dd * (0.7 - dd); BOT.pos.z += dz / dd * (0.7 - dd); } }
  BOT.pos.x = clamp(BOT.pos.x, -BOUND.x + 0.4, BOUND.x - 0.4); BOT.pos.z = clamp(BOT.pos.z, -BOUND.z + 0.4, BOUND.z - 0.4);
  BOT.pos.y += (groundUnder(BOT.pos.x, BOT.pos.z, BOT.pos.y) - BOT.pos.y) * Math.min(1, dt * 12);
  // atascado: recalcular el camino
  BOT.stuckT += dt;
  if (BOT.stuckT > 1) { if (BOT.path.length && BOT.pos.distanceTo(BOT.lastPos) < 0.3) { BOT.path = []; BOT.repathT = 0; if (BOT.state === 'patrulla') pickPatrol(); } BOT.stuckT = 0; BOT.lastPos.copy(BOT.pos); }
  // girar hacia el objetivo o hacia donde camina
  let want = null;
  if (face) want = Math.atan2(-(face.x - BOT.pos.x), -(face.z - BOT.pos.z));
  else if (BOT.vel.x * BOT.vel.x + BOT.vel.z * BOT.vel.z > 0.3) want = Math.atan2(-BOT.vel.x, -BOT.vel.z);
  if (want !== null) { const df = Math.atan2(Math.sin(want - BOT.yaw), Math.cos(want - BOT.yaw)); BOT.yaw += clamp(df, -d.turn * dt, d.turn * dt); }
  // inclinar el tronco para apuntar arriba o abajo
  const tp = face ? Math.atan2((face === P.pos ? P.pos.y + 1.1 : 1.3) - (BOT.pos.y + 1.35), Math.hypot(face.x - BOT.pos.x, face.z - BOT.pos.z) || 1) : 0;
  BOT.pitch += (tp - BOT.pitch) * Math.min(1, dt * 8);
  // pasos (se oyen)
  const hs = Math.hypot(BOT.vel.x, BOT.vel.z);
  if (hs > 1.2) { BOT.stepT -= dt * hs; if (BOT.stepT <= 0) { BOT.stepT = 1.5; SFX.play('step', groundSurf(BOT.pos.x, BOT.pos.z), BOT.pos); } }
  animateBot(dt, hs);
}

function animateBot(dt, hs) {
  const g = BOT.g; g.position.copy(BOT.pos); g.rotation.y = BOT.yaw;
  if (!BOT.alive) {
    // cae de espaldas
    BOT.dieT = Math.min(1, BOT.dieT + dt * 2.2);
    const e = 1 - Math.pow(1 - BOT.dieT, 3);
    BOT.body.rotation.x = e * Math.PI / 2 * 0.98; BOT.body.position.y = -e * 0.05; BOT.body.position.z = e * 0.3;
    if (BOT.deadT < 0.6) g.visible = Math.floor(BOT.deadT * 12) % 2 === 0;
    return;
  }
  BOT.walk += dt * hs * 2.1;
  const sw = Math.sin(BOT.walk) * Math.min(1, hs / 3) * 0.6, cr = BOT.crouch;
  BOT.crouchV = (BOT.crouchV || 0) + (cr - (BOT.crouchV || 0)) * Math.min(1, dt * 8);
  const c = BOT.crouchV;
  BOT.legs[0].rotation.x = sw - c * 1.1; BOT.legs[1].rotation.x = -sw - c * 0.3;
  BOT.knees[0].rotation.x = Math.max(0, -Math.sin(BOT.walk)) * 0.9 * Math.min(1, hs / 3) + c * 1.6;
  BOT.knees[1].rotation.x = Math.max(0, Math.sin(BOT.walk)) * 0.9 * Math.min(1, hs / 3) + c * 1.0;
  const drop = c * 0.4 + Math.abs(Math.cos(BOT.walk)) * 0.03 * Math.min(1, hs / 3);
  BOT.hips.position.y = 0.95 - drop; BOT.spine.position.y = 0.95 - drop;
  BOT.spine.rotation.x = BOT.pitch - BOT.flinch * 0.25;
  BOT.spine.rotation.y = Math.sin(BOT.walk) * 0.05;
}
