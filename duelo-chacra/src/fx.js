'use strict';
// Duelo en la Chacra: efectos. Partículas (polvo, astillas, chispas, fuego y humo), agujeros de bala,
// trazadoras, fogonazo en la boca del arma y casquillos que salen volando.

const FX = { sys: {}, decals: null, decalI: 0, tracers: [], shells: [], shellI: 0 };

const P_VERT = `attribute float size; attribute float alpha; attribute vec3 pcol; uniform float uH;
  varying float vA; varying vec3 vC;
  void main(){ vA = alpha; vC = pcol; vec4 mv = modelViewMatrix * vec4(position, 1.0);
    gl_PointSize = size * projectionMatrix[1][1] * uH * 0.5 / max(0.1, -mv.z); gl_Position = projectionMatrix * mv; }`;
const P_FRAG = `uniform sampler2D tex; varying float vA; varying vec3 vC;
  void main(){ vec4 t = texture2D(tex, gl_PointCoord); gl_FragColor = vec4(vC * t.rgb, t.a * vA); }`;

function particleSys(n, additive, tex) {
  const g = new THREE.BufferGeometry();
  const S = { n, i: 0, pos: new Float32Array(n * 3), vel: new Float32Array(n * 3), life: new Float32Array(n), max: new Float32Array(n).fill(1),
    s0: new Float32Array(n), s1: new Float32Array(n), a0: new Float32Array(n), col: new Float32Array(n * 3), grav: new Float32Array(n), drag: new Float32Array(n),
    size: new Float32Array(n), alpha: new Float32Array(n) };
  g.setAttribute('position', new THREE.BufferAttribute(S.pos, 3));
  g.setAttribute('size', new THREE.BufferAttribute(S.size, 1));
  g.setAttribute('alpha', new THREE.BufferAttribute(S.alpha, 1));
  g.setAttribute('pcol', new THREE.BufferAttribute(S.col, 3));
  S.mat = new THREE.ShaderMaterial({ uniforms: { tex: { value: tex }, uH: { value: 800 } }, vertexShader: P_VERT, fragmentShader: P_FRAG,
    transparent: true, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending });
  S.pts = new THREE.Points(g, S.mat); S.pts.frustumCulled = false; S.pts.renderOrder = 5;
  W.scene.add(S.pts);
  return S;
}
function emit(S, x, y, z, vx, vy, vz, life, s0, s1, a, r, gr, b, grav = 0, drag = 1) {
  const i = S.i; S.i = (S.i + 1) % S.n;
  S.pos.set([x, y, z], i * 3); S.vel.set([vx, vy, vz], i * 3); S.col.set([r, gr, b], i * 3);
  S.life[i] = life; S.max[i] = life; S.s0[i] = s0; S.s1[i] = s1; S.a0[i] = a; S.grav[i] = grav; S.drag[i] = drag;
}
function updateSys(S, dt) {
  for (let i = 0; i < S.n; i++) {
    if (S.life[i] <= 0) { S.alpha[i] = 0; S.size[i] = 0; continue; }
    S.life[i] -= dt;
    const k = i * 3, t = 1 - Math.max(0, S.life[i]) / S.max[i], dr = Math.pow(S.drag[i], dt);
    S.vel[k] *= dr; S.vel[k + 2] *= dr; S.vel[k + 1] = S.vel[k + 1] * dr - S.grav[i] * dt;
    S.pos[k] += S.vel[k] * dt; S.pos[k + 1] += S.vel[k + 1] * dt; S.pos[k + 2] += S.vel[k + 2] * dt;
    S.size[i] = S.s0[i] + (S.s1[i] - S.s0[i]) * t;
    S.alpha[i] = S.a0[i] * (t < 0.1 ? t / 0.1 : 1 - (t - 0.1) / 0.9);
  }
  const a = S.pts.geometry.attributes; a.position.needsUpdate = a.size.needsUpdate = a.alpha.needsUpdate = a.pcol.needsUpdate = true;
}

