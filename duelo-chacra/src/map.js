'use strict';
// Duelo en la Chacra: el mapa (sigue el boceto del jugador). Unos 84 × 64 m.
// Casa A a la izquierda (oeste), Casa B a la derecha (este), centro con autos, cajas y un muro
// de adobe; huerto de maíz arriba (norte) y corral abajo (sur) con paja, tractor y tanque de agua.

const ZONES = {
  center: [[-10, -13], [9, -14.5], [11.5, 12], [-9.5, 7.5]],
  huerto: [[-16.5, -28.2], [27, -28.2], [23.5, -17.8], [-16.5, -17.8]],
  corral: [[-24, 14.2], [-18.5, 14.2], [-16.5, 15.8], [28, 15.8], [28, 28.6], [-24, 28.6]],
  paths: [
    [[-21, -1], [-15, -1.5], [-10, -2]], [[11, 0], [16, -1], [21, -1]],
    [[-26, 7], [-24, 11], [-21, 15]], [[27, -8], [25.5, -13], [23, -18]],
    [[-33, 4], [-36, 10], [-36, 20]], [[34, -6], [36, -14]], [[0, 12], [1, 15.5]], [[2, -14], [3, -18]],
  ],
};
const BOUND = { x: 41.5, z: 31.5 };
function inPoly(x, z, p) {
  let r = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > z) !== (p[j][1] > z) && x < (p[j][0] - p[i][0]) * (z - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) r = !r;
  return r;
}
function nearPath(x, z, w) {
  for (const pl of ZONES.paths) for (let i = 0; i < pl.length - 1; i++) {
    const [ax, az] = pl[i], [bx, bz] = pl[i + 1], dx = bx - ax, dz = bz - az;
    const t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz), 0, 1);
    if (Math.hypot(x - ax - dx * t, z - az - dz * t) < w) return true;
  }
  return false;
}
// Qué suelo hay en un punto (para el polvo de los impactos y los pasos)
function groundSurf(x, z) {
  if (inPoly(x, z, ZONES.huerto)) return 'surco';
  if (inPoly(x, z, ZONES.center) || inPoly(x, z, ZONES.corral) || nearPath(x, z, 1.4)) return 'tierra';
  return 'pasto';
}
// Altura del terreno: plano en la zona de juego, lomas alrededor para tapar el horizonte
function terrainH(x, z) {
  const d = Math.max(Math.abs(x) - 46, Math.abs(z) - 36, 0);
  if (d <= 0) return 0;
  const n = Math.sin(x * 0.11) * Math.cos(z * 0.09) * 2 + Math.sin(x * 0.037 + z * 0.05) * 3;
  return Math.pow(Math.min(d / 50, 1), 1.6) * (16 + n * 2) + d * 0.02;
}

function buildMap() {
  buildGround();
  buildHouses();
  buildCenter();
  buildHuerto();
  buildCorral();
  buildFences();
  buildPerimeter();
  buildVegetation();
  buildFar();
}

/* ---------- suelo con mezcla de texturas ---------- */
function buildGround() {
  const S = 120; // la máscara cubre 120 × 120 m
  const mask = canvasTex(512, 512, (x, w, h) => {
    const P = (px, pz) => [(px / S + 0.5) * w, (pz / S + 0.5) * h];
    x.fillStyle = '#000'; x.fillRect(0, 0, w, h);
    x.filter = 'blur(3px)';
    const poly = (p, col) => { x.fillStyle = col; x.beginPath(); p.forEach((q, i) => { const [a, b] = P(q[0], q[1]); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.fill(); };
    poly(ZONES.center, '#f00'); poly(ZONES.corral, '#e00');
    x.strokeStyle = '#d00'; x.lineCap = 'round'; x.lineJoin = 'round'; x.lineWidth = 2.8 / S * w;
    for (const pl of ZONES.paths) { x.beginPath(); pl.forEach((q, i) => { const [a, b] = P(q[0], q[1]); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.stroke(); }
    // bajo las casas, tierra apisonada
    poly([[-33.5, -8.5], [-20.5, -8.5], [-20.5, 6.5], [-33.5, 6.5]], '#900');
    poly([[21.5, -8.5], [34.5, -8.5], [34.5, 6.5], [21.5, 6.5]], '#900');
    x.globalCompositeOperation = 'lighter';
    poly(ZONES.huerto, '#0f0');
    x.globalCompositeOperation = 'source-over'; x.filter = 'none';
    // manchas de tierra sueltas en el pasto
    const R = rng(5);
    for (let i = 0; i < 70; i++) { x.fillStyle = `rgba(255,0,0,${0.15 + R() * 0.25})`; x.beginPath(); x.arc(R() * w, R() * h, 2 + R() * 9, 0, 7); x.fill(); }
  }, false);
  const g = new THREE.PlaneGeometry(260, 260, 110, 110); g.rotateX(-Math.PI / 2);
  const pos = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i);
    pos.setY(i, terrainH(x, z));
    uv.setXY(i, x / 3.5, -z / 3.5);
  }
  g.computeVertexNormals();
  const m = texMat('ground', 'pasto', { surf: 'pasto', ns: 0.8, color: 0xe8f0d8 });
  const dirt = loadTex('tierra', true), field = loadTex('corral', true);
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { tDirt: { value: dirt }, tField: { value: field }, tMask: { value: mask }, maskS: { value: S } });
    sh.vertexShader = 'varying vec3 vWP;\n' + sh.vertexShader.replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\n vWP = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = 'uniform sampler2D tDirt; uniform sampler2D tField; uniform sampler2D tMask; uniform float maskS; varying vec3 vWP;\n' +
      sh.fragmentShader.replace('#include <map_fragment>', `
        vec4 gC = texture2D(map, vMapUv);
        vec4 gF = texture2D(map, vMapUv * 0.23 + 0.31);
        float pt = smoothstep(0.3, 0.7, texture2D(map, vMapUv * 0.031 + 0.7).g * 1.7);
        gC.rgb = mix(gC.rgb * vec3(0.9, 1.07, 0.8), gF.rgb * vec3(1.1, 0.96, 0.7), 0.12 + pt * 0.38);
        vec4 mk = texture2D(tMask, vWP.xz / maskS + 0.5);
        vec3 dC = texture2D(tDirt, vMapUv * 0.9).rgb;
        vec3 fC = texture2D(tField, vec2(vWP.x * 0.5, vWP.z * 0.25)).rgb;
        float nz = texture2D(map, vMapUv * 0.07).g;
        float dm = smoothstep(0.25, 0.75, mk.r + (nz - 0.4) * 0.5);
        vec3 col = mix(gC.rgb, dC, dm);
        col = mix(col, fC * vec3(0.85, 0.78, 0.7), smoothstep(0.3, 0.7, mk.g));
        diffuseColor.rgb *= col;`);
  };
  const mesh = new THREE.Mesh(g, m);
  mesh.receiveShadow = true; mesh.userData.surf = 'suelo'; mesh.userData.ground = true;
  W.scene.add(mesh); W.hitMeshes.push(mesh); W.ground = mesh;
}

