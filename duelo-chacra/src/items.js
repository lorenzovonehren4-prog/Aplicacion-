'use strict';
// Duelo en la Chacra: objetos del mapa. Cajas de armas, cajas de balas, botiquines y vendas
// (se recogen con E y vuelven a aparecer al rato), dianas de práctica y barriles explosivos.

const ITEMS = { pickups: [], targets: [], barrels: [], hitList: [], glow: null, near: null };

const PICK_DEFS = [
  { t: 'arma', w: 'rifle', x: 12, y: 0, z: -21.6, rot: 0.2 },
  { t: 'arma', w: 'escopeta', x: 0.6, y: 0, z: -3.4, rot: 0.08 },
  { t: 'arma', w: 'francotirador', x: 20.2, y: 6, z: 21.4, rot: 1.57 },
  { t: 'balas', x: -30, y: 0.06, z: 2.5 }, { t: 'balas', x: 31, y: 0.06, z: -4 }, { t: 'balas', x: 6.5, y: 0, z: 7.8 },
  { t: 'balas', x: -9, y: 0, z: -18.7 }, { t: 'balas', x: -13, y: 0, z: 21 }, { t: 'balas', x: 14.5, y: 0, z: 22.5 }, { t: 'balas', x: 24.8, y: 0, z: 19 },
  { t: 'botiquin', x: -24, y: 3, z: 3 }, { t: 'botiquin', x: 26, y: 3, z: -5 }, { t: 'botiquin', x: 8, y: 0, z: 26.5 },
  { t: 'vendas', x: -6.5, y: 0, z: 3.5 }, { t: 'vendas', x: -2, y: 0, z: -24.5 }, { t: 'vendas', x: -18, y: 0, z: 25.4 },
  { t: 'vendas', x: -34, y: 0, z: 4.5 }, { t: 'vendas', x: 35.5, y: 0, z: -5 },
];
const PICK_RESPAWN = { arma: 30, balas: 22, botiquin: 40, vendas: 25 };
const TARGET_DEFS = [
  { x: 2.5, y: 0, z: -11.5, fx: -20, fz: -1 }, { x: -3.5, y: 0, z: 11, fx: -20, fz: 0 }, { x: 12, y: 0, z: -25, fx: 12, fz: -15 },
  { x: 16, y: 0, z: 21.5, fx: 0, fz: 10 }, { x: 24.2, y: 3, z: -2.5, fx: 0, fz: -1 }, { x: 36, y: 0, z: -12, fx: 20, fz: -4 }, { x: -1, y: 0, z: 22.5, fx: -20, fz: 0 },
];
const BARREL_DEFS = [[6.8, -5.5], [-6, 19.5], [18, -19.6], [13.5, 4.5]];