function initFX() {
  const soft = canvasTex(64, 64, (x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.4, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); });
  const smoke = canvasTex(64, 64, (x, w) => { const R = rng(4); for (let i = 0; i < 14; i++) { const cx = w / 2 + (R() - 0.5) * 22, cy = w / 2 + (R() - 0.5) * 22, r = 8 + R() * 14; const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, 'rgba(255,255,255,.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); } });
  const chip = canvasTex(16, 16, (x, w) => { x.fillStyle = '#fff'; x.fillRect(4, 6, 8, 4); });
  FX.sys.dust = particleSys(260, false, smoke);
  FX.sys.chips = particleSys(160, false, chip);
  FX.sys.sparks = particleSys(160, true, soft);
  FX.sys.fire = particleSys(120, true, smoke);
  // agujeros de bala
  const hole = canvasTex(64, 64, (x, w) => {
    const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
    g.addColorStop(0, 'rgba(10,8,6,1)'); g.addColorStop(0.22, 'rgba(25,20,15,.95)'); g.addColorStop(0.35, 'rgba(60,50,40,.55)'); g.addColorStop(1, 'rgba(60,50,40,0)');
    x.fillStyle = g; x.fillRect(0, 0, w, w);
    x.strokeStyle = 'rgba(20,15,10,.5)'; x.lineWidth = 1; const R = rng(8);
    for (let i = 0; i < 7; i++) { const a = R() * 6.28; x.beginPath(); x.moveTo(w / 2, w / 2); x.lineTo(w / 2 + Math.cos(a) * (10 + R() * 14), w / 2 + Math.sin(a) * (10 + R() * 14)); x.stroke(); }
  });
  const dm = new THREE.MeshStandardMaterial({ map: hole, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, roughness: 1 });
  FX.decals = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.12, 0.12), dm, 140);
  FX.decals.count = 0; FX.decals.frustumCulled = false; FX.decals.receiveShadow = true;
  W.scene.add(FX.decals);
  // trazadoras
  const tm = new THREE.MeshBasicMaterial({ color: 0xffd9a0, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false });
  for (let i = 0; i < 10; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.025, 0.025, 1), tm.clone()); m.visible = false; W.scene.add(m); FX.tracers.push({ m, t: 0 }); }
  // fogonazo (en la escena del arma)
  const fl = canvasTex(128, 128, (x, w) => {
    const c = w / 2; const g = x.createRadialGradient(c, c, 0, c, c, c); g.addColorStop(0, 'rgba(255,250,220,1)'); g.addColorStop(0.25, 'rgba(255,200,90,.9)'); g.addColorStop(0.6, 'rgba(255,120,30,.35)'); g.addColorStop(1, 'rgba(255,80,0,0)');
    x.fillStyle = g; x.fillRect(0, 0, w, w);
    x.fillStyle = 'rgba(255,230,160,.85)';
    for (let i = 0; i < 6; i++) { x.save(); x.translate(c, c); x.rotate(i / 6 * Math.PI * 2); x.beginPath(); x.moveTo(-5, 0); x.lineTo(0, -c * 0.95); x.lineTo(5, 0); x.fill(); x.restore(); }
  });
  FX.flashMat = new THREE.SpriteMaterial({ map: fl, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true });
  FX.flash = new THREE.Sprite(FX.flashMat); FX.flash.visible = false; FX.flash.renderOrder = 10;
  W.vmScene.add(FX.flash);
  // humo del cañón en primer plano y casquillos
  const brass = new THREE.MeshStandardMaterial({ color: 0xc89a3a, metalness: 0.9, roughness: 0.3 });
  const shellG = new THREE.CylinderGeometry(0.0045, 0.0045, 0.022, 6); shellG.rotateZ(Math.PI / 2);
  for (let i = 0; i < 8; i++) { const m = new THREE.Mesh(shellG, brass); m.visible = false; W.vmScene.add(m); FX.shells.push({ m, v: new THREE.Vector3(), r: new THREE.Vector3(), t: 0 }); }
}

