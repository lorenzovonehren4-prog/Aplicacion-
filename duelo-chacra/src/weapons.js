'use strict';
// Duelo en la Chacra: armas. Cuatro armas con su mira (alza y guión, punto rojo holográfico,
// mira de escopeta y mira telescópica 6x), retroceso, dispersión, caída del daño con la distancia,
// recarga automática al vaciar el cargador y animaciones del arma en primer plano.

const WEAPONS = {
  pistola: { name: 'Pistola 9 mm', short: 'Pistola', slot: 1, dmg: 28, head: 2.2, rate: 0.17, auto: false, mag: 12, reserveMax: 72, reload: 1.35, hip: 0.018, ads: 0.004, move: 0.025,
    recoil: 0.022, adsFov: 60, adsSpeed: 9, range: 90, fall: [20, 55, 0.55], pellets: 1, ammo: '9 mm', box: 24, start: 24, kick: 0.5, sightY: 0.052, adsZ: -0.3, hipPos: [0.14, -0.15, -0.34] },
  rifle: { name: 'Rifle de asalto', short: 'Rifle', slot: 2, dmg: 24, head: 2.2, rate: 0.092, auto: true, mag: 30, reserveMax: 180, reload: 2.1, hip: 0.024, ads: 0.0035, move: 0.03,
    recoil: 0.012, adsFov: 50, adsSpeed: 7, range: 160, fall: [35, 90, 0.6], pellets: 1, ammo: '5,56 mm', box: 60, start: 60, kick: 0.35, sightY: 0.064, adsZ: -0.21, hipPos: [0.13, -0.14, -0.3] },
  escopeta: { name: 'Escopeta de bombeo', short: 'Escopeta', slot: 3, dmg: 14, head: 1.5, rate: 0.9, auto: false, mag: 6, reserveMax: 36, reload: 0.5, perShell: true, hip: 0.07, ads: 0.05, move: 0.02,
    recoil: 0.06, adsFov: 62, adsSpeed: 7, range: 40, fall: [7, 24, 0.2], pellets: 9, ammo: 'cartuchos', box: 12, start: 12, kick: 1.2, sightY: 0.027, adsZ: -0.32, hipPos: [0.13, -0.14, -0.32] },
  francotirador: { name: 'Francotirador', short: 'Francotirador', slot: 4, dmg: 96, head: 2.5, rate: 1.35, auto: false, mag: 5, reserveMax: 30, reload: 2.7, hip: 0.08, ads: 0.0, move: 0.06,
    recoil: 0.07, adsFov: 11, adsSpeed: 4.5, range: 400, fall: [120, 400, 0.85], pellets: 1, ammo: '.308', box: 10, start: 10, kick: 1.5, sightY: 0.072, adsZ: -0.22, hipPos: [0.13, -0.14, -0.3], scope: true },
};
const WEAPON_ORDER = ['pistola', 'rifle', 'escopeta', 'francotirador'];

const WS = {
  cur: 'pistola', inv: {}, cool: 0, reloadT: 0, reloading: false, shellT: 0, autoT: 0, switchT: 0, next: null,
  adsT: 0, ads: false, bloom: 0, kick: 0, kickRot: 0, pump: 0, slide: 0, bolt: 0, models: {}, vm: null, breath: 4, holdBreath: false, triggerHeld: false, firedThisPress: false,
};