function itemMats() {
  const M = W.M;
  if (M.ammoCan) return;
  M.ammoCan = new THREE.MeshStandardMaterial({ color: 0x4b5236, metalness: 0.55, roughness: 0.5 });
  M.ammoLabel = new THREE.MeshStandardMaterial({ map: canvasTex(128, 48, (x, w, h) => { x.fillStyle = '#4b5236'; x.fillRect(0, 0, w, h); x.fillStyle = '#e8c24a'; x.fillRect(0, 6, w, 36); x.fillStyle = '#1b1b14'; x.font = 'bold 26px sans-serif'; x.textAlign = 'center'; x.fillText('BALAS', w / 2, 34); }), metalness: 0.4, roughness: 0.6 });
  M.medkit = new THREE.MeshStandardMaterial({ map: canvasTex(128, 128, (x, w, h) => { x.fillStyle = '#f2f0ea'; x.fillRect(0, 0, w, h); x.fillStyle = '#d4231c'; x.fillRect(w * 0.4, h * 0.15, w * 0.2, h * 0.7); x.fillRect(w * 0.15, h * 0.4, w * 0.7, h * 0.2); x.strokeStyle = '#bbb'; x.lineWidth = 4; x.strokeRect(2, 2, w - 4, h - 4); }), roughness: 0.5 });
  M.bandage = new THREE.MeshStandardMaterial({ color: 0xf4efe2, roughness: 0.95 });
  M.milCrate = texMat('milCrate', 'tablas', { surf: 'madera', color: 0x7d8a5a });
  M.beam = new THREE.MeshBasicMaterial({ color: 0xffd36a, transparent: true, opacity: 0.12, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  M.flam = new THREE.MeshStandardMaterial({ map: canvasTex(256, 128, (x, w, h) => {
    x.fillStyle = '#b3261c'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#e8c24a'; x.fillRect(0, h * 0.36, w, h * 0.3);
    for (let k = 0; k < 2; k++) { const cx = w * (0.25 + k * 0.5), cy = h * 0.51; x.fillStyle = '#1b1b14'; x.beginPath(); x.moveTo(cx, cy - 14); x.quadraticCurveTo(cx + 12, cy, cx + 6, cy + 13); x.lineTo(cx - 6, cy + 13); x.quadraticCurveTo(cx - 12, cy, cx, cy - 14); x.fill(); }
    x.fillStyle = '#1b1b14'; x.font = 'bold 15px sans-serif'; x.textAlign = 'center'; x.fillText('INFLAMABLE', w * 0.5, h * 0.56);
    for (let i = 0; i < 300; i++) { x.fillStyle = `rgba(60,30,10,${Math.random() * 0.3})`; x.fillRect(Math.random() * w, Math.random() * h, 2, 2); }
  }), metalness: 0.45, roughness: 0.5 });
  M.target = new THREE.MeshStandardMaterial({ map: canvasTex(256, 512, (x, w, h) => {
    x.fillStyle = '#e8dcc0'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#2b2b2b'; x.globalAlpha = 0.9; x.fillRect(w * 0.06, h * 0.03, w * 0.88, h * 0.94); x.globalAlpha = 1;
    x.strokeStyle = '#e8dcc0'; x.lineWidth = 3;
    [0.34, 0.25, 0.16, 0.07].forEach(r => { x.beginPath(); x.ellipse(w / 2, h * 0.38, w * r, w * r * 1.15, 0, 0, 7); x.stroke(); });
    x.fillStyle = '#e8dcc0'; x.font = 'bold 22px sans-serif'; x.textAlign = 'center'; x.fillText('10', w / 2, h * 0.385);
  }), roughness: 0.9, side: THREE.DoubleSide });
  M.targetHead = new THREE.MeshStandardMaterial({ map: canvasTex(128, 128, (x, w, h) => { x.fillStyle = '#2b2b2b'; x.fillRect(0, 0, w, h); x.strokeStyle = '#d33'; x.lineWidth = 6; x.beginPath(); x.moveTo(30, 30); x.lineTo(98, 98); x.moveTo(98, 30); x.lineTo(30, 98); x.stroke(); }), roughness: 0.9, side: THREE.DoubleSide });
}

function pickupMesh(d) {
  const g = new THREE.Group(), M = W.M;
  const add = (geo, m, x, y, z, rx = 0, ry = 0, rz = 0) => { const me = new THREE.Mesh(geo, m); me.position.set(x, y, z); me.rotation.set(rx, ry, rz); me.castShadow = true; me.receiveShadow = true; g.add(me); return me; };
  if (d.t === 'arma') {
    add(boxGeo(1.15, 0.34, 0.5, 0.6), M.milCrate, 0, 0.17, 0);
    add(boxGeo(1.15, 0.05, 0.5, 0.6), M.milCrate, 0, 0.5, -0.4, -1.15);
    add(boxGeo(1.17, 0.04, 0.06), M.gun, 0, 0.12, 0.25); add(boxGeo(1.17, 0.04, 0.06), M.gun, 0, 0.12, -0.25);
    const gun = buildGun(d.w); gun.g.scale.setScalar(1.25); gun.g.position.set(0, 0.42, 0); gun.g.rotation.set(0, -Math.PI / 2, 0); g.add(gun.g);
    d.gun = gun.g;
    const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.45, 2.2, 16, 1, true), M.beam); beam.position.y = 1.3; g.add(beam); d.beam = beam;
    addCol(d.x, d.z, 0.58, 0.25, d.rot || 0, d.y, d.y + 0.34);
  } else if (d.t === 'balas') {
    [[-0.17, 0, 0.1], [0.17, 0, -0.06]].forEach(([x, y, z], i) => {
      add(boxGeo(0.3, 0.19, 0.16), M.ammoCan, x, 0.095, z, 0, i * 0.4);
      add(new THREE.PlaneGeometry(0.28, 0.1), M.ammoLabel, x + Math.sin(i * 0.4) * 0.081, 0.1, z + Math.cos(i * 0.4) * 0.081, 0, i * 0.4);
      add(boxGeo(0.12, 0.015, 0.03), M.gun, x, 0.2, z, 0, i * 0.4);
    });
  } else if (d.t === 'botiquin') {
    add(boxGeo(0.4, 0.14, 0.3), M.medkit, 0, 0.07, 0);
    add(boxGeo(0.12, 0.02, 0.03), M.gun, 0, 0.15, 0);
  } else {
    add(new THREE.CylinderGeometry(0.05, 0.05, 0.1, 14), M.bandage, -0.06, 0.05, 0);
    add(new THREE.CylinderGeometry(0.05, 0.05, 0.1, 14), M.bandage, 0.06, 0.05, 0.03, 0, 0, Math.PI / 2 * 0);
    add(boxGeo(0.14, 0.03, 0.1), M.medkit, 0.02, 0.015, -0.1);
  }
  g.position.set(d.x, d.y, d.z); g.rotation.y = d.rot || 0;
  W.scene.add(g);
  return g;
}