/* ---------- casas de dos pisos ---------- */
// Arma una pared a lo largo de un eje con huecos (puertas y ventanas)
function wallRun(mat, along, c, a0, a1, yb, yt, ops, T, L) {
  const piece = (u0, u1, y0, y1) => {
    if (u1 - u0 < 0.01 || y1 - y0 < 0.01) return;
    const mid = (u0 + u1) / 2;
    const [wx, wz] = along === 'z' ? L(c, mid) : L(mid, c);
    if (along === 'z') box(mat, T, y1 - y0, u1 - u0, wx, y0, wz, 0, { tile: 2 });
    else box(mat, u1 - u0, y1 - y0, T, wx, y0, wz, 0, { tile: 2 });
  };
  let cur = a0;
  ops.slice().sort((p, q) => p.a0 - q.a0).forEach(op => {
    piece(cur, op.a0, yb, yt);
    piece(op.a0, op.a1, yb, op.y0); piece(op.a0, op.a1, op.y1, yt);
    cur = op.a1;
  });
  piece(cur, a1, yb, yt);
}
// Marco de madera y alféizar de una ventana
function windowFrame(along, c, op, out, L) {
  const fm = W.M.darkWood, t = 0.08, a0 = op.a0, a1 = op.a1, mid = (a0 + a1) / 2, wd = a1 - a0, hh = op.y1 - op.y0;
  const P = (u, cc) => along === 'z' ? L(cc, u) : L(u, cc);
  const oc = c + out * 0.14;
  const bx = (u, y, w, h, dep) => { const [x, z] = P(u, oc); if (along === 'z') box(fm, dep, h, w, x, y, z, 0, { solid: false }); else box(fm, w, h, dep, x, y, z, 0, { solid: false }); };
  bx(mid, op.y1, wd + 0.16, t, 0.1); bx(a0 - 0.04, op.y0, t, hh, 0.1); bx(a1 + 0.04, op.y0, t, hh, 0.1);
  if (op.win) {
    bx(mid, op.y0 - 0.06, wd + 0.24, 0.08, 0.22);
    // postigos abiertos contra la pared
    const sh = W.M.shutter, sw = wd / 2;
    [[a0 - sw / 2 - 0.08], [a1 + sw / 2 + 0.08]].forEach(([u]) => { const [x, z] = P(u, c + out * 0.18); if (along === 'z') box(sh, 0.05, hh, sw, x, op.y0, z, 0, { solid: false }); else box(sh, sw, hh, 0.05, x, op.y0, z, 0, { solid: false }); });
  }
}
// Techo a cuatro aguas
function hipRoof(mat, cx, cz, w, d, y, rh, o) {
  const x0 = -w / 2 - o, x1 = w / 2 + o, z0 = -d / 2 - o, z1 = d / 2 + o;
  const along = w >= d, half = (along ? d : w) / 2 + o;
  const r0 = along ? [x0 + half, z0 + (z1 - z0) / 2] : [x0 + (x1 - x0) / 2, z0 + half];
  const r1 = along ? [x1 - half, r0[1]] : [r0[0], z1 - half];
  const A = [x0, y, z0], B = [x1, y, z0], C = [x1, y, z1], D = [x0, y, z1], R0 = [r0[0], y + rh, r0[1]], R1 = [r1[0], y + rh, r1[1]];
  const tris = along ? [[A, R0, R1], [A, R1, B], [C, R1, R0], [C, R0, D], [B, R1, C], [D, R0, A]]
    : [[A, R0, B], [B, R0, R1], [B, R1, C], [C, R1, D], [D, R1, R0], [D, R0, A]];
  const pos = [], uv = [];
  tris.forEach(t => {
    // UV por la caída del techo
    const n = new THREE.Vector3().crossVectors(new THREE.Vector3(...t[1]).sub(new THREE.Vector3(...t[0])), new THREE.Vector3(...t[2]).sub(new THREE.Vector3(...t[0]))).normalize();
    const hor = Math.abs(n.x) > Math.abs(n.z);
    t.forEach(p => { pos.push(p[0], p[1], p[2]); const s = Math.hypot(p[1] - y, 0) / Math.max(0.2, Math.sqrt(1 - n.y * n.y)); uv.push((hor ? p[2] : p[0]) / 1.5, ((hor ? Math.abs(p[0]) : Math.abs(p[2])) + s * 0.6) / 1.5); });
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.computeVertexNormals();
  pushStatic(g, mat, _m4.makeTranslation(cx, 0, cz));
}
function house(o) {
  const { cx, cz, w, d, flip } = o, T = 0.25, H = 3;
  const L = (lx, lz) => flip ? [cx - lx, cz - lz] : [cx + lx, cz + lz];
  const wall = o.wall, base = o.base;
  // planta baja y alta. Huecos: a0/a1 a lo largo de la pared, y0/y1 en altura
  const door = (a, w2 = 1.3) => ({ a0: a - w2 / 2, a1: a + w2 / 2, y0: 0, y1: 2.3 });
  const win = (a, fl, w2 = 1.2) => ({ a0: a - w2 / 2, a1: a + w2 / 2, y0: fl * H + 1.0, y1: fl * H + 2.2, win: true });
  const fx = w / 2 - T / 2, sz = d / 2 - T / 2, ix = w / 2 - T, iz = d / 2 - T;
  const walls = [
    { along: 'z', c: fx, a0: -d / 2, a1: d / 2, out: 1, ops: [[door(0), win(-3.4, 0), win(3.4, 0)], [win(-3.4, 1), win(0, 1, 1.5), win(3.4, 1)]] },
    { along: 'z', c: -fx, a0: -d / 2, a1: d / 2, out: -1, ops: [[door(3.2, 1.1), win(-2.5, 0, 1)], [win(-2.5, 1, 1), win(2.5, 1, 1)]] },
    { along: 'x', c: sz, a0: -ix, a1: ix, out: 1, ops: [[win(0, 0)], [win(-2, 1), win(2, 1)]] },
    { along: 'x', c: -sz, a0: -ix, a1: ix, out: -1, ops: [[win(-1, 0, 1)], [win(1.5, 1, 1)]] },
  ];
  walls.forEach(wl => {
    for (let fl = 0; fl < 2; fl++) {
      wallRun(wall, wl.along, wl.c, wl.a0, wl.a1, fl * H, fl * H + H, wl.ops[fl], T, L);
      wl.ops[fl].forEach(op => windowFrame(wl.along, wl.c, op, wl.out, L));
    }
    // zócalo oscuro y cornisa entre pisos (por fuera)
    const len = wl.a1 - wl.a0 + (wl.along === 'x' ? 0.5 : 0) + 0.1, mid = (wl.a0 + wl.a1) / 2, oc = wl.c + wl.out * 0.06;
    const [bx, bz] = wl.along === 'z' ? L(oc, mid) : L(mid, oc);
    const doorGaps = wl.ops[0].filter(p => !p.win);
    if (wl.along === 'z') { box(W.M.trim, T + 0.12, 0.14, len, bx, H - 0.05, bz, 0, { solid: false }); }
    else { box(W.M.trim, len, 0.14, T + 0.12, bx, H - 0.05, bz, 0, { solid: false }); }
    // zócalo con los huecos de las puertas
    const runs = []; let cur = wl.a0;
    doorGaps.forEach(p => { runs.push([cur, p.a0]); cur = p.a1; }); runs.push([cur, wl.a1]);
    runs.forEach(([u0, u1]) => { if (u1 - u0 < 0.05) return; const m2 = (u0 + u1) / 2; const [x, z] = wl.along === 'z' ? L(oc, m2) : L(m2, oc); if (wl.along === 'z') box(base, T + 0.1, 0.55, u1 - u0, x, 0, z, 0, { solid: false, tile: 2 }); else box(base, u1 - u0, 0.55, T + 0.1, x, 0, z, 0, { solid: false, tile: 2 }); });
  });
  // pisos: planta baja de madera, losa del segundo piso con el hueco de la escalera, cielo raso
  const floorM = W.M.floor;
  { const [x, z] = L(0, 0); box(floorM, w - 2 * T, 0.06, d - 2 * T, x, 0, z, 0, { tile: 2 }); }
  const hx0 = -ix + 0.4, hx1 = hx0 + 4.1, hz0 = -iz, hz1 = -iz + 1.3; // hueco
  const slab = (lx0, lx1, lz0, lz1) => { const [x, z] = L((lx0 + lx1) / 2, (lz0 + lz1) / 2); box(floorM, lx1 - lx0, 0.2, lz1 - lz0, x, H - 0.2, z, 0, { tile: 2 }); };
  slab(-ix, ix, hz1, iz); slab(-ix, hx0, hz0, hz1); slab(hx1, ix, hz0, hz1);
  { const [x, z] = L(0, 0); box(W.M.ceiling, w - 2 * T, 0.15, d - 2 * T, x, 2 * H - 0.05, z, 0, { tile: 2 }); }
  // escalera: 12 escalones de 25 cm subiendo hacia el frente
  for (let i = 0; i < 12; i++) {
    const lx = hx0 + 0.25 + i * 0.3, top = (i + 1) * 0.25;
    const [x, z] = L(lx + 0.15, (hz0 + hz1) / 2);
    box(W.M.stair, 0.3, top, hz1 - hz0, x, 0, z, 0);
  }
  // baranda alrededor del hueco
  const rail = (lx0, lx1, lz0, lz1) => { const [x, z] = L((lx0 + lx1) / 2, (lz0 + lz1) / 2); box(W.M.darkWood, Math.max(0.06, lx1 - lx0), 0.06, Math.max(0.06, lz1 - lz0), x, H + 0.95, z, 0, { solid: false }); box(W.M.darkWood, Math.max(0.05, lx1 - lx0), 1.0, Math.max(0.05, lz1 - lz0), x, H, z, 0, { col: { thin: true } }); };
  rail(hx0, hx1 - 0.9, hz1, hz1 + 0.05); rail(hx0 - 0.05, hx0, hz0, hz1);
  // techo
  hipRoof(o.roof, cx, cz, w, d, 2 * H + 0.05, o.rh || 2.3, 0.55);
  // tapa del muro bajo el alero
  { const [x, z] = L(0, 0); box(W.M.trim, w + 0.1, 0.12, d + 0.1, x, 2 * H - 0.02, z, 0, { solid: false }); }
  // chimenea
  { const [x, z] = L(-w * 0.22, d * 0.22); box(W.M.chimney, 0.7, 3.4, 0.7, x, 2 * H, z, 0, { solid: false, tile: 1 }); box(W.M.trim, 0.85, 0.12, 0.85, x, 2 * H + 3.4, z, 0, { solid: false }); }
  // portal delantero con techo de calamina
  {
    const px = w / 2 + 2.1;
    [-1.8, 1.8].forEach(pz => { const [x, z] = L(px, pz); cyl(W.M.darkWood, 0.09, 2.7, x, 0, z, { solid: true, seg: 8 }); });
    const [rx, rz] = L(w / 2 + 1.2, 0);
    box(W.M.corrugated, 2.6, 0.04, 4.6, rx, 2.75, rz, 0, { solid: false, rz: flip ? 0.12 : -0.12, tile: 1.5 });
    const [dx, dz] = L(w / 2 + 1.15, 0);
    box(W.M.deck, 2.3, 0.14, 4.4, dx, 0, dz, 0, { tile: 1.5 });
  }
  // puerta abierta (hoja contra la pared, por dentro)
  { const [x, z] = L(fx - 0.7, 0.72); box(W.M.door, 1.2, 2.25, 0.06, x, 0.05, z, 0, { solid: false }); }
  // muebles: mesa, sillas, cama, costales
  { const [x, z] = L(1.2, 2.6); box(W.M.darkWood, 1.6, 0.06, 0.9, x, 0.74, z, 0, { solid: false }); box(W.M.darkWood, 1.6, 0.8, 0.9, x, 0, z, 0, { solid: false, col: null });
    addCol(x, z, 0.8, 0.45, 0, 0, 0.8); }
  { const [x, z] = L(-ix + 1.2, iz - 1.0); box(W.M.blanket, 2.0, 0.55, 1.1, x, H, z, 0); }
  { const [x, z] = L(ix - 0.7, -iz + 0.7); box(W.M.sack, 0.7, 0.9, 0.6, x, 0, z, 0.3); box(W.M.sack, 0.6, 0.8, 0.55, x - (flip ? -0.1 : 0.1), 0.9, z, -0.2, { solid: false }); }
  // escondite en el segundo piso: cajas junto a la ventana del frente
  { const [x, z] = L(ix - 1.2, iz - 1.3); box(W.M.crate, 0.9, 0.9, 0.9, x, H, z, 0.1); }
  // posición de aparición y puerta (para el juego)
  return { cx, cz, hw: w / 2, hd: d / 2, spawn: L(-1.5, 2.5), door: L(fx + 1.4, 0), floor2: L(ix - 1.5, 0), faceYaw: flip ? Math.PI / 2 : -Math.PI / 2 };
}
function buildHouses() {
  const M = W.M;
  M.trim = plainMat('trim', 0xe8dcc4, { surf: 'yeso', p: { roughness: 0.9 } });
  M.floor = texMat('floor', 'piso', { surf: 'madera', color: 0xc8b090 });
  M.ceiling = plainMat('ceiling', 0xd8ccb4, { surf: 'yeso', p: { emissive: 0x3a3024 } });
  M.floor.emissive = new THREE.Color(0x1c140c); // luz rebotada dentro de la casa
  M.stair = texMat('stair', 'tablas', { surf: 'madera' });
  M.shutter = texMat('shutter', 'tablas', { surf: 'madera', color: 0x5d7f66 });
  M.door = texMat('door', 'tablas', { surf: 'madera', color: 0x8a5a3a });
  M.chimney = texMat('chimney', 'yeso_rojo', { surf: 'yeso', color: 0x9a9088 });
  M.corrugated = texMat('corr', 'calamina', { surf: 'metal', metal: 0.4, rough: 0.7, side: THREE.DoubleSide });
  M.deck = texMat('deck', 'tablas', { surf: 'madera', color: 0xb09070 });
  M.blanket = plainMat('blanket', 0x8a3a3a, { surf: 'tela', p: { roughness: 1 } });
  M.sack = texMat('sack', 'paja', { surf: 'tela', color: 0xc8b088, ns: 0.4 });
  M.crate = texMat('crate', 'tablas', { surf: 'madera' });
  W.houseA = house({ cx: -27, cz: -1, w: 10, d: 12, flip: false, wall: texMat('wallA', 'yeso_rojo', { surf: 'yeso' }), base: texMat('baseA', 'yeso_rojo', { surf: 'yeso', color: 0x8a7a70 }), roof: texMat('roofA', 'tejas', { surf: 'teja', side: THREE.DoubleSide }) });
  W.houseB = house({ cx: 28, cz: -1, w: 11, d: 12, flip: true, wall: texMat('wallB', 'yeso_azul', { surf: 'yeso' }), base: texMat('baseB', 'yeso_azul', { surf: 'yeso', color: 0x7a8088 }), roof: texMat('roofB', 'calamina', { surf: 'metal', metal: 0.45, rough: 0.6, side: THREE.DoubleSide }), rh: 1.8 });
}

/* ---------- centro: autos, cajas, barriles, muro de adobe ---------- */
function car(x, z, rot, color, kind) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot;
  const paint = texMat('paint' + color, 'oxido', { surf: 'metal', color, metal: 0.5, rough: 0.55, env: 0.8 });
  const add = (geo, m, px, py, pz, rx = 0, ry = 0, rz = 0) => { const me = new THREE.Mesh(geo, m); me.position.set(px, py, pz); me.rotation.set(rx, ry, rz); g.add(me); return me; };
  const len = kind === 'pickup' ? 4.8 : 4.3;
  add(boxGeo(len, 0.62, 1.82), paint, 0, 0.68, 0);
  add(boxGeo(len + 0.08, 0.14, 1.86), W.M.chrome, 0, 0.42, 0);
  if (kind === 'pickup') {
    add(boxGeo(1.8, 0.62, 1.66), W.M.glass, -0.3, 1.28, 0);
    add(boxGeo(1.85, 0.08, 1.72), paint, -0.3, 1.62, 0);
    [[-1.18, 0.78], [0.56, 0.78]].forEach(([px, w2]) => add(boxGeo(0.1, 0.62, w2 * 2.1), paint, px, 1.28, 0));
    // caja de carga abierta
    add(boxGeo(1.9, 0.45, 0.08), paint, 1.4, 1.2, 0.88); add(boxGeo(1.9, 0.45, 0.08), paint, 1.4, 1.2, -0.88); add(boxGeo(0.08, 0.45, 1.8), paint, 2.36, 1.2, 0);
  } else {
    add(boxGeo(2.1, 0.56, 1.62), W.M.glass, -0.25, 1.26, 0);
    add(boxGeo(1.9, 0.08, 1.66), paint, -0.3, 1.58, 0);
    [[-1.3], [0.78]].forEach(([px]) => { add(boxGeo(0.1, 0.56, 0.1), paint, px, 1.26, 0.78); add(boxGeo(0.1, 0.56, 0.1), paint, px, 1.26, -0.78); });
  }
  [[len / 2 - 0.8, 0.86], [len / 2 - 0.8, -0.86], [-len / 2 + 0.8, 0.86], [-len / 2 + 0.8, -0.86]].forEach(([px, pz], i) => {
    add(cylGeo(0.36, 0.36, 0.26, 14), W.M.rubber, px, i === 1 ? 0.3 : 0.36, pz, Math.PI / 2);
    add(cylGeo(0.18, 0.18, 0.28, 10), W.M.chrome, px, i === 1 ? 0.3 : 0.36, pz, Math.PI / 2);
  });
  add(boxGeo(0.05, 0.12, 0.3), W.M.chrome, len / 2 + 0.02, 0.78, 0.6); add(boxGeo(0.05, 0.12, 0.3), W.M.chrome, len / 2 + 0.02, 0.78, -0.6);
  add(boxGeo(0.05, 0.1, 0.25), plainMat('tail', 0x8a1a12, { surf: 'metal' }), -len / 2 - 0.02, 0.8, 0.62);
  add(boxGeo(0.05, 0.1, 0.25), plainMat('tail', 0x8a1a12), -len / 2 - 0.02, 0.8, -0.62);
  g.rotation.z = 0.025; // llanta baja, se ve abandonado
  groupStatic(g);
  addCol(x, z, len / 2, 0.92, rot, 0, 1.5, { surf: 'metal' });
  if (kind === 'pickup') addCol(x - Math.cos(rot) * 0.3, z + Math.sin(rot) * 0.3, 0.95, 0.85, rot, 0, 1.66);
}
function crate(x, z, s = 1, rot = 0, y = 0) {
  box(W.M.crate, s, s, s, x, y, z, rot, { tile: s });
  // marco de tablas más oscuras en las aristas, como una caja de madera de verdad
  if (y > 3) return; // las cajas pequeñas de adentro van simples
  const fm = W.M.crateFrame || (W.M.crateFrame = texMat('crateFrame', 'tablas', { surf: 'madera', color: 0x8a6a48 }));
  const c = Math.cos(rot), sn = Math.sin(rot), t = 0.07 * s, e = s / 2 + 0.012, o = { solid: false, noShadow: true, tile: 0.5 };
  const at = (lx, lz) => [x + lx * c + lz * sn, z - lx * sn + lz * c];
  for (const [lx, lz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const [wx, wz] = at(lx * (s / 2 - t / 2 + 0.012), lz * (s / 2 - t / 2 + 0.012)); box(fm, t, s, t, wx, y, wz, rot, o); }
  for (const yy of [y, y + s - t]) {
    for (const lz of [-1, 1]) { const [wx, wz] = at(0, lz * (s / 2 - t / 2 + 0.012)); box(fm, s, t, t + 0.004, wx, yy, wz, rot, o); }
    for (const lx of [-1, 1]) { const [wx, wz] = at(lx * (s / 2 - t / 2 + 0.012), 0); box(fm, t + 0.004, t, s, wx, yy, wz, rot, o); }
  }
  // tabla diagonal en dos caras
  for (const lz of [-1, 1]) { const [wx, wz] = at(0, lz * e); box(fm, s * 1.2, t, 0.02, wx, y + s / 2 - t / 2, wz, rot, Object.assign({ rz: Math.PI / 4 * lz }, o)); }
}
function barrel(x, z, color, y = 0) {
  const m = texMat('barrel' + color, 'oxido', { surf: 'metal', color, metal: 0.55, rough: 0.5, env: 0.7 });
  cyl(m, 0.32, 0.92, x, y, z, { solid: true, seg: 14 });
  cyl(W.M.chrome, 0.335, 0.04, x, y + 0.25, z, { seg: 14 }); cyl(W.M.chrome, 0.335, 0.04, x, y + 0.64, z, { seg: 14 });
}
function buildCenter() {
  car(-5, -8, 0.42, 0xc9a227, 'sedan');
  car(5.5, 3, -0.3, 0x2f6e8f, 'pickup');
  car(-2, 8.5, 1.25, 0x9a3b2c, 'sedan');
  // muro de adobe roto (cobertura en el medio)
  const adobe = texMat('adobe', 'tierra', { surf: 'tierra', color: 0xd8b890, ns: 1.4 });
  [[-1.8, 1.3], [-0.9, 1.5], [0, 1.25], [0.9, 1.0], [1.8, 0.7]].forEach(([dx, h]) => box(adobe, 0.92, h, 0.5, 0.5 + dx, 0, -2.2, 0.08, { tile: 1.2 }));
  // cajas
  crate(2.5, -9, 1.1, 0.2); crate(3.7, -9.2, 1.1, -0.1); crate(3.1, -9, 1.0, 0.4, 1.1);
  crate(-7, -1, 1, 0.1); crate(-7.2, 0.1, 1, -0.2);
  crate(7.5, -6, 1.2, 0.3); crate(-4, 3.5, 0.9, 0.6);
  crate(9, 8, 1, 0.1); crate(-8.5, 4.6, 1, 0.3);
  // barriles fijos
  barrel(-6.6, -6.3, 0x3d6fa0); barrel(-6.1, -5.6, 0x4d7a3a); barrel(1.2, 6.5, 0x3d6fa0);
  barrel(8.6, -1.5, 0x4d7a3a); barrel(-9, -10, 0x3d6fa0);
  // carretilla volteada
  const cartM = texMat('cart', 'tablas', { surf: 'madera', color: 0x9a7a5a });
  box(cartM, 1.4, 0.4, 0.9, 4.5, 0, 9.5, 0.7, { rx: 0.15 });
}

/* ---------- huerto de maíz ---------- */
function cornGeo() {
  const parts = [], R = rng(3);
  const stalk = new THREE.CylinderGeometry(0.018, 0.03, 2.15, 5, 1, true); stalk.translate(0, 1.075, 0);
  const uvS = stalk.attributes.uv; for (let i = 0; i < uvS.count; i++) uvS.setXY(i, 0.5, 0.015);
  parts.push({ geo: stalk, m: new THREE.Matrix4() });
  for (let i = 0; i < 9; i++) {
    const L2 = 0.65 + R() * 0.35, pl = new THREE.PlaneGeometry(0.11, L2, 1, 3);
    // la hoja se arquea hacia abajo
    const p = pl.attributes.position;
    for (let k = 0; k < p.count; k++) { const yy = p.getY(k) + L2 / 2; p.setY(k, yy); p.setZ(k, -Math.pow(yy / L2, 2) * 0.28); }
    const m = new THREE.Matrix4().makeRotationX(-0.95 - R() * 0.3);
    m.premultiply(new THREE.Matrix4().makeRotationY(i * 2.4 + R()));
    m.premultiply(new THREE.Matrix4().makeTranslation(0, 0.35 + i * 0.19, 0));
    parts.push({ geo: pl, m });
  }
  const tassel = new THREE.ConeGeometry(0.06, 0.35, 5); tassel.translate(0, 2.3, 0);
  const uvT = tassel.attributes.uv; for (let i = 0; i < uvT.count; i++) uvT.setXY(i, 0.5, 0.015);
  const cT = new Float32Array(tassel.attributes.position.count * 3); for (let i = 0; i < cT.length; i += 3) { cT[i] = 1.6; cT[i + 1] = 1.3; cT[i + 2] = 0.5; }
  tassel.setAttribute('color', new THREE.BufferAttribute(cT, 3));
  parts.push({ geo: tassel, m: new THREE.Matrix4() });
  const ear = new THREE.CapsuleGeometry(0.045, 0.18, 2, 6); ear.rotateZ(0.5); ear.translate(0.07, 1.2, 0);
  const uvE = ear.attributes.uv; for (let i = 0; i < uvE.count; i++) uvE.setXY(i, 0.5, 0.015);
  const cE = new Float32Array(ear.attributes.position.count * 3); for (let i = 0; i < cE.length; i += 3) { cE[i] = 1.25; cE[i + 1] = 1.2; cE[i + 2] = 0.6; }
  ear.setAttribute('color', new THREE.BufferAttribute(cE, 3));
  parts.push({ geo: ear, m: new THREE.Matrix4() });
  return mergeGeos(parts);
}
function buildHuerto() {
  const m = new THREE.MeshStandardMaterial({ map: W.cv.leaf, alphaTest: 0.45, side: THREE.DoubleSide, vertexColors: true, roughness: 0.8 });
  m.userData.surf = 'planta';
  windPatch(m, 0.03, 1.6);
  const depth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: W.cv.leaf, alphaTest: 0.45 });
  const R = rng(21), list = [];
  for (let row = 0; row < 9; row++) {
    const z = -27.2 + row * 1.05;
    const xMax = 25.5 - row * 0.32;
    for (let x = -15.6; x < xMax; x += 0.42 + R() * 0.12) {
      if (Math.abs(x + 2) < 1.1 || Math.abs(x - 12) < 1.2) continue; // pasillos
      if (Math.hypot(x - 5, z + 22.5) < 1.4) continue; // espantapájaros
      if (R() < 0.05) continue;
      list.push([x + (R() - 0.5) * 0.15, 0, z + (R() - 0.5) * 0.2, R() * 6.28, 0.8 + R() * 0.35, (R() - 0.5) * 0.08, (R() - 0.5) * 0.08]);
    }
  }
  W.corn = instanced(cornGeo(), m, list, { shadow: W.q.cornShadow, depth, tint: (c, i) => c.setHSL(0.22 + R() * 0.04, 0.5, 0.48 + R() * 0.12) });
  // surcos (montículos de tierra entre filas)
  const fieldM = texMat('surco', 'corral', { surf: 'surco', color: 0x8a6a48 });
  for (let row = 0; row < 9; row++) { const z = -27.2 + row * 1.05, x1 = 25.5 - row * 0.32; box(fieldM, x1 + 16, 0.16, 0.45, (x1 - 16) / 2, -0.06, z, 0, { solid: false, noShadow: true, tile: 1.5 }); }
  // espantapájaros
  const post = W.M.darkWood;
  cyl(post, 0.06, 2.3, 5, 0, -22.5, { solid: true, seg: 6 });
  box(post, 1.6, 0.08, 0.08, 5, 1.75, -22.5, 0, { solid: false });
  box(plainMat('shirt', 0x7a3a2a, { surf: 'tela', p: { roughness: 1 } }), 0.62, 0.75, 0.3, 5, 1.2, -22.5, 0, { solid: false });
  box(W.M.sack, 0.32, 0.36, 0.3, 5, 1.98, -22.5, 0, { solid: false });
  cyl(texMat('hat', 'paja', { surf: 'tela', color: 0xd8b870 }), 0.36, 0.06, 5, 2.32, -22.5, { rt: 0.36, seg: 14 });
  cyl(texMat('hat', 'paja'), 0.16, 0.2, 5, 2.36, -22.5, { rt: 0.12, seg: 10 });
  W.scarecrow = [5, -22.5];
  // barriles y cajas en el huerto
  barrel(-5, -21.5, 0x4d7a3a); barrel(19.5, -26, 0x3d6fa0);
  crate(-14.5, -18.8, 0.9, 0.2); crate(24.5, -19, 1, 0.5);
}