/* ---------- modelos ---------- */
function gunMats() {
  if (W.M.gun) return;
  W.M.gun = new THREE.MeshStandardMaterial({ color: 0x3a3d40, metalness: 0.55, roughness: 0.42, envMapIntensity: 1.3 });
  W.M.gunLight = new THREE.MeshStandardMaterial({ color: 0x5a5d60, metalness: 0.6, roughness: 0.35, envMapIntensity: 1.3 });
  W.M.poly = new THREE.MeshStandardMaterial({ color: 0x2b2c2e, metalness: 0.1, roughness: 0.6 });
  W.M.gunWood = texMat('gunWood', 'madera', { surf: 'madera', color: 0x8a5634, rough: 0.55 });
  W.M.olive = new THREE.MeshStandardMaterial({ color: 0x4a5236, metalness: 0.1, roughness: 0.7 });
  W.M.lens = new THREE.MeshStandardMaterial({ color: 0x0c1a2a, metalness: 0.9, roughness: 0.05, envMapIntensity: 1.6 });
  W.M.holoGlass = new THREE.MeshBasicMaterial({ color: 0x9fe0ff, transparent: true, opacity: 0.12, depthWrite: false });
  W.M.dot = new THREE.MeshBasicMaterial({ color: 0xff2a1a, toneMapped: false });
  W.M.sleeve = new THREE.MeshStandardMaterial({ color: 0x4d5238, roughness: 0.95 });
  W.M.glove = new THREE.MeshStandardMaterial({ color: 0x23211e, roughness: 0.8 });
}
function buildGun(id) {
  gunMats();
  const g = new THREE.Group(), M = W.M, R = { g, parts: {} };
  const put = (geo, m, x = 0, y = 0, z = 0, par = g) => { const me = new THREE.Mesh(geo, m); me.position.set(x, y, z); par.add(me); return me; };
  const b = (w, h, d, m, x, y, z, rx = 0, ry = 0, rz = 0, par = g) => { const me = put(new THREE.BoxGeometry(w, h, d), m, x, y, z, par); me.rotation.set(rx, ry, rz); return me; };
  // cilindro a lo largo del cañón (z); rF = radio adelante, rB = radio atrás
  const c = (rF, len, m, x, y, z, seg = 14, rB = rF, par = g) => { const geo = new THREE.CylinderGeometry(rB, rF, len, seg); geo.rotateX(Math.PI / 2); return put(geo, m, x, y, z, par); };
  // perfil lateral en [z, y] (z negativo = hacia la boca del cañón) extruido a lo ancho, con bordes redondeados
  const prof = (pts, w, m, o = {}) => {
    const v = ([z, y]) => new THREE.Vector2(-z, y);
    const s = new THREE.Shape(pts.map(v));
    (o.holes || []).forEach(h => s.holes.push(new THREE.Path(h.map(v))));
    const bev = o.bev ?? Math.min(0.0025, w * 0.18), d = Math.max(0.0005, w - bev * 2);
    const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev * 0.7, bevelSegments: 2, curveSegments: 6 });
    geo.translate(0, 0, -d / 2); geo.rotateY(Math.PI / 2);
    if (o.uv) { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * o.uv, uv.getY(i) * o.uv); }
    return put(geo, m, o.x || 0, 0, 0, o.par || g);
  };
  // rectángulo de esquinas redondeadas (z0 < z1, y0 < y1)
  const rr = (z0, z1, y0, y1, r) => {
    const out = [], cs = [[z1 - r, y0 + r, -Math.PI / 2], [z1 - r, y1 - r, 0], [z0 + r, y1 - r, Math.PI / 2], [z0 + r, y0 + r, Math.PI]];
    for (const [cz, cy, a0] of cs) for (let k = 0; k <= 3; k++) { const a = a0 + k / 3 * Math.PI / 2; out.push([cz + Math.cos(a) * r, cy + Math.sin(a) * r]); }
    return out;
  };
  const part = (name, x = 0, y = 0, z = 0) => { const p = new THREE.Group(); p.position.set(x, y, z); p.userData.p0 = p.position.clone(); g.add(p); R.parts[name] = p; return p; };
  const o = (x, y, z) => { const e = new THREE.Object3D(); e.position.set(x, y, z); g.add(e); return e; };
  const rail = (z0, z1, y, w = 0.024) => { // riel picatinny con dientes
    prof(rr(z0, z1, y - 0.006, y, 0.001), w, M.gun);
    for (let z = z0 + 0.006; z < z1 - 0.004; z += 0.01) b(w + 0.004, 0.0035, 0.005, M.gun, 0, y + 0.0015, z);
  };
  const guard = (z0, z1, yTop, depth) => prof([[z0, yTop], [z0 + 0.002, yTop - depth], [z1 - 0.004, yTop - depth], [z1, yTop], [z1 - 0.005, yTop], [z1 - 0.008, yTop - depth + 0.005], [z0 + 0.006, yTop - depth + 0.005], [z0 + 0.005, yTop]], 0.012, M.gun);
  const trigger = (z, y) => { const t = prof([[z - 0.003, y], [z + 0.003, y], [z + 0.002, y - 0.012], [z + 0.005, y - 0.019], [z + 0.001, y - 0.02], [z - 0.003, y - 0.012]], 0.006, M.gunLight, { bev: 0.001 }); return t; };

  if (id === 'pistola') {
    // corredera (se mueve al disparar)
    const sl = part('slide');
    prof([[0.038, 0.014], [0.038, 0.043], [0.033, 0.048], [-0.142, 0.048], [-0.152, 0.042], [-0.152, 0.014]], 0.03, M.gun, { par: sl });
    for (let i = 0; i < 6; i++) b(0.0315, 0.022, 0.0016, M.poly, 0, 0.031, 0.012 + i * 0.0042, 0, 0, 0, sl); // estrías
    b(0.003, 0.012, 0.042, M.poly, 0.0145, 0.039, -0.035, 0, 0, 0, sl); // ventana de expulsión
    b(0.006, 0.007, 0.008, M.gunLight, 0, 0.0515, -0.144, 0, 0, 0, sl); // mira delantera
    b(0.0065, 0.007, 0.008, M.gunLight, 0.0078, 0.0515, 0.028, 0, 0, 0, sl); b(0.0065, 0.007, 0.008, M.gunLight, -0.0078, 0.0515, 0.028, 0, 0, 0, sl);
    const dot = new THREE.Mesh(new THREE.CircleGeometry(0.0013, 8), new THREE.MeshBasicMaterial({ color: 0xe8ffe0, toneMapped: false })); dot.position.set(0, 0.0525, -0.1395); sl.add(dot);
    c(0.0066, 0.006, M.gunLight, 0, 0.032, -0.153, 12);
    // armazón con guardamonte y empuñadura
    prof([[0.044, 0.014], [-0.148, 0.014], [-0.148, 0.002], [-0.062, 0.0], [-0.058, -0.028], [-0.052, -0.034], [-0.006, -0.034], [0.002, -0.024], [0.02, -0.112], [0.026, -0.118], [0.058, -0.118], [0.063, -0.108], [0.05, -0.004], [0.052, 0.008]],
      0.028, M.poly, { holes: [[[-0.05, -0.004], [-0.009, -0.004], [-0.007, -0.026], [-0.012, -0.029], [-0.048, -0.029]]] });
    for (let i = 0; i < 4; i++) b(0.029, 0.003, 0.004, M.gun, 0, -0.045 - i * 0.017, 0.012 + i * 0.0035, 0.2); // texturado de la empuñadura
    for (let i = 0; i < 3; i++) b(0.026, 0.003, 0.006, M.gun, 0, -0.001, -0.13 + i * 0.013); // riel inferior
    trigger(-0.028, -0.006);
    b(0.003, 0.006, 0.018, M.gunLight, -0.0145, 0.012, -0.03); // retén de corredera
    const mg = part('mag');
    prof(rr(0.021, 0.064, -0.127, -0.117, 0.003), 0.031, M.poly, { par: mg });
  } else if (id === 'rifle') {
    // receptor superior e inferior
    prof([[0.1, -0.004], [0.1, 0.022], [0.09, 0.028], [-0.14, 0.028], [-0.14, -0.004]], 0.042, M.gun);
    prof([[0.1, -0.004], [-0.13, -0.004], [-0.13, -0.024], [-0.07, -0.026], [-0.068, -0.062], [-0.018, -0.062], [-0.016, -0.03], [0.04, -0.03], [0.1, -0.026]], 0.04, M.gunLight);
    rail(-0.43, 0.095, 0.036);
    b(0.034, 0.009, 0.026, M.gunLight, 0, 0.022, 0.108); // manija de carga
    b(0.003, 0.016, 0.05, M.gunLight, 0.0215, 0.01, -0.02); // tapa de expulsión
    const fa = c(0.0055, 0.022, M.gunLight, 0.023, 0.016, 0.06, 8); fa.rotation.y = 0.3;
    b(0.003, 0.008, 0.016, M.poly, -0.021, -0.01, -0.035); // retén del cargador
    b(0.004, 0.01, 0.012, M.poly, -0.021, -0.012, 0.035); // selector
    guard(-0.016, 0.044, -0.03, 0.026); trigger(0.01, -0.03);
    // empuñadura
    prof([[0.045, -0.028], [0.04, -0.042], [0.055, -0.12], [0.065, -0.127], [0.095, -0.125], [0.1, -0.113], [0.082, -0.03]], 0.032, M.poly);
    for (let i = 0; i < 4; i++) b(0.033, 0.002, 0.004, M.gun, 0, -0.05 - i * 0.017, 0.05 + i * 0.004, 0.24);
    // cargador curvo (sale al recargar)
    const mg = part('mag');
    prof([[-0.066, -0.03], [-0.02, -0.03], [-0.018, -0.08], [-0.012, -0.13], [-0.004, -0.18], [0.004, -0.2], [-0.002, -0.212], [-0.046, -0.214], [-0.054, -0.19], [-0.06, -0.14], [-0.066, -0.08]], 0.024, M.gun, { par: mg });
    for (let i = 0; i < 3; i++) b(0.025, 0.003, 0.04, M.poly, 0, -0.1 - i * 0.03, -0.042 + i * 0.009, -0.18, 0, 0, mg);
    // tubo y culata retráctil
    c(0.014, 0.2, M.gun, 0, 0.006, 0.2, 16);
    prof([[0.2, 0.027], [0.36, 0.027], [0.375, 0.018], [0.375, -0.075], [0.36, -0.082], [0.33, -0.072], [0.25, -0.02], [0.2, -0.016]], 0.04, M.poly,
      { holes: [[[0.268, -0.012], [0.33, -0.012], [0.345, -0.05], [0.33, -0.058]]] });
    prof(rr(0.372, 0.388, -0.082, 0.024, 0.004), 0.044, M.glove);
    // guardamanos octogonal con ranuras
    const hg = c(0.025, 0.29, M.poly, 0, 0.006, -0.285, 8); hg.rotation.z = Math.PI / 8;
    for (let i = 0; i < 4; i++) for (const s of [-1, 1]) b(0.004, 0.009, 0.034, M.gun, s * 0.0235, 0.002, -0.19 - i * 0.06);
    c(0.0085, 0.14, M.gun, 0, 0.006, -0.5, 12); // cañón
    b(0.022, 0.026, 0.018, M.gun, 0, 0.014, -0.465); // bloque de gases
    c(0.0115, 0.05, M.gun, 0, 0.006, -0.595, 10); // apagallamas
    for (let i = 0; i < 3; i++) b(0.025, 0.003, 0.022, M.poly, 0, 0.006 + (i - 1) * 0.007, -0.6);
    // mira holográfica: ventana con vidrio y punto rojo
    prof(rr(-0.065, 0.028, 0.036, 0.047, 0.003), 0.034, M.gun);
    prof(rr(-0.004, 0.028, 0.044, 0.052, 0.002), 0.03, M.poly);
    b(0.008, 0.004, 0.008, M.gunLight, 0.006, 0.0535, 0.012); b(0.008, 0.004, 0.008, M.gunLight, -0.006, 0.0535, 0.012);
    for (const s of [-1, 1]) prof([[-0.062, 0.046], [-0.002, 0.046], [-0.004, 0.084], [-0.012, 0.09], [-0.054, 0.09], [-0.062, 0.084]], 0.005, M.gun, { x: s * 0.0245, bev: 0.0012 });
    prof(rr(-0.062, -0.002, 0.086, 0.092, 0.002), 0.054, M.gun);
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.044, 0.04), M.holoGlass); gl.position.set(0, 0.066, -0.045); g.add(gl);
    const dot = new THREE.Mesh(new THREE.CircleGeometry(0.0011, 10), M.dot); dot.position.set(0, 0.064, -0.05); g.add(dot);
    R.muzzle = o(0, 0.006, -0.63); R.port = o(0.026, 0.0, 0.0);
  } else if (id === 'escopeta') {
    prof([[0.08, -0.04], [0.08, 0.012], [0.06, 0.022], [-0.13, 0.022], [-0.13, -0.03], [-0.1, -0.04]], 0.042, M.gun);
    b(0.003, 0.018, 0.06, M.poly, 0.0215, 0.002, -0.03); // ventana de expulsión
    b(0.003, 0.012, 0.05, M.gunLight, -0.0215, -0.025, 0.0); // compuerta de carga
    guard(-0.03, 0.035, -0.04, 0.024); trigger(0.0, -0.04);
    c(0.012, 0.5, M.gun, 0, 0.01, -0.38, 16); // cañón
    b(0.006, 0.005, 0.48, M.gun, 0, 0.024, -0.38); // banda ventilada
    for (let i = 0; i < 12; i++) b(0.004, 0.003, 0.012, M.poly, 0, 0.0205, -0.16 - i * 0.04);
    const bead = new THREE.Mesh(new THREE.SphereGeometry(0.0035, 10, 8), M.gunLight); bead.position.set(0, 0.0275, -0.6); g.add(bead);
    c(0.011, 0.41, M.gun, 0, -0.022, -0.335, 14); // tubo de cartuchos
    c(0.0125, 0.02, M.gunLight, 0, -0.022, -0.548, 14);
    b(0.012, 0.03, 0.012, M.gun, 0, -0.006, -0.52); // abrazadera
    // guardamanos de bombeo (se mueve)
    const pm = part('pump');
    prof(rr(-0.39, -0.22, -0.048, -0.001, 0.012), 0.052, M.gunWood, { par: pm, uv: 8 });
    for (let i = 0; i < 7; i++) for (const s of [-1, 1]) b(0.002, 0.03, 0.004, M.poly, s * 0.0262, -0.026, -0.37 + i * 0.022, 0, 0, 0, pm);
    // culata de madera con muñeca
    prof([[0.075, 0.016], [0.12, 0.01], [0.37, -0.008], [0.385, -0.01], [0.385, -0.135], [0.37, -0.14], [0.2, -0.075], [0.14, -0.064], [0.11, -0.085], [0.09, -0.088], [0.078, -0.06], [0.075, -0.04]], 0.04, M.gunWood, { uv: 8 });
    prof(rr(0.383, 0.403, -0.138, -0.008, 0.004), 0.044, M.glove);
    // cartuchos de repuesto en el costado
    const shM = W.M.shellRed || (W.M.shellRed = new THREE.MeshStandardMaterial({ color: 0xb02a1e, roughness: 0.5 })), brass = W.M.brassV || (W.M.brassV = new THREE.MeshStandardMaterial({ color: 0xc8a050, metalness: 0.9, roughness: 0.3 }));
    for (let i = 0; i < 4; i++) { const sh = put(new THREE.CylinderGeometry(0.0095, 0.0095, 0.05, 10), shM, -0.026, -0.012, -0.08 + i * 0.022); const bs = put(new THREE.CylinderGeometry(0.0098, 0.0098, 0.012, 10), brass, -0.026, -0.042, -0.08 + i * 0.022); }
    prof(rr(-0.095, 0.0, -0.035, 0.012, 0.003), 0.004, M.poly, { x: -0.0225, bev: 0.001 });
    R.muzzle = o(0, 0.01, -0.63); R.port = o(0.026, 0.005, -0.02);
  } else {
    // culata de chasis con apoyo para la mejilla
    prof([[-0.42, 0.0], [0.06, 0.0], [0.1, -0.02], [0.13, -0.022], [0.22, -0.012], [0.33, -0.004], [0.345, -0.01], [0.345, -0.12], [0.33, -0.126], [0.24, -0.092], [0.17, -0.074],
      [0.135, -0.074], [0.125, -0.13], [0.105, -0.137], [0.085, -0.133], [0.078, -0.062], [0.04, -0.056], [-0.38, -0.046], [-0.42, -0.032]], 0.05, M.olive);
    prof(rr(0.17, 0.3, -0.006, 0.024, 0.006), 0.044, M.olive);
    prof(rr(0.343, 0.362, -0.128, -0.002, 0.004), 0.054, M.glove);
    for (let i = 0; i < 4; i++) for (const s of [-1, 1]) b(0.002, 0.012, 0.05, M.poly, s * 0.026, -0.024, -0.36 + i * 0.07); // ranuras del guardamanos
    guard(0.03, 0.078, -0.056, 0.02); trigger(0.052, -0.056);
    c(0.017, 0.2, M.gun, 0, 0.012, 0.0, 16); // cajón de mecanismos
    c(0.012, 0.03, M.gunLight, 0, 0.012, 0.114, 12);
    c(0.009, 0.52, M.gun, 0, 0.012, -0.36, 14, 0.0125); // cañón cónico
    c(0.016, 0.065, M.gun, 0, 0.012, -0.65, 12); // freno de boca
    for (let i = 0; i < 3; i++) for (const s of [-1, 1]) b(0.004, 0.012, 0.008, M.poly, s * 0.0145, 0.012, -0.632 - i * 0.016);
    // cerrojo (se gira y se tira)
    const bo = part('bolt', 0.017, 0.012, 0.055);
    const bh = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.04, 8), M.gunLight); bh.rotation.z = Math.PI / 2; bh.position.x = 0.02; bo.add(bh);
    const bk = new THREE.Mesh(new THREE.SphereGeometry(0.009, 10, 8), M.gunLight); bk.position.x = 0.04; bo.add(bk);
    const mg = part('mag');
    prof(rr(-0.05, 0.02, -0.088, -0.045, 0.004), 0.032, M.gun, { par: mg });
    // bípode plegado
    for (const s of [-1, 1]) c(0.0035, 0.17, M.gun, s * 0.012, -0.052, -0.3, 8);
    b(0.034, 0.012, 0.02, M.gun, 0, -0.046, -0.39);
    // mira telescópica
    rail(-0.13, 0.09, 0.034, 0.022);
    c(0.0155, 0.27, M.gun, 0, 0.072, -0.035, 18);
    c(0.025, 0.04, M.gun, 0, 0.072, -0.19, 20, 0.0155);
    c(0.025, 0.04, M.gun, 0, 0.072, -0.23, 20);
    c(0.0165, 0.025, M.gun, 0, 0.072, 0.1125, 18, 0.0205);
    c(0.0205, 0.045, M.gun, 0, 0.072, 0.1475, 18);
    for (const z of [-0.09, 0.05]) { c(0.019, 0.014, M.gun, 0, 0.072, z, 18); b(0.014, 0.03, 0.014, M.gun, 0, 0.047, z); }
    const t1 = put(new THREE.CylinderGeometry(0.011, 0.011, 0.02, 16), M.gunLight, 0, 0.096, -0.035);
    const t2 = put(new THREE.CylinderGeometry(0.011, 0.011, 0.02, 16), M.gunLight, 0.024, 0.072, -0.035); t2.rotation.z = Math.PI / 2;
    const l1 = new THREE.Mesh(new THREE.CircleGeometry(0.023, 20), M.lens); l1.position.set(0, 0.072, -0.2505); l1.rotation.y = Math.PI; g.add(l1);
    const l2 = new THREE.Mesh(new THREE.CircleGeometry(0.019, 20), M.lens); l2.position.set(0, 0.072, 0.1705); g.add(l2);
    R.muzzle = o(0, 0.012, -0.69); R.port = o(0.03, 0.016, 0.03);
  }
  if (id === 'pistola') { R.muzzle = o(0, 0.032, -0.17); R.port = o(0.02, 0.04, -0.03); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = true; } });
  return R;
}
// Brazos con guantes y mangas para el arma en primer plano
function addArms(R, id) {
  const M = W.M, g = R.g;
  if (!M.finger) {
    M.finger = new THREE.CapsuleGeometry(0.0085, 0.032, 2, 6); M.finger.rotateZ(Math.PI / 2);
    M.palm = new THREE.BoxGeometry(0.05, 0.03, 0.075); M.thumb = new THREE.CapsuleGeometry(0.009, 0.03, 2, 6); M.thumb.rotateX(Math.PI / 2);
    M.sleeveDark = new THREE.MeshStandardMaterial({ color: 0x3e4230, roughness: 0.95 });
  }
  const arm = (x, y, z, rx, ry, len = 0.36, left = false) => {
    const a = new THREE.Group(); a.position.set(x, y, z); a.rotation.set(rx, ry, 0); g.add(a);
    const palm = new THREE.Mesh(M.palm, M.glove); palm.position.set(0, 0.005, 0.005); a.add(palm);
    for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(M.finger, M.glove); f.position.set(left ? 0.012 : -0.012, -0.014 + i * 0.0002, -0.03 + i * 0.017); f.rotation.y = (left ? -1 : 1) * 0.35; a.add(f); }
    const th = new THREE.Mesh(M.thumb, M.glove); th.position.set(left ? 0.024 : -0.024, 0.014, -0.022); th.rotation.y = (left ? 1 : -1) * 0.3; a.add(th);
    const wr = new THREE.CylinderGeometry(0.03, 0.033, 0.03, 12); wr.rotateX(Math.PI / 2); const cuff = new THREE.Mesh(wr, M.glove); cuff.position.z = 0.052; a.add(cuff);
    const fg = new THREE.CylinderGeometry(0.046, 0.036, len, 12); fg.rotateX(Math.PI / 2); const fore = new THREE.Mesh(fg, M.sleeve); fore.position.z = 0.06 + len / 2; a.add(fore);
    for (let i = 0; i < 2; i++) { const rg = new THREE.CylinderGeometry(0.043 + i * 0.004, 0.041 + i * 0.004, 0.012, 12); rg.rotateX(Math.PI / 2); const r = new THREE.Mesh(rg, M.sleeveDark); r.position.z = 0.09 + i * 0.12; a.add(r); }
    return a;
  };
  if (id === 'pistola') { arm(0.006, -0.055, 0.035, 0.55, 0.05); arm(-0.022, -0.065, 0.03, 0.6, -0.45, 0.36, true); }
  else if (id === 'rifle') { arm(0.005, -0.08, 0.1, 0.62, 0.08); arm(-0.03, -0.05, -0.26, 0.15, -0.55, 0.42, true); }
  else if (id === 'escopeta') { arm(0.005, -0.065, 0.08, 0.6, 0.08); R.leftArm = arm(-0.03, -0.055, -0.3, 0.12, -0.55, 0.42, true); R.leftArm.userData.z0 = -0.3; }
  else { arm(0.005, -0.075, 0.12, 0.62, 0.08); arm(-0.03, -0.06, -0.2, 0.15, -0.55, 0.42, true); }
}