function targetMesh(d) {
  const M = W.M, g = new THREE.Group();
  g.position.set(d.x, d.y, d.z); g.rotation.y = Math.atan2(d.fx - d.x, d.fz - d.z);
  // soporte de madera
  const post = (x) => { const m = new THREE.Mesh(boxGeo(0.06, 0.5, 0.06), W.M.darkWood); m.position.set(x, 0.25, 0); m.castShadow = true; g.add(m); };
  post(-0.24); post(0.24);
  const base = new THREE.Mesh(boxGeo(0.8, 0.06, 0.4), W.M.darkWood); base.position.y = 0.03; base.castShadow = true; g.add(base);
  const board = new THREE.Group(); board.position.y = 0.45; g.add(board);
  const s = new THREE.Shape();
  s.moveTo(-0.28, 0); s.lineTo(0.28, 0); s.lineTo(0.28, 0.95); s.quadraticCurveTo(0.28, 1.15, 0.12, 1.2); s.lineTo(0.08, 1.27); s.lineTo(-0.08, 1.27); s.lineTo(-0.12, 1.2); s.quadraticCurveTo(-0.28, 1.15, -0.28, 0.95); s.lineTo(-0.28, 0);
  const bg = new THREE.ShapeGeometry(s, 6);
  const uv = bg.attributes.uv, p = bg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / 0.6 + 0.5, p.getY(i) / 1.3);
  const body = new THREE.Mesh(bg, M.target); body.castShadow = true; board.add(body);
  const head = new THREE.Mesh(new THREE.CircleGeometry(0.13, 18), M.targetHead); head.position.y = 1.4; head.castShadow = true; board.add(head);
  const t = { d, g, board, body, head, hp: 100, down: false, t: 0, wob: 0, rot: 0 };
  body.userData = { kind: 'target', ref: t }; head.userData = { kind: 'target', ref: t, head: true };
  ITEMS.hitList.push(body, head);
  W.scene.add(g);
  return t;
}
function barrelMesh(x, z) {
  const g = new THREE.Group(); g.position.set(x, 0, z);
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.92, 18), W.M.flam); m.position.y = 0.46; m.castShadow = true; m.receiveShadow = true; g.add(m);
  [0.25, 0.66].forEach(y => { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.335, 0.335, 0.04, 18), W.M.chrome); r.position.y = y; g.add(r); });
  const lid = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.02, 18), W.M.gun); lid.position.y = 0.93; g.add(lid);
  W.scene.add(g);
  const b = { g, mesh: m, x, z, hp: 35, alive: true, t: 0, col: addCol(x, z, 0.3, 0.3, 0, 0, 0.94), fuse: 0 };
  m.userData = { kind: 'barrel', ref: b };
  ITEMS.hitList.push(m);
  return b;
}