/* ---------- corral: paja, tractor, tanque, leña, bebedero ---------- */
function hay(x, z, rot = 0, y = 0) { box(W.M.hay, 1.25, 0.72, 0.82, x, y, z, rot, { tile: 0.9 }); }
function buildCorral() {
  W.M.hay = texMat('hay', 'paja', { surf: 'paja', color: 0xe8c878, ns: 0.8 });
  // pacas de paja (cobertura baja; se puede saltar encima)
  hay(-17, 18.5); hay(-15.7, 18.5); hay(-16.3, 18.5, 0, 0.72); hay(-16.4, 19.5, 1.57);
  hay(-8, 23.5, 0.1); hay(-6.7, 23.7, 0.05);
  hay(9, 18.5, 0.05); hay(10.3, 18.6); hay(9.6, 18.5, 0, 0.72);
  hay(16, 25.5, 1.4); hay(-20, 26, 0.3);
  // tractor
  {
    const g = new THREE.Group(); g.position.set(2.5, 0, 21); g.rotation.y = -0.35;
    const body = texMat('tractor', 'metal_verde', { surf: 'metal', metal: 0.5, rough: 0.55, color: 0x9ac090 });
    const add = (geo, m, px, py, pz, rx = 0, rz = 0) => { const me = new THREE.Mesh(geo, m); me.position.set(px, py, pz); me.rotation.set(rx, 0, rz); g.add(me); };
    add(boxGeo(2.2, 0.8, 1.0), body, 0.6, 1.05, 0);
    add(boxGeo(0.9, 0.9, 1.3), body, -0.8, 1.1, 0);
    add(boxGeo(0.1, 1.3, 1.3), W.M.rubber, -1.25, 2.2, 0);
    [[-0.85, 0.62], [-0.85, -0.62]].forEach(([px, pz]) => add(boxGeo(0.06, 1.3, 0.06), W.M.rubber, px + 0.4, 2.2, pz));
    add(boxGeo(1.5, 0.06, 1.5), body, -0.75, 2.88, 0);
    add(cylGeo(0.82, 0.82, 0.45, 18), W.M.rubber, -0.9, 0.82, 0.95, Math.PI / 2); add(cylGeo(0.82, 0.82, 0.45, 18), W.M.rubber, -0.9, 0.82, -0.95, Math.PI / 2);
    add(cylGeo(0.42, 0.42, 0.48, 18), W.M.chrome, -0.9, 0.82, 0.96, Math.PI / 2); add(cylGeo(0.42, 0.42, 0.48, 18), W.M.chrome, -0.9, 0.82, -0.96, Math.PI / 2);
    add(cylGeo(0.45, 0.45, 0.3, 16), W.M.rubber, 1.35, 0.45, 0.62, Math.PI / 2); add(cylGeo(0.45, 0.45, 0.3, 16), W.M.rubber, 1.35, 0.45, -0.62, Math.PI / 2);
    add(cylGeo(0.05, 0.05, 0.9, 8), W.M.rubber, 1.0, 1.85, 0.3);
    add(boxGeo(0.3, 0.12, 0.5), plainMat('seat', 0x2a2a2a, { surf: 'tela' }), -0.6, 1.62, 0);
    groupStatic(g);
    addCol(2.5, 21, 1.75, 1.2, -0.35, 0, 2.2, { surf: 'metal' });
  }
  // tanque de agua elevado (se sube por la escalera; arriba está el francotirador)
  {
    const tx = 22, tz = 22, top = 6.0, metal = texMat('tankM', 'oxido', { surf: 'metal', metal: 0.6, rough: 0.5, color: 0xb0b8c0, env: 0.8 });
    [[-2, -2], [2, -2], [-2, 2], [2, 2]].forEach(([dx, dz]) => box(metal, 0.22, top - 0.2, 0.22, tx + dx, 0, tz + dz, 0));
    // crucetas
    for (let k = 0; k < 2; k++) [[0, -2, 4.3, 0.08], [0, 2, 4.3, 0.08]].forEach(([dx, dz, w2]) => box(metal, w2, 0.08, 0.08, tx + dx, 1.6 + k * 2.2, tz + dz, 0, { solid: false }));
    for (let k = 0; k < 2; k++) [[-2, 0], [2, 0]].forEach(([dx]) => box(metal, 0.08, 0.08, 4.3, tx + dx, 1.6 + k * 2.2, tz, 0, { solid: false }));
    box(texMat('grate', 'tablas', { surf: 'madera', color: 0x9a8a78 }), 5.2, 0.2, 5.2, tx, top - 0.2, tz, 0, { tile: 1.2 });
    const tankBody = texMat('tankBody', 'oxido', { surf: 'metal', metal: 0.55, rough: 0.45, color: 0x8fa0b0, env: 0.9 });
    cyl(tankBody, 1.35, 2.6, tx + 0.6, top, tz + 0.6, { solid: true, seg: 20, tile: 1.5 });
    cyl(tankBody, 1.42, 0.5, tx + 0.6, top + 2.6, tz + 0.6, { rt: 0.15, seg: 20 });
    // baranda (con hueco en la escalera, lado norte)
    const rl = (x, z, w2, d2) => { box(metal, w2, 0.06, d2, x, top + 1.0, z, 0, { solid: false }); box(metal, w2, 1.05, d2, x, top, z, 0, { col: { thin: true } }); };
    rl(tx, tz + 2.55, 5.2, 0.06); rl(tx - 2.55, tz, 0.06, 5.2); rl(tx + 2.55, tz, 0.06, 5.2);
    rl(tx - 1.7, tz - 2.55, 1.8, 0.06); rl(tx + 1.7, tz - 2.55, 1.8, 0.06);
    // escalera de mano
    [[-0.32], [0.32]].forEach(([dx]) => box(metal, 0.06, top + 1.0, 0.06, tx + dx, 0, tz - 2.65, 0, { solid: false }));
    for (let y = 0.3; y < top + 0.8; y += 0.32) box(metal, 0.64, 0.04, 0.04, tx, y, tz - 2.65, 0, { solid: false });
    W.ladders.push({ x: tx, z: tz - 2.85, hx: 0.45, hz: 0.35, c: 1, s: 0, y0: 0, y1: top + 0.05 });
    W.tank = { x: tx, z: tz, top };
  }
  // leña
  const logM = W.M.darkWood;
  for (let r = 0; r < 3; r++) for (let i = 0; i < 6 - r; i++) cyl(logM, 0.16, 1.6, -10.5 + i * 0.33 + r * 0.16, 0.16 + r * 0.28, 26.4, { rz: Math.PI / 2, seg: 8, rx: 0 });
  addCol(-9.7, 26.4, 1.05, 0.8, 0, 0, 0.9);
  // bebedero
  const trough = texMat('trough', 'tablas', { surf: 'madera', color: 0x7a6a5a });
  box(trough, 2.4, 0.6, 0.8, -1, 0, 25.5, 0);
  box(W.M.water, 2.2, 0.02, 0.6, -1, 0.55, 25.5, 0, { solid: false, noShadow: true });
  // cobertizo abierto con techo de calamina
  {
    const sx = -19.5, sz = 22;
    [[-1.6, -1.4], [1.6, -1.4], [-1.6, 1.4], [1.6, 1.4]].forEach(([dx, dz]) => cyl(W.M.darkWood, 0.1, 2.6, sx + dx, 0, sz + dz, { solid: true, seg: 8 }));
    box(W.M.corrugated, 3.8, 0.04, 3.4, sx, 2.62, sz, 0, { solid: false, rx: 0.08, tile: 1.5 });
    hay(sx - 0.6, sz + 0.5, 0.1); hay(sx + 0.7, sz + 0.5, 0); crate(sx + 0.8, sz - 0.7, 0.8, 0.3);
  }
}