const SURF_FX = {
  madera: { dust: [0.55, 0.42, 0.28], chips: [0.5, 0.35, 0.2], n: 7 },
  yeso: { dust: [0.88, 0.82, 0.74], chips: [0.85, 0.8, 0.72], n: 6 },
  tierra: { dust: [0.62, 0.5, 0.36], chips: [0.45, 0.35, 0.25], n: 4 },
  surco: { dust: [0.5, 0.38, 0.26], chips: [0.4, 0.3, 0.2], n: 4 },
  pasto: { dust: [0.55, 0.5, 0.36], chips: [0.35, 0.5, 0.2], n: 4 },
  paja: { dust: [0.85, 0.75, 0.45], chips: [0.9, 0.78, 0.4], n: 8 },
  piedra: { dust: [0.7, 0.68, 0.64], chips: [0.6, 0.58, 0.55], n: 5 },
  teja: { dust: [0.7, 0.4, 0.3], chips: [0.6, 0.3, 0.2], n: 5 },
  tela: { dust: [0.7, 0.65, 0.55], chips: [0.6, 0.5, 0.4], n: 3 },
  planta: { dust: [0.4, 0.55, 0.25], chips: [0.35, 0.55, 0.2], n: 5 },
  agua: { dust: [0.8, 0.85, 0.9], chips: [0.8, 0.85, 0.9], n: 8 },
  carne: { dust: [0.6, 0.1, 0.08], chips: [0.5, 0.08, 0.05], n: 5 },
  diana: { dust: [0.9, 0.85, 0.7], chips: [0.6, 0.45, 0.3], n: 6 },
};
const _mx = new THREE.Matrix4(), _qq = new THREE.Quaternion(), _up = new THREE.Vector3(0, 0, 1), _sc = new THREE.Vector3();
function impactFX(p, n, surf, decal = true) {
  const s = SURF_FX[surf] || SURF_FX.tierra;
  if (surf === 'metal') {
    for (let i = 0; i < 10; i++) emit(FX.sys.sparks, p.x, p.y, p.z, n.x * 3 + (Math.random() - 0.5) * 6, n.y * 3 + Math.random() * 4, n.z * 3 + (Math.random() - 0.5) * 6, 0.25 + Math.random() * 0.25, 0.04, 0.01, 1, 1, 0.75, 0.35, 9, 0.6);
    emit(FX.sys.dust, p.x, p.y, p.z, n.x, n.y, n.z, 0.5, 0.15, 0.5, 0.35, 0.6, 0.58, 0.55, 0, 0.3);
  } else {
    const d = s.dust;
    for (let i = 0; i < 3; i++) emit(FX.sys.dust, p.x, p.y, p.z, n.x * (1 + Math.random()) + (Math.random() - 0.5), n.y * (1 + Math.random()) + Math.random() * 0.6, n.z * (1 + Math.random()) + (Math.random() - 0.5), 0.6 + Math.random() * 0.6, 0.12, 0.7 + Math.random() * 0.4, 0.55, d[0], d[1], d[2], -0.3, 0.25);
    const c = s.chips;
    for (let i = 0; i < s.n; i++) emit(FX.sys.chips, p.x, p.y, p.z, n.x * 3 + (Math.random() - 0.5) * 3, n.y * 2 + Math.random() * 3, n.z * 3 + (Math.random() - 0.5) * 3, 0.5 + Math.random() * 0.4, 0.035, 0.03, 1, c[0], c[1], c[2], 12, 0.5);
  }
  if (decal && surf !== 'planta' && surf !== 'agua' && surf !== 'carne') addDecal(p, n, surf);
}
function addDecal(p, n, surf) {
  _qq.setFromUnitVectors(_up, n);
  const r = new THREE.Quaternion().setFromAxisAngle(n, Math.random() * 6.28); _qq.premultiply(r);
  const sz = surf === 'tierra' || surf === 'pasto' || surf === 'surco' ? 1.4 : 0.8 + Math.random() * 0.5;
  _mx.compose(new THREE.Vector3().copy(p).addScaledVector(n, 0.01), _qq, _sc.set(sz, sz, sz));
  const i = FX.decalI; FX.decalI = (FX.decalI + 1) % 140;
  FX.decals.setMatrixAt(i, _mx); FX.decals.count = Math.max(FX.decals.count, i + 1);
  FX.decals.instanceMatrix.needsUpdate = true;
}
function tracerFX(from, to) {
  const t = FX.tracers.find(q => q.t <= 0) || FX.tracers[0];
  const len = from.distanceTo(to);
  t.m.position.copy(from).lerp(to, 0.5); t.m.lookAt(to); t.m.scale.set(1, 1, len); t.m.visible = true; t.t = 0.06; t.m.material.opacity = 0.9;
}
function muzzleFX(vmMuzzle, worldPos, scale) {
  FX.flash.visible = true; FX.flash.t = 0.045;
  vmMuzzle.getWorldPosition(FX.flash.position);
  const s = 0.09 * scale * (0.8 + Math.random() * 0.4); FX.flash.scale.set(s, s, s);
  FX.flashMat.rotation = Math.random() * 6.28;
  W.vmFlash.position.copy(FX.flash.position); W.vmFlash.intensity = 3;
  W.flash.position.copy(worldPos); W.flash.intensity = 25 * scale;
  emit(FX.sys.dust, worldPos.x, worldPos.y, worldPos.z, (Math.random() - 0.5) * 0.3, 0.3, (Math.random() - 0.5) * 0.3, 0.6, 0.05, 0.35, 0.25, 0.85, 0.85, 0.85, -0.2, 0.4);
}
function shellFX(port, kind) {
  const s = FX.shells[FX.shellI]; FX.shellI = (FX.shellI + 1) % FX.shells.length;
  port.getWorldPosition(s.m.position);
  s.m.material.color.setHex(kind === 'escopeta' ? 0xb02a20 : 0xc89a3a);
  s.m.scale.setScalar(kind === 'escopeta' ? 2.2 : kind === 'francotirador' ? 1.6 : 1);
  s.v.set(0.9 + Math.random() * 0.5, 0.9 + Math.random() * 0.4, 0.15 + Math.random() * 0.2);
  s.r.set(Math.random() * 20, Math.random() * 20, Math.random() * 20);
  s.t = 0.55; s.m.visible = true;
}
function explosionFX(p) {
  for (let i = 0; i < 40; i++) { const a = Math.random() * 6.28, sp = 2 + Math.random() * 7; emit(FX.sys.fire, p.x, p.y + 0.5, p.z, Math.cos(a) * sp, 2 + Math.random() * 6, Math.sin(a) * sp, 0.4 + Math.random() * 0.5, 0.8, 2.8, 1, 1, 0.55 + Math.random() * 0.2, 0.2, -1, 0.2); }
  for (let i = 0; i < 30; i++) { const a = Math.random() * 6.28, sp = 1 + Math.random() * 3; emit(FX.sys.dust, p.x, p.y + 0.8, p.z, Math.cos(a) * sp, 1.5 + Math.random() * 3, Math.sin(a) * sp, 2 + Math.random() * 2, 1, 5, 0.6, 0.22, 0.2, 0.19, -0.4, 0.5); }
  for (let i = 0; i < 30; i++) emit(FX.sys.sparks, p.x, p.y + 0.5, p.z, (Math.random() - 0.5) * 16, Math.random() * 12, (Math.random() - 0.5) * 16, 0.6 + Math.random() * 0.6, 0.08, 0.02, 1, 1, 0.7, 0.3, 9, 0.7);
  for (let i = 0; i < 20; i++) emit(FX.sys.chips, p.x, p.y + 0.5, p.z, (Math.random() - 0.5) * 12, 3 + Math.random() * 8, (Math.random() - 0.5) * 12, 1.2, 0.08, 0.06, 1, 0.25, 0.2, 0.18, 14, 0.8);
  W.boom.position.set(p.x, p.y + 1.5, p.z); W.boom.intensity = 900;
}
function updateFX(dt) {
  const uH = W.renderer.domElement.height;
  for (const k in FX.sys) { FX.sys[k].mat.uniforms.uH.value = uH; updateSys(FX.sys[k], dt); }
  for (const t of FX.tracers) if (t.t > 0) { t.t -= dt; t.m.material.opacity = Math.max(0, t.t / 0.06) * 0.9; if (t.t <= 0) t.m.visible = false; }
  if (FX.flash.visible) { FX.flash.t -= dt; if (FX.flash.t <= 0) FX.flash.visible = false; }
  W.flash.intensity *= Math.pow(0.0005, dt); W.vmFlash.intensity *= Math.pow(0.0005, dt); W.boom.intensity *= Math.pow(0.004, dt);
  for (const s of FX.shells) if (s.t > 0) {
    s.t -= dt; s.v.y -= 6 * dt;
    s.m.position.addScaledVector(s.v, dt * 0.7); s.m.rotation.x += s.r.x * dt; s.m.rotation.y += s.r.y * dt;
    if (s.t <= 0) s.m.visible = false;
  }
}
