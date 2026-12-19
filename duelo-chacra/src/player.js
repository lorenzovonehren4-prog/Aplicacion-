'use strict';
// Duelo en la Chacra: jugador. Caminar, correr, agacharse, saltar, subir escalones y la escalera del
// tanque, chocar con todo (cajas giradas incluidas), vida, vendas y botiquines, daño por caída.

const P = {
  pos: new THREE.Vector3(), vel: new THREE.Vector3(), yaw: 0, pitch: 0, r: 0.34, height: 1.78, eye: 1.66, eyeY: 1.66, camY: 0,
  onGround: true, crouch: false, sprinting: false, sprintBlock: 0, hspeed: 0, bob: 0, stepT: 0, climbing: false,
  hp: 100, alive: true, bandages: 0, medkits: 0, healing: null, hurtT: 0, deadT: 0, fallV: 0, lastDmgFrom: null,
};
const STEP = 0.46, GRAV = 16, JUMP = 5.4;

function spawnPlayer() {
  const h = W.houseA;
  P.pos.set(h.spawn[0], 0.06, h.spawn[1]); P.vel.set(0, 0, 0);
  P.yaw = -Math.PI / 2; P.pitch = 0; P.camY = P.pos.y + P.eye;
  P.hp = 100; P.alive = true; P.healing = null; P.crouch = false; P.onGround = true; P.climbing = false;
}

// Choque de un círculo (el jugador visto desde arriba) contra una caja girada
function pushOut(px, pz, r, c) {
  const dx = px - c.x, dz = pz - c.z;
  const lx = dx * c.c - dz * c.s, lz = dx * c.s + dz * c.c;
  const qx = clamp(lx, -c.hx, c.hx), qz = clamp(lz, -c.hz, c.hz);
  let ex = lx - qx, ez = lz - qz;
  const d2 = ex * ex + ez * ez;
  if (d2 >= r * r) return null;
  if (d2 > 1e-9) { const d = Math.sqrt(d2), k = (r - d) / d; ex *= k; ez *= k; }
  else { const ox = c.hx - Math.abs(lx), oz = c.hz - Math.abs(lz); if (ox < oz) { ex = (ox + r) * (lx < 0 ? -1 : 1); ez = 0; } else { ez = (oz + r) * (lz < 0 ? -1 : 1); ex = 0; } }
  return [ex * c.c + ez * c.s, -ex * c.s + ez * c.c];
}
function inside(px, pz, c, m) {
  const dx = px - c.x, dz = pz - c.z;
  return Math.abs(dx * c.c - dz * c.s) <= c.hx + m && Math.abs(dx * c.s + dz * c.c) <= c.hz + m;
}
// Altura del piso bajo el jugador (lo más alto que se puede pisar)
function groundUnder(px, pz, feet) {
  let g = 0;
  for (const c of W.colliders) {
    if (!c.on || c.thin || c.y1 > feet + STEP || c.y1 <= g) continue;
    if (inside(px, pz, c, P.r * 0.55)) g = c.y1;
  }
  return g;
}