/* ---------- cercas de madera con huecos ---------- */
function fenceLine(x0, z0, x1, z1, gaps) {
  const len = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(len / 2.2)), rot = -Math.atan2(z1 - z0, x1 - x0);
  const m = W.M.fence || (W.M.fence = texMat('fence', 'madera', { surf: 'madera', color: 0xa08060 }));
  for (let i = 0; i < n; i++) {
    const t0 = i / n, t1 = (i + 1) / n, tm = (t0 + t1) / 2;
    const isGap = gaps.some(([a, b]) => tm > a && tm < b);
    const px = lerp(x0, x1, t0), pz = lerp(z0, z1, t0);
    cyl(m, 0.07, 1.25, px, 0, pz, { seg: 6, solid: true });
    if (isGap) continue;
    const cx = lerp(x0, x1, tm), cz = lerp(z0, z1, tm), seg = len / n;
    box(m, seg, 0.1, 0.05, cx, 0.45, cz, rot, { solid: false });
    box(m, seg, 0.1, 0.05, cx, 0.95, cz, rot, { solid: false });
    addCol(cx, cz, seg / 2, 0.06, rot, 0, 1.1, { thin: true });
  }
  cyl(m, 0.07, 1.25, x1, 0, z1, { seg: 6, solid: true });
}
function buildFences() {
  fenceLine(-16, -17.4, 22.5, -17.4, [[0.33, 0.42], [0.7, 0.78]]);
  fenceLine(-16.3, 15.2, 27.5, 15.2, [[0.18, 0.26], [0.52, 0.6], [0.86, 0.94]]);
  fenceLine(28, 15.6, 28, 28.4, [[0.4, 0.55]]);
  fenceLine(-24.2, 14.6, -24.2, 28.4, [[0.45, 0.6]]);
}