function initWeapons() {
  gunMats();
  WS.vm = new THREE.Group(); W.vmCam.add(WS.vm);
  for (const id of WEAPON_ORDER) {
    const R = buildGun(id); addArms(R, id);
    R.g.visible = false; R.g.traverse(m => { if (m.isMesh) { m.castShadow = false; m.frustumCulled = false; } });
    WS.vm.add(R.g); WS.models[id] = R;
  }
  resetWeapons();
}
function resetWeapons() {
  WS.inv = {};
  for (const id of WEAPON_ORDER) WS.inv[id] = { owned: id === 'pistola', mag: id === 'pistola' ? WEAPONS[id].mag : 0, reserve: id === 'pistola' ? WEAPONS[id].start : 0 };
  WS.cur = 'pistola'; WS.reloading = false; WS.switchT = 0; WS.next = null; WS.cool = 0; WS.adsT = 0; WS.bloom = 0;
  showModel();
}
function showModel() { for (const id in WS.models) WS.models[id].g.visible = id === WS.cur; }
const curW = () => WEAPONS[WS.cur];
const curI = () => WS.inv[WS.cur];

function giveWeapon(id) {
  const inv = WS.inv[id], w = WEAPONS[id];
  if (inv.owned) { const add = Math.min(w.box, w.reserveMax - inv.reserve); if (add <= 0) return false; inv.reserve += add; return 'balas'; }
  inv.owned = true; inv.mag = w.mag; inv.reserve = Math.min(w.reserveMax, w.start);
  switchTo(id);
  return 'arma';
}
function giveAmmo() {
  const got = [];
  for (const id of WEAPON_ORDER) {
    const inv = WS.inv[id], w = WEAPONS[id];
    if (!inv.owned) continue;
    const add = Math.min(w.box, w.reserveMax - inv.reserve);
    if (add > 0) { inv.reserve += add; got.push('+' + add + ' ' + w.ammo); }
  }
  return got;
}
function switchTo(id) {
  if (!WS.inv[id] || !WS.inv[id].owned || (id === WS.cur && !WS.next)) return;
  if (WS.switchT > 0 && WS.next === id) return;
  WS.next = id; WS.switchT = 0.42; WS.reloading = false; WS.ads = false;
  SFX.play('switch');
}
function cycleWeapon(dir) {
  const owned = WEAPON_ORDER.filter(id => WS.inv[id].owned);
  if (owned.length < 2) return;
  const i = owned.indexOf(WS.next || WS.cur);
  switchTo(owned[(i + dir + owned.length) % owned.length]);
}
function startReload() {
  const w = curW(), inv = curI();
  if (WS.reloading || WS.switchT > 0 || inv.mag >= w.mag || inv.reserve <= 0) return false;
  WS.reloading = true; WS.reloadT = w.perShell ? 0.35 : w.reload; WS.shellT = 0;
  SFX.play(w.perShell ? 'shellIn0' : 'magOut', WS.cur);
  return true;
}
function finishReload() {
  const w = curW(), inv = curI();
  if (w.perShell) {
    if (inv.mag < w.mag && inv.reserve > 0) { inv.mag++; inv.reserve--; SFX.play('shellIn'); }
    if (inv.mag < w.mag && inv.reserve > 0) { WS.reloadT = w.reload; return; }
    WS.reloading = false; WS.pump = 1; SFX.play('pump'); return;
  }
  const need = w.mag - inv.mag, take = Math.min(need, inv.reserve);
  inv.mag += take; inv.reserve -= take; WS.reloading = false;
  SFX.play('magIn', WS.cur);
}
function canFire() { return WS.cool <= 0 && WS.switchT <= 0 && !P.healing && P.alive && !(WS.reloading && !curW().perShell); }