function initItems() {
  itemMats();
  ITEMS.pickups = PICK_DEFS.map(d => { const o = Object.assign({}, d); o.mesh = pickupMesh(o); o.active = true; o.t2 = 0; return o; });
  ITEMS.targets = TARGET_DEFS.map(targetMesh);
  ITEMS.barrels = BARREL_DEFS.map(([x, z]) => barrelMesh(x, z));
  // brillo que marca el objeto que se puede recoger
  const glowT = canvasTex(64, 64, (x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, 'rgba(255,230,150,.9)'); g.addColorStop(1, 'rgba(255,200,80,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); });
  ITEMS.glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowT, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.6 }));
  ITEMS.glow.scale.setScalar(0.9); ITEMS.glow.visible = false; W.scene.add(ITEMS.glow);
}
function resetItems() {
  for (const p of ITEMS.pickups) setPickup(p, true);
  for (const t of ITEMS.targets) { t.hp = 100; t.down = false; t.rot = 0; t.board.rotation.x = 0; }
  for (const b of ITEMS.barrels) { b.alive = true; b.hp = 35; b.g.visible = true; b.col.on = true; b.fuse = 0; }
}
function setPickup(p, on) {
  p.active = on;
  if (p.t === 'arma') { p.gun.visible = on; p.beam.visible = on; }
  else p.mesh.visible = on;
}

const PICK_NAME = { balas: 'Caja de balas', botiquin: 'Botiquín', vendas: 'Vendas' };
function pickupLabel(p) { return p.t === 'arma' ? WEAPONS[p.w].name : PICK_NAME[p.t]; }
// El objeto que tienes delante (a menos de 2,3 m)
function findNearPickup(pos, dir) {
  let best = null, bs = 1e9;
  for (const p of ITEMS.pickups) {
    if (!p.active) continue;
    const dx = p.x - pos.x, dz = p.z - pos.z, dy = (p.y + 0.3) - (pos.y + 1.2), d = Math.hypot(dx, dz);
    if (d > 2.3 || Math.abs(dy) > 1.5) continue;
    const facing = d < 0.8 ? 1 : (dx * dir.x + dz * dir.z) / (d * Math.hypot(dir.x, dir.z) || 1);
    if (facing < 0.35) continue;
    const s = d - facing;
    if (s < bs) { bs = s; best = p; }
  }
  return best;
}
// Recoger con E. Devuelve un texto para avisar o null si no se pudo.
function takePickup(p) {
  let msg = null;
  if (p.t === 'arma') {
    const r = giveWeapon(p.w);
    if (r === 'arma') { msg = '🔫 ' + WEAPONS[p.w].name; SFX.play('pickupGun'); }
    else if (r === 'balas') { msg = '📦 +' + WEAPONS[p.w].box + ' balas de ' + WEAPONS[p.w].short.toLowerCase(); SFX.play('pickupAmmo'); }
    else return { fail: 'Ya tienes el ' + WEAPONS[p.w].short.toLowerCase() + ' y las balas al máximo' };
  } else if (p.t === 'balas') {
    const got = giveAmmo();
    if (!got.length) return { fail: 'Tus balas ya están al máximo' };
    msg = '📦 ' + got.join(' · '); SFX.play('pickupAmmo');
  } else if (p.t === 'botiquin') {
    if (P.medkits >= 2) return { fail: 'Ya llevas 2 botiquines (el máximo)' };
    P.medkits++; msg = '🩹 Botiquín (+60 de vida, tecla H)'; SFX.play('pickupMed');
  } else {
    if (P.bandages >= 5) return { fail: 'Ya llevas 5 vendas (el máximo)' };
    P.bandages = Math.min(5, P.bandages + 2); msg = '🩹 +2 vendas (+20 de vida, tecla Q)'; SFX.play('pickupMed');
  }
  setPickup(p, false); p.t2 = PICK_RESPAWN[p.t];
  return { msg };
}