function movePlayer(dt, inp) {
  if (!P.alive) { P.vel.set(0, 0, 0); return; }
  P.sprintBlock = Math.max(0, P.sprintBlock - dt);
  // agacharse
  const wantCrouch = inp.crouch;
  if (!wantCrouch && P.crouch) {
    // no levantarse si hay techo encima
    let blocked = false;
    for (const c of W.colliders) if (c.on && c.y0 > P.pos.y + 1.1 && c.y0 < P.pos.y + P.height + 0.05 && inside(P.pos.x, P.pos.z, c, P.r * 0.8)) { blocked = true; break; }
    if (!blocked) P.crouch = false;
  } else if (wantCrouch) P.crouch = true;
  const H = P.crouch ? 1.15 : P.height;
  P.eye = P.crouch ? 1.05 : 1.66;
  // dirección deseada
  let fx = 0, fz = 0;
  if (inp.f) fz -= 1; if (inp.b) fz += 1; if (inp.l) fx -= 1; if (inp.r) fx += 1;
  const len = Math.hypot(fx, fz);
  if (len) { fx /= len; fz /= len; }
  const sy = Math.sin(P.yaw), cy = Math.cos(P.yaw);
  const wx = fx * cy + fz * sy, wz = -fx * sy + fz * cy;
  P.sprinting = inp.sprint && inp.f && !inp.b && !P.crouch && !WS.ads && P.onGround && P.sprintBlock <= 0 && !P.healing && !(WS.reloading && false);
  let speed = P.crouch ? 2.2 : P.sprinting ? 6.6 : 4.3;
  if (WS.adsT > 0.5) speed = Math.min(speed, WEAPONS[WS.cur].scope ? 1.8 : 2.8);
  if (P.healing) speed = Math.min(speed, 2);
  const acc = P.onGround ? 14 : 3;
  const k = 1 - Math.exp(-acc * dt);
  P.vel.x += (wx * speed * (len ? 1 : 0) - P.vel.x) * k;
  P.vel.z += (wz * speed * (len ? 1 : 0) - P.vel.z) * k;
  // escalera del tanque
  P.climbing = false;
  for (const L of W.ladders) {
    // la escalera mira al norte: W sube, S baja; arriba, W te pasa a la plataforma
    if (inside(P.pos.x, P.pos.z, L, P.r * 0.6) && P.pos.y < L.y1 - 0.02 && (inp.f || P.pos.y > 0.15)) {
      P.climbing = true;
      P.vel.y = inp.f ? 3.2 : inp.b ? -3.2 : 0;
      P.vel.x *= 0.2; P.vel.z *= 0.2;
      if (inp.f && P.pos.y > L.y1 - 0.6) P.vel.z = 2.5;
      if (inp.jump && P.pos.y > 0.3) { P.climbing = false; P.vel.y = 2; P.vel.z = -3; }
    }
  }
  // movimiento horizontal con choques
  let nx = P.pos.x + P.vel.x * dt, nz = P.pos.z + P.vel.z * dt;
  const feet = P.pos.y, head = feet + H;
  for (let it = 0; it < 3; it++) {
    for (const c of W.colliders) {
      if (!c.on || c.y0 >= head - 0.05 || c.y1 <= feet + (c.thin ? 0.05 : STEP)) continue;
      const p = pushOut(nx, nz, P.r, c);
      if (p) { nx += p[0]; nz += p[1]; }
    }
  }
  P.hspeed = Math.hypot(nx - P.pos.x, nz - P.pos.z) / Math.max(dt, 1e-4);
  P.pos.x = nx; P.pos.z = nz;
  // vertical: gravedad, piso, techo
  if (!P.climbing) P.vel.y -= GRAV * dt;
  if (inp.jump && P.onGround && !P.crouch && !P.climbing) { P.vel.y = JUMP; P.onGround = false; SFX.play('jump'); }
  const g = groundUnder(P.pos.x, P.pos.z, P.pos.y);
  let ny = P.pos.y + P.vel.y * dt;
  if (P.vel.y > 0) {
    for (const c of W.colliders) if (c.on && !c.thin && c.y0 >= P.pos.y + H - 0.2 && c.y0 < ny + H && inside(P.pos.x, P.pos.z, c, P.r * 0.5)) { ny = c.y0 - H; P.vel.y = 0; break; }
  }
  if (ny <= g + 0.001 || (P.onGround && P.vel.y <= 0 && ny - g < 0.3 && !P.climbing)) {
    if (!P.onGround && !P.climbing) {
      const v = -P.vel.y;
      if (v > 11.5) damagePlayer(Math.round((v - 11.5) * 11), 'caída');
      if (v > 3) SFX.play('land');
    }
    ny = g; P.vel.y = 0; P.onGround = true;
  } else P.onGround = false;
  if (P.climbing) P.onGround = false;
  P.pos.y = ny;
  // cámara: suaviza escalones y el agacharse
  const eyeTarget = P.pos.y + P.eye;
  P.camY += (eyeTarget - P.camY) * Math.min(1, dt * (Math.abs(eyeTarget - P.camY) > 0.6 ? 30 : 14));
  // balanceo y pasos
  if (P.onGround && P.hspeed > 0.5) {
    P.bob += dt * P.hspeed * 1.9;
    P.stepT -= dt * P.hspeed;
    if (P.stepT <= 0) { P.stepT = P.sprinting ? 2.6 : 2.2; SFX.play('step', floorSurf()); }
  }
  if (P.climbing) { P.stepT -= dt * 3; if (P.stepT <= 0) { P.stepT = 1.2; SFX.play('step', 'metal'); } }
}
function floorSurf() {
  if (P.pos.y > 2.5 && P.pos.y < 3.2) return 'madera';
  if (P.pos.y > 5.5) return 'madera';
  if (Math.abs(P.pos.x + 27) < 4.8 && Math.abs(P.pos.z + 1) < 5.8) return 'madera';
  if (Math.abs(P.pos.x - 28) < 5.3 && Math.abs(P.pos.z + 1) < 5.8) return 'madera';
  if (P.pos.y > 0.3) return 'madera';
  return groundSurf(P.pos.x, P.pos.z);
}

function damagePlayer(n, from, pos) {
  if (!P.alive || n <= 0) return;
  P.hp = Math.max(0, P.hp - n); P.hurtT = 1; P.lastDmgFrom = from;
  if (P.healing) { P.healing = null; G.hint('Curación cancelada', 'warn'); }
  SFX.play('hurt');
  G.damageFlash(n, pos);
  if (P.hp <= 0) killPlayer(from);
}
function killPlayer(from) {
  P.alive = false; P.deadT = 3.5; WS.ads = false;
  G.stats.deaths++;
  G.onDeath(from);
}
// Q = vendas (+20 en 2 s), H = botiquín (+60 en 4 s). Moverse se puede, disparar cancela.
function startHeal(kind) {
  if (!P.alive || P.healing) return;
  if (P.hp >= 100) { G.hint('Tu vida ya está completa', 'info'); return; }
  if (kind === 'venda' && P.bandages <= 0) { G.hint('No tienes vendas: búscalas en el mapa', 'warn'); return; }
  if (kind === 'botiquin' && P.medkits <= 0) { G.hint('No tienes botiquines: hay en las casas y el corral', 'warn'); return; }
  P.healing = { kind, t: 0, dur: kind === 'venda' ? 2 : 4, amount: kind === 'venda' ? 20 : 60 };
  WS.reloading = false;
  SFX.play('bandage');
}
function updateHeal(dt, inp) {
  if (P.hurtT > 0) P.hurtT -= dt;
  if (!P.healing) return;
  if (inp.fire) { P.healing = null; G.hint('Curación cancelada', 'warn'); return; }
  P.healing.t += dt;
  if (P.healing.t >= P.healing.dur) {
    const h = P.healing; P.healing = null;
    if (h.kind === 'venda') P.bandages--; else P.medkits--;
    P.hp = Math.min(100, P.hp + h.amount);
    SFX.play('heal');
    G.hint('+' + h.amount + ' de vida', 'ok');
  }
}