// Dispersión actual (radianes) para la mira y los disparos
function currentSpread() {
  const w = curW(), mv = Math.min(1, P.hspeed / 4.5);
  let s = lerp(w.hip, w.ads, WS.adsT) + w.move * mv * (1 - WS.adsT * 0.6) + WS.bloom;
  if (!P.onGround) s += 0.05;
  if (P.crouch) s *= 0.7;
  return s;
}

const _ray = new THREE.Raycaster(), _dir = new THREE.Vector3(), _o = new THREE.Vector3(), _mw = new THREE.Vector3(), _right = new THREE.Vector3(), _upv = new THREE.Vector3();
function fire() {
  const w = curW(), inv = curI();
  if (!canFire()) return;
  if (inv.mag <= 0) {
    if (inv.reserve > 0) startReload();
    else { SFX.play('dry'); G.hint('Sin balas: busca una caja de balas 📦', 'warn'); }
    WS.cool = 0.25; return;
  }
  if (WS.reloading && w.perShell) { WS.reloading = false; }
  if (P.sprinting) P.sprintBlock = 0.25;
  inv.mag--;
  WS.cool = w.rate;
  W.camera.getWorldPosition(_o);
  W.camera.getWorldDirection(_dir);
  _right.setFromMatrixColumn(W.camera.matrixWorld, 0); _upv.setFromMatrixColumn(W.camera.matrixWorld, 1);
  const spread = currentSpread();
  const targets = W.hitMeshes.concat(ITEMS.hitList);
  // punto de salida aproximado de la boca del arma (para la trazadora y el fogonazo)
  _mw.copy(_o).addScaledVector(_right, 0.12 * (1 - WS.adsT)).addScaledVector(_upv, -0.1 + 0.06 * WS.adsT).addScaledVector(_dir, 0.7);
  let anyHit = false, kill = false, head = false, what = 'diana';
  for (let k = 0; k < w.pellets; k++) {
    const a = Math.random() * Math.PI * 2, r = Math.sqrt(Math.random()) * spread;
    const d = _dir.clone().addScaledVector(_right, Math.cos(a) * r).addScaledVector(_upv, Math.sin(a) * r).normalize();
    _ray.set(_o, d); _ray.far = w.range; _ray.near = 0.05;
    const hits = _ray.intersectObjects(targets, false);
    const h = hits[0];
    const end = h ? h.point : _o.clone().addScaledVector(d, w.range);
    if ((WS.cur === 'rifle' || WS.cur === 'francotirador') || (k === 0 && Math.random() < 0.4)) tracerFX(_mw, end);
    if (!h) continue;
    const dist = h.distance, f = w.fall;
    const fall = dist <= f[0] ? 1 : dist >= f[1] ? f[2] : lerp(1, f[2], (dist - f[0]) / (f[1] - f[0]));
    let dmg = w.dmg * fall;
    const ud = h.object.userData;
    const n = h.face ? h.face.normal.clone().transformDirection(h.object.matrixWorld) : d.clone().negate();
    if (h.instanceId !== undefined) n.copy(d).negate();
    if (n.dot(d) > 0) n.negate();
    if (ud.kind === 'bot') {
      const r2 = hitBot(h.point, dmg, w.head, ud.part); anyHit = true; what = 'bot'; if (r2.kill) kill = true; if (r2.head) head = true;
      impactFX(h.point, n, 'carne', false);
    } else if (ud.kind === 'target') {
      const r2 = hitTarget(ud.ref, h.point, dmg, w.head); anyHit = true; if (r2.kill) kill = true; if (r2.head) head = true;
      impactFX(h.point, n, 'diana', false);
    } else if (ud.kind === 'barrel') {
      hitBarrel(ud.ref, dmg); anyHit = true;
      impactFX(h.point, n, 'metal');
      SFX.play('ping');
    } else {
      let surf = ud.surf || (h.object.material && h.object.material.userData.surf) || 'tierra';
      if (ud.ground) surf = groundSurf(h.point.x, h.point.z);
      impactFX(h.point, n, surf);
      if (surf === 'metal' && Math.random() < 0.5) SFX.play('ping', null, h.point);
      else SFX.play('impact', surf, h.point);
    }
  }
  // retroceso: un 70 % vuelve solo, el resto queda
  const rc = w.recoil * (P.crouch ? 0.75 : 1) * (1 - WS.adsT * 0.3);
  P.pitch += rc * 0.3; WS.kick += rc * 0.7;
  P.yaw += (Math.random() - 0.5) * rc * 0.5;
  WS.kickRot += w.kick;
  if (w.auto) WS.bloom = Math.min(0.03, WS.bloom + 0.004);
  const m = WS.models[WS.cur];
  muzzleFX(m.muzzle, _mw, WS.cur === 'escopeta' ? 1.6 : WS.cur === 'francotirador' ? 1.8 : WS.cur === 'pistola' ? 0.9 : 1);
  if (WS.cur !== 'escopeta' && WS.cur !== 'francotirador') shellFX(m.port, WS.cur);
  if (WS.cur === 'pistola') WS.slide = 1;
  if (WS.cur === 'escopeta') { WS.pump = 1.4; setTimeout(() => { if (WS.cur === 'escopeta') { SFX.play('pump'); shellFX(m.port, 'escopeta'); } }, 280); }
  if (WS.cur === 'francotirador') { WS.bolt = 1.4; setTimeout(() => { if (WS.cur === 'francotirador') { SFX.play('bolt'); shellFX(m.port, 'francotirador'); } }, 420); }
  SFX.play('shot', WS.cur);
  G.shake = Math.max(G.shake, w.kick * 0.04);
  G.stats.shots++;
  if (anyHit) { G.stats.hits++; G.hitmarker(kill, head, what); }
  // el bot oye los disparos (el francotirador se oye más lejos)
  if (typeof botHear === 'function') botHear(P.pos, WS.cur === 'francotirador' ? 90 : WS.cur === 'pistola' ? 45 : 65);
  // recarga sola al vaciar el cargador
  if (inv.mag === 0 && inv.reserve > 0) WS.autoT = WS.cur === 'escopeta' ? 0.45 : 0.3;
  else if (inv.mag === 0) G.hint('Cargador vacío y sin balas de reserva', 'warn');
}