function hitTarget(t, point, dmg, headMul) {
  if (t.down) return { kill: false };
  const local = t.board.worldToLocal(point.clone());
  const head = local.y > 1.27;
  t.hp -= dmg * (head ? headMul : 1);
  t.wob = 1;
  SFX.play(head ? 'headshot' : 'hitTarget');
  if (t.hp <= 0) { t.down = true; t.t = 3.5; G.stats.targets++; SFX.play('targetDown'); return { kill: true, head }; }
  return { kill: false, head };
}
function hitBarrel(b, dmg) {
  if (!b.alive) return;
  b.hp -= dmg;
  if (b.hp <= 0 && !b.fuse) b.fuse = 0.05;
}
function explodeBarrel(b) {
  b.alive = false; b.g.visible = false; b.col.on = false; b.t = 45;
  const p = new THREE.Vector3(b.x, 0.4, b.z);
  explosionFX(p); SFX.play('explosion', null, p);
  G.shake = Math.max(G.shake, 0.9 * Math.max(0, 1 - P.pos.distanceTo(p) / 30));
  // daño alrededor (radio 6 m)
  const dP = Math.hypot(P.pos.x - b.x, P.pos.z - b.z, (P.pos.y + 0.9) - 0.4);
  if (dP < 6) damagePlayer(Math.round(95 * Math.pow(1 - dP / 6, 1.1)), 'explosión', p);
  for (const t of ITEMS.targets) { const d = Math.hypot(t.d.x - b.x, t.d.z - b.z); if (d < 5 && !t.down) { t.hp = 0; t.down = true; t.t = 4; G.stats.targets++; } }
  for (const o of ITEMS.barrels) if (o.alive && o !== b && Math.hypot(o.x - b.x, o.z - b.z) < 4 && !o.fuse) o.fuse = 0.25 + Math.random() * 0.2;
  G.stats.barrels++;
}

function updateItems(dt) {
  for (const p of ITEMS.pickups) {
    if (!p.active) { p.t2 -= dt; if (p.t2 <= 0) { setPickup(p, true); } continue; }
    if (p.t === 'arma') { p.gun.position.y = 0.42 + Math.sin(G.time * 2 + p.x) * 0.015; p.beam.material.opacity = 0.05 + Math.sin(G.time * 2.5 + p.z) * 0.02; }
  }
  for (const t of ITEMS.targets) {
    if (t.down) { t.t -= dt; if (t.t <= 0) { t.down = false; t.hp = 100; SFX.play('targetUp', null, t.g.position); } }
    const goal = t.down ? -1.45 : 0;
    t.rot += (goal - t.rot) * Math.min(1, dt * (t.down ? 9 : 5));
    t.wob = Math.max(0, t.wob - dt * 3);
    t.board.rotation.x = t.rot + Math.sin(G.time * 30) * t.wob * 0.06;
  }
  for (const b of ITEMS.barrels) {
    if (b.fuse > 0) { b.fuse -= dt; if (b.fuse <= 0) { b.fuse = 0; explodeBarrel(b); } }
    if (!b.alive) { b.t -= dt; if (b.t <= 0 && Math.hypot(P.pos.x - b.x, P.pos.z - b.z) > 2) { b.alive = true; b.hp = 35; b.g.visible = true; b.col.on = true; } }
  }
}