/* ---------- pirca de piedra alrededor y límites ---------- */
function buildPerimeter() {
  const { x: bx, z: bz } = BOUND, list = [], R = rng(9);
  const run = (x0, z0, x1, z1) => {
    const len = Math.hypot(x1 - x0, z1 - z0), n = Math.round(len / 0.55);
    for (let i = 0; i <= n; i++) for (let k = 0; k < 3; k++) {
      const t = i / n;
      list.push([lerp(x0, x1, t) + (R() - 0.5) * 0.3, 0.18 + k * 0.32, lerp(z0, z1, t) + (R() - 0.5) * 0.3, R() * 6, 0.3 + R() * 0.12, R(), R(), 1.3, 0.85]);
    }
  };
  run(-bx, -bz, bx, -bz); run(bx, -bz, bx, bz); run(bx, bz, -bx, bz); run(-bx, bz, -bx, -bz);
  const sm = new THREE.MeshStandardMaterial({ map: W.cv.stone, roughness: 0.95, flatShading: true }); sm.userData.surf = 'piedra';
  const im = instanced(new THREE.DodecahedronGeometry(1, 0), sm, list, { shadow: true, tint: (c) => c.setHSL(0.08, 0.1, 0.45 + R() * 0.25) });
  W.hitMeshes.push(im);
  // muros invisibles (no se puede salir) y la pirca baja
  addCol(0, -bz - 0.4, bx + 1, 0.7, 0, 0, 12); addCol(0, bz + 0.4, bx + 1, 0.7, 0, 0, 12);
  addCol(-bx - 0.4, 0, 0.7, bz + 1, 0, 0, 12); addCol(bx + 0.4, 0, 0.7, bz + 1, 0, 0, 12);
}