// Actualización por cuadro: cadencia, recarga, apuntar, cambio de arma y animación en primer plano
const _vp = new THREE.Vector3();
function updateWeapons(dt, input) {
  const w = curW(), inv = curI();
  WS.cool -= dt;
  WS.bloom = Math.max(0, WS.bloom - dt * 0.05);
  if (WS.switchT > 0) {
    const half = WS.switchT > 0.21;
    WS.switchT -= dt;
    if (half && WS.switchT <= 0.21 && WS.next) { WS.cur = WS.next; WS.next = null; showModel(); }
    if (WS.switchT <= 0) WS.switchT = 0;
  }
  if (WS.autoT > 0) { WS.autoT -= dt; if (WS.autoT <= 0) startReload(); }
  if (WS.reloading) { WS.reloadT -= dt; if (WS.reloadT <= 0) finishReload(); }
  // disparo
  if (input.fire && P.alive) {
    if (w.auto) fire();
    else if (!WS.firedThisPress) { fire(); WS.firedThisPress = true; }
  } else WS.firedThisPress = false;
  // apuntar
  WS.ads = input.ads && WS.switchT <= 0 && !(WS.reloading && !w.perShell) && !P.sprinting && P.alive && !P.healing;
  WS.adsT += ((WS.ads ? 1 : 0) - WS.adsT) * Math.min(1, dt * w.adsSpeed);
  if (WS.adsT < 0.002) WS.adsT = 0;
  // aguantar la respiración con la mira telescópica
  const scoped = w.scope && WS.adsT > 0.85;
  WS.holdBreath = scoped && input.sprint && WS.breath > 0;
  WS.breath = clamp(WS.breath + (WS.holdBreath ? -dt : dt * 0.6), 0, 4);
  // animación del arma en primer plano
  const R = WS.models[WS.cur];
  WS.kick *= Math.pow(0.002, dt); WS.kickRot *= Math.pow(0.0008, dt);
  WS.slide = Math.max(0, WS.slide - dt * 12);
  WS.pump = Math.max(0, WS.pump - dt * 2.4); WS.bolt = Math.max(0, WS.bolt - dt * 1.6);
  const a = WS.adsT, hp = w.hipPos;
  _vp.set(lerp(hp[0], 0, a), lerp(hp[1], -w.sightY, a), lerp(hp[2], w.adsZ, a));
  const t = G.time, sp = Math.min(1, P.hspeed / 4.5) * (P.onGround ? 1 : 0.2), bobA = (1 - a * 0.85);
  _vp.x += Math.sin(P.bob) * 0.008 * sp * bobA + G.swayX * (1 - a * 0.7);
  _vp.y += -Math.abs(Math.cos(P.bob)) * 0.008 * sp * bobA + Math.sin(t * 1.4) * 0.0015 * (1 - a) + G.swayY * (1 - a * 0.7);
  _vp.z += WS.kickRot * 0.025;
  let rx = WS.kickRot * 0.05 * (1 - a * 0.6), ry = 0, rz = 0;
  if (P.sprinting && a < 0.1) { _vp.x -= 0.03; _vp.y -= 0.04; ry = 0.55; rx -= 0.2; rz = 0.15; }
  if (WS.reloading && !w.perShell) {
    const k = 1 - WS.reloadT / w.reload, e = Math.sin(Math.min(1, k) * Math.PI);
    _vp.y -= 0.06 * e; rz += 0.55 * e; rx += 0.25 * e;
    if (R.parts.mag) R.parts.mag.position.y = k > 0.25 && k < 0.6 ? -0.2 : 0;
  } else if (R.parts.mag) R.parts.mag.position.y = 0;
  if (WS.reloading && w.perShell) { _vp.y -= 0.03; rz += 0.35; }
  if (WS.switchT > 0) { const e = Math.sin((WS.switchT / 0.42) * Math.PI); _vp.y -= 0.22 * e; rx -= 0.6 * e; }
  if (P.healing) { _vp.y -= 0.2; rx -= 0.5; }
  if (!P.alive) _vp.y -= 0.4;
  WS.vm.position.lerp(_vp, Math.min(1, dt * 22));
  WS.vm.rotation.set(rx, ry, rz);
  if (R.parts.slide) R.parts.slide.position.z = (WS.slide > 0 || inv.mag === 0 ? 0.025 * (inv.mag === 0 ? 1 : WS.slide) : 0);
  if (R.parts.pump) { const e = WS.pump > 0 ? Math.sin(Math.min(1, WS.pump) * Math.PI) : 0; R.parts.pump.position.z = e * 0.07; if (R.leftArm) R.leftArm.position.z = R.leftArm.userData.z0 + e * 0.07; }
  if (R.parts.bolt) { const e = WS.bolt > 0 ? Math.sin(Math.min(1, WS.bolt) * Math.PI) : 0; R.parts.bolt.rotation.z = e * 1.2; R.parts.bolt.position.z = 0.055 + e * 0.05; }
  // con la mira telescópica puesta no se ve el arma
  WS.vm.visible = !(scoped);
}