/* ---------- árboles, arbustos y pasto ---------- */
function canopyGeo(seed) {
  const R = rng(seed), parts = [];
  for (let i = 0; i < 6; i++) {
    const g = new THREE.IcosahedronGeometry(1, W.q.tree || 1), p = g.attributes.position;
    for (let k = 0; k < p.count; k++) { const s = 0.85 + R() * 0.3; p.setXYZ(k, p.getX(k) * s, p.getY(k) * s * 0.85, p.getZ(k) * s); }
    const a = i * 1.05, r = i === 0 ? 0 : 0.95;
    const sc = i === 0 ? 1.6 : 1.05 + R() * 0.3;
    parts.push({ geo: g, m: new THREE.Matrix4().compose(new THREE.Vector3(Math.cos(a) * r, i === 0 ? 0.3 : (R() - 0.3) * 0.8, Math.sin(a) * r), new THREE.Quaternion(), new THREE.Vector3(sc, sc, sc)) });
  }
  const top = new THREE.IcosahedronGeometry(1, 1); parts.push({ geo: top, m: new THREE.Matrix4().compose(new THREE.Vector3(0, 1.3, 0), new THREE.Quaternion(), new THREE.Vector3(1.1, 1, 1.1)) });
  const g = mergeGeos(parts);
  const uv = g.attributes.uv, pos = g.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) * 0.35 + pos.getZ(i) * 0.2, pos.getY(i) * 0.35);
  g.computeVertexNormals();
  // mezcla la normal de cada cara con la dirección desde el centro de la copa: luz suave como en follaje real
  const nor = g.attributes.normal, v = new THREE.Vector3(), n = new THREE.Vector3();
  for (let i = 0; i < nor.count; i++) {
    v.set(pos.getX(i), pos.getY(i) - 0.4, pos.getZ(i)).normalize();
    n.set(nor.getX(i), nor.getY(i), nor.getZ(i)).lerp(v, 0.75).normalize();
    nor.setXYZ(i, n.x, n.y, n.z);
  }
  return g;
}
function buildVegetation() {
  const R = rng(77), q = W.q;
  // árboles: casi todos fuera de la pirca, algunos dentro junto a las casas
  const trees = [];
  const inside = [[-37.5, -26], [-38, 12], [36.5, -24], [37.5, 13], [-34, -16], [34.5, 17], [-37, 25], [38, 26], [-20, -25], [31, -26]];
  inside.forEach(([x, z]) => trees.push([x, z, 0.9 + R() * 0.4]));
  for (let i = 0; i < 90; i++) {
    const a = R() * Math.PI * 2, rx = 46 + R() * 30, rz = 36 + R() * 26;
    const x = Math.cos(a) * rx, z = Math.sin(a) * rz;
    trees.push([x, z, 0.9 + R() * 0.7]);
  }
  const trunkM = texMat('trunk', 'madera', { surf: 'madera', color: 0x7a6250 });
  const trunk = cylGeo(0.16, 0.26, 3.4, 7, 1); trunk.translate(0, 1.7, 0);
  instanced(trunk, trunkM, trees.map(t => [t[0], terrainH(t[0], t[1]) - 0.1, t[1], R() * 6, t[2]]), { shadow: true });
  const leafM = new THREE.MeshStandardMaterial({ map: W.cv.foliage, roughness: 0.9, color: 0xffffff }); leafM.userData.surf = 'planta';
  windPatch(leafM, 0.025, 1.0);
  [canopyGeo(1), canopyGeo(2)].forEach((cg, k) => {
    const sub = trees.filter((t, i) => i % 2 === k);
    instanced(cg, leafM, sub.map(t => [t[0], terrainH(t[0], t[1]) + 3.6 * t[2], t[1], R() * 6, 1.25 * t[2]]), { shadow: true, tint: c => c.setHSL(0.2 + R() * 0.07, 0.45 + R() * 0.2, 0.42 + R() * 0.14) });
  });
  inside.forEach(([x, z]) => addCol(x, z, 0.3, 0.3, 0, 0, 4));
  // arbustos (sirven para esconderse)
  const bushes = [];
  const spots = [[-33.5, -8], [-33.5, 6], [-20.5, -8.5], [-20.5, 6.8], [21, -8.5], [21, 6.8], [34.5, -8], [34.5, 6],
    [-14, -15.5], [16, -15], [17, 13], [-12, 13], [-15, 5], [15, -7], [-37, -5], [37, 2], [-28, 12], [30, 12], [-28, -14], [30, -14],
    [-39, -20], [39, -18], [-39, 22], [39, 21], [0, -16], [-18.5, 11], [20, 10.5], [-11, -14], [12, -13]];
  spots.forEach(([x, z]) => { const n = 2 + (R() * 3 | 0); for (let i = 0; i < n; i++) bushes.push([x + (R() - 0.5) * 1.6, 0.25, z + (R() - 0.5) * 1.6, R() * 6, 0.55 + R() * 0.35, 0, 0, 1.2, 0.8]); });
  instanced(canopyGeo(3), leafM, bushes, { shadow: true, tint: c => c.setHSL(0.22 + R() * 0.06, 0.4 + R() * 0.2, 0.36 + R() * 0.12) });
  // pasto alto en matas (sin sombra, se mueve con el viento)
  const gm = new THREE.MeshStandardMaterial({ map: W.cv.grass, alphaTest: 0.4, side: THREE.DoubleSide, roughness: 0.9 });
  windPatch(gm, 0.12, 2.0);
  const gg = (() => {
    const parts = [];
    for (let i = 0; i < 3; i++) { const p = new THREE.PlaneGeometry(0.7, 0.42); p.translate(0, 0.21, 0); parts.push({ geo: p, m: new THREE.Matrix4().makeRotationY(i * Math.PI / 3) }); }
    return mergeGeos(parts);
  })();
  const tufts = [], N = Math.round(6500 * q.grass);
  for (let tries = 0; tufts.length < N && tries < N * 6; tries++) {
    const x = (R() - 0.5) * 2 * (BOUND.x + 8), z = (R() - 0.5) * 2 * (BOUND.z + 8);
    if (groundSurf(x, z) !== 'pasto') continue;
    if ((x > -33 && x < -21 && z > -8 && z < 6) || (x > 21.5 && x < 34.5 && z > -8 && z < 6)) continue;
    tufts.push([x, terrainH(x, z), z, R() * 6, 0.7 + R() * 0.7]);
  }
  instanced(gg, gm, tufts, { tint: c => c.setHSL(0.2 + R() * 0.06, 0.35 + R() * 0.2, 0.5 + R() * 0.2) });
}
// Cerros lejanos (siluetas) para el horizonte
function buildFar() {
  // Tres cordilleras con bruma: la base se funde con el horizonte y la cresta es más oscura
  const ridge = (r, base, amp, top, low, seed, n = 220) => {
    const R = rng(seed), ph = [R() * 6, R() * 6, R() * 6, R() * 6], rows = 5;
    const hAt = a => base + amp * Math.max(0.05, 0.5 + 0.28 * Math.sin(a * 3 + ph[0]) + 0.17 * Math.sin(a * 7 + ph[1]) + 0.1 * Math.sin(a * 17 + ph[2]) + 0.05 * Math.sin(a * 41 + ph[3]));
    const pos = [], col = [], cT = new THREE.Color(top), cL = new THREE.Color(low), c = new THREE.Color();
    const sun = Math.atan2(W.sunDir.z, W.sunDir.x);
    for (let i = 0; i <= n; i++) {
      const a = i / n * Math.PI * 2, h = hAt(a), lit = 0.5 + 0.5 * Math.cos(a - sun);
      for (let k = 0; k <= rows; k++) {
        const t = k / rows, rr = r - t * r * 0.06;
        pos.push(Math.cos(a) * rr, -6 + (h + 6) * Math.pow(t, 0.8), Math.sin(a) * rr);
        c.copy(cL).lerp(cT, Math.pow(t, 1.4)); c.lerp(cL, lit * 0.35 * t); col.push(c.r, c.g, c.b);
      }
    }
    const idx = [];
    for (let i = 0; i < n; i++) for (let k = 0; k < rows; k++) { const p = i * (rows + 1) + k, q = p + rows + 1; idx.push(p, q, p + 1, p + 1, q, q + 1); }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide, fog: false }));
    m.renderOrder = -1; W.scene.add(m);
  };
  ridge(700, 70, 210, 0x6d6a8c, 0xf0b088, 4);
  ridge(470, 25, 95, 0x5d5c55, 0xe0a47c, 6);
  ridge(300, 6, 38, 0x4f5a38, 0xb99a6c, 9, 160);
}
