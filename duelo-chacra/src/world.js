'use strict';
// Duelo en la Chacra: mundo 3D. Render, cielo de atardecer, luz, terreno con mezcla de texturas
// (pasto, tierra y surcos con una máscara), y utilidades para armar el mapa. Todo lo estático se junta
// por material al final (pocas llamadas de dibujo para que vaya fluido en una Chromebook).

const W = {
  renderer: null, scene: null, camera: null, vmScene: null, vmCam: null,
  colliders: [], ladders: [], hitMeshes: [], statics: [], tex: {}, M: {}, cv: {},
  windU: { value: 0 }, sunDir: new THREE.Vector3(-0.62, 0.3, -0.42).normalize(), q: null, qName: 'media',
};
const QUALITY = {
  baja: { pr: 0.7, shadow: 1024, grass: 0.3, aniso: 2, aa: false, cornShadow: false, tree: 1 },
  media: { pr: 1, shadow: 2048, grass: 0.65, aniso: 4, aa: true, cornShadow: true, tree: 1 },
  alta: { pr: 1.5, shadow: 4096, grass: 1, aniso: 8, aa: true, cornShadow: true, tree: 2 },
};
const PERF = { ema: 1 / 60, t: 0, scale: 1 };
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const lerp = (a, b, t) => a + (b - a) * t;
function rng(seed) { let s = seed >>> 0 || 1; return () => (s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296; }

function initWorld(canvas, qName) {
  W.qName = qName; W.q = QUALITY[qName];
  const r = new THREE.WebGLRenderer({ canvas, antialias: W.q.aa, powerPreference: 'high-performance' });
  r.outputColorSpace = THREE.SRGBColorSpace;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0;
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.autoClear = false;
  W.renderer = r;
  W.scene = new THREE.Scene();
  W.camera = new THREE.PerspectiveCamera(75, 1, 0.05, 1200);
  W.scene.add(W.camera);
  W.vmScene = new THREE.Scene();
  W.vmCam = new THREE.PerspectiveCamera(54, 1, 0.01, 10);
  W.vmScene.add(W.vmCam);

  makeSky();
  // Luz de atardecer: sol bajo y anaranjado, cielo azulado y rebote cálido del suelo
  W.hemi = new THREE.HemisphereLight(0xa9c0ec, 0x6e5a3c, 0.85);
  W.sun = new THREE.DirectionalLight(0xffc08a, 3.1);
  W.sun.position.copy(W.sunDir).multiplyScalar(90);
  W.sun.castShadow = true;
  const sc = W.sun.shadow.camera; sc.left = -62; sc.right = 62; sc.top = 62; sc.bottom = -62; sc.near = 5; sc.far = 220;
  W.sun.shadow.mapSize.set(W.q.shadow, W.q.shadow);
  W.sun.shadow.bias = -0.0004; W.sun.shadow.normalBias = 0.04;
  W.scene.add(W.hemi, W.sun, W.sun.target);
  W.scene.fog = new THREE.Fog(0xdca27a, 70, 360);
  // La misma luz para el arma en primer plano
  W.vmHemi = new THREE.HemisphereLight(0xb9cdf0, 0x8a7050, 1.5); W.vmScene.add(W.vmHemi);
  const vs = new THREE.DirectionalLight(0xffc08a, 2.8); vs.position.copy(W.sunDir); W.vmSun = vs; W.vmScene.add(vs);
  // Destello de los disparos y de las explosiones
  W.flash = new THREE.PointLight(0xffb060, 0, 14, 2); W.scene.add(W.flash);
  W.vmFlash = new THREE.PointLight(0xffb060, 0, 3, 2); W.vmScene.add(W.vmFlash);
  W.boom = new THREE.PointLight(0xff8a30, 0, 30, 2); W.scene.add(W.boom);

  makeTextures();
  makeEnvMap();
  buildMap();
  bakeStatics();
  resizeWorld();
}

function resizeWorld() {
  const w = window.innerWidth, h = window.innerHeight;
  W.renderer.setPixelRatio(Math.min(W.q.pr, window.devicePixelRatio || 1) * PERF.scale);
  W.renderer.setSize(w, h, false);
  W.camera.aspect = W.vmCam.aspect = w / h;
  W.camera.updateProjectionMatrix(); W.vmCam.updateProjectionMatrix();
}
// Resolución dinámica: si va a menos de ~45 FPS se dibuja con menos píxeles (hasta la mitad)
function adaptResolution(rawDt) {
  if (!(rawDt > 0) || document.hidden) return;
  rawDt = Math.min(rawDt, 0.5);
  PERF.ema += (rawDt - PERF.ema) * 0.05; PERF.t += rawDt;
  if (PERF.t < 2) return;
  PERF.t = 0;
  const prev = PERF.scale;
  if (PERF.ema > 1 / 45 && PERF.scale > 0.5) PERF.scale = Math.max(0.5, PERF.scale - 0.1);
  else if (PERF.ema < 1 / 57 && PERF.scale < 1) PERF.scale = Math.min(1, PERF.scale + 0.05);
  if (PERF.scale !== prev) resizeWorld();
}

/* ---------- cielo ---------- */
const SKY_VERT = 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position.z = gl_Position.w; }';
const SKY_FRAG = `uniform vec3 sunDir; uniform float time; varying vec3 vP;
  float h21(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
  float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
    return mix(mix(h21(i),h21(i+vec2(1,0)),f.x), mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x), f.y); }
  float fbm(vec2 p){ float v=0.0, a=0.5; for(int i=0;i<4;i++){ v+=a*n2(p); p*=2.03; a*=0.5; } return v; }
  void main(){
    vec3 d = normalize(vP);
    float h = d.y;
    vec3 zen = vec3(0.13,0.2,0.42), mid = vec3(0.55,0.5,0.62), hor = vec3(1.0,0.62,0.36), low = vec3(0.55,0.42,0.36);
    vec3 c = h > 0.0 ? mix(mix(hor, mid, smoothstep(0.0,0.18,h)), zen, smoothstep(0.15,0.7,h)) : mix(hor, low, smoothstep(0.0,-0.15,h));
    float sd = max(dot(d, sunDir), 0.0);
    c += vec3(1.0,0.55,0.25) * pow(sd, 8.0) * 0.55 + vec3(1.0,0.8,0.5) * pow(sd, 60.0) * 0.6;
    c = mix(c, vec3(1.0,0.93,0.75) * 3.2, smoothstep(0.9993, 0.9997, sd));
    if (h > 0.0) {
      vec2 uv = d.xz / (h + 0.18) * 1.6 + vec2(time * 0.004, 0.0);
      float cl = smoothstep(0.52, 0.8, fbm(uv * 1.3)) * smoothstep(0.0, 0.12, h) * (1.0 - smoothstep(0.35, 0.8, h));
      vec3 cc = mix(vec3(0.62,0.42,0.5), vec3(1.0,0.66,0.42), pow(sd, 3.0) * 0.9 + 0.2);
      c = mix(c, cc, cl * 0.85);
    }
    gl_FragColor = vec4(c, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }`;
function makeSky() {
  W.skyU = { sunDir: { value: W.sunDir }, time: { value: 0 } };
  W.skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: W.skyU, vertexShader: SKY_VERT, fragmentShader: SKY_FRAG });
  W.sky = new THREE.Mesh(new THREE.SphereGeometry(1000, 32, 16), W.skyMat);
  W.sky.frustumCulled = false; W.sky.renderOrder = -1;
  W.scene.add(W.sky);
}
// Reflejos del cielo para metal, vidrio y pintura
function makeEnvMap() {
  const s = new THREE.Scene();
  const m = new THREE.Mesh(new THREE.SphereGeometry(100, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: W.skyU, vertexShader: SKY_VERT, fragmentShader: SKY_FRAG }));
  s.add(m);
  const g = new THREE.Mesh(new THREE.CircleGeometry(90, 24).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x4a4430 }));
  g.position.y = -2; s.add(g);
  const pm = new THREE.PMREMGenerator(W.renderer);
  W.scene.environment = pm.fromScene(s, 0.03).texture;
  W.vmScene.environment = W.scene.environment;
  pm.dispose();
}

/* ---------- texturas y materiales ---------- */
function loadTex(name, srgb) {
  const t = new THREE.TextureLoader().load(TEX_DATA[name]);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.anisotropy = W.q.aniso;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
// Material con textura real (color + relieve). Las UV de las piezas ya vienen en metros.
function texMat(key, name, o = {}) {
  if (W.M[key]) return W.M[key];
  const m = new THREE.MeshStandardMaterial({
    map: W.tex[name] || (W.tex[name] = loadTex(name, true)),
    normalMap: W.tex[name + '_n'] || (W.tex[name + '_n'] = loadTex(name + '_n', false)),
    normalScale: new THREE.Vector2(o.ns || 1, o.ns || 1),
    color: o.color !== undefined ? o.color : 0xffffff, roughness: o.rough ?? 0.9, metalness: o.metal ?? 0,
    envMapIntensity: o.env ?? 0.4, side: o.side || THREE.FrontSide,
  });
  m.userData.surf = o.surf || 'tierra';
  return (W.M[key] = m);
}
function plainMat(key, color, o = {}) {
  if (W.M[key]) return W.M[key];
  const m = new THREE.MeshStandardMaterial(Object.assign({ color, roughness: 0.85, metalness: 0, envMapIntensity: 0.4 }, o.p || {}));
  m.userData.surf = o.surf || 'madera';
  return (W.M[key] = m);
}
function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = W.q.aniso;
  return t;
}
function makeTextures() {
  const R = rng(11);
  // Hoja de maíz (larga y angosta, con nervadura)
  W.cv.leaf = canvasTex(64, 256, (x, w, h) => {
    x.clearRect(0, 0, w, h);
    const g = x.createLinearGradient(0, 0, w, 0); g.addColorStop(0, '#4f7a25'); g.addColorStop(0.5, '#7fae3c'); g.addColorStop(1, '#4b7322');
    x.fillStyle = g; x.beginPath(); x.moveTo(w / 2, 0); x.quadraticCurveTo(w, h * 0.35, w * 0.62, h); x.lineTo(w * 0.38, h); x.quadraticCurveTo(0, h * 0.35, w / 2, 0); x.fill();
    x.strokeStyle = 'rgba(220,235,160,.55)'; x.lineWidth = 2; x.beginPath(); x.moveTo(w / 2, 4); x.lineTo(w / 2, h); x.stroke();
    for (let i = 0; i < 300; i++) { x.fillStyle = `rgba(${R() > .5 ? '255,255,200' : '20,40,0'},${R() * .12})`; x.fillRect(R() * w, R() * h, 1, 3); }
    // franja inferior sólida para el tallo
    x.fillStyle = '#6f9a35'; x.fillRect(w * 0.4, h - 8, w * 0.2, 8);
  });
  // Mata de pasto (hojitas con transparencia)
  W.cv.grass = canvasTex(128, 64, (x, w, h) => {
    x.clearRect(0, 0, w, h);
    for (let i = 0; i < 46; i++) {
      const bx = 4 + R() * (w - 8), lean = (R() - 0.5) * 18, bh = h * (0.45 + R() * 0.55);
      const c = 70 + R() * 60 | 0;
      x.strokeStyle = `rgb(${c * 0.75 | 0},${c + 40 | 0},${c * 0.35 | 0})`; x.lineWidth = 1.5 + R() * 1.5;
      x.beginPath(); x.moveTo(bx, h); x.quadraticCurveTo(bx + lean * 0.3, h - bh * 0.6, bx + lean, h - bh); x.stroke();
    }
  });
  // Follaje (árboles y arbustos)
  W.cv.foliage = canvasTex(256, 256, (x, w, h) => {
    x.fillStyle = '#3f6a24'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) {
      const v = R(); x.fillStyle = v > 0.7 ? 'rgba(150,190,80,.55)' : v > 0.35 ? 'rgba(90,140,50,.5)' : 'rgba(25,50,15,.6)';
      x.beginPath(); x.ellipse(R() * w, R() * h, 2 + R() * 5, 1.5 + R() * 3, R() * 3, 0, 7); x.fill();
    }
  });
  // Piedra de la pirca
  W.cv.stone = canvasTex(128, 128, (x, w, h) => {
    x.fillStyle = '#7d7468'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 1500; i++) { const v = R(); x.fillStyle = `rgba(${v > .5 ? '220,210,190' : '30,25,20'},${R() * .25})`; x.fillRect(R() * w, R() * h, 1 + R() * 3, 1 + R() * 3); }
    for (let i = 0; i < 30; i++) { x.fillStyle = `rgba(120,140,80,${R() * .35})`; x.beginPath(); x.arc(R() * w, R() * h, 2 + R() * 6, 0, 7); x.fill(); }
  });
  // Pintura de auto (se mezcla con óxido)
  W.M.glass = new THREE.MeshStandardMaterial({ color: 0x1c2630, roughness: 0.08, metalness: 0.3, envMapIntensity: 1.2, transparent: true, opacity: 0.82 });
  W.M.glass.userData.surf = 'metal';
  W.M.rubber = plainMat('rubber', 0x1a1a1a, { surf: 'metal', p: { roughness: 0.95 } });
  W.M.chrome = plainMat('chrome', 0x9a9a98, { surf: 'metal', p: { roughness: 0.3, metalness: 0.9, envMapIntensity: 1 } });
  W.M.darkWood = texMat('darkWood', 'madera', { color: 0x6a4a30, surf: 'madera' });
  W.M.water = new THREE.MeshStandardMaterial({ color: 0x3a5a5c, roughness: 0.05, metalness: 0.2, envMapIntensity: 1.3 }); W.M.water.userData.surf = 'agua';
}

/* ---------- viento (pasto, maíz, follaje) ---------- */
function windPatch(m, amp, pow = 2) {
  m.onBeforeCompile = sh => {
    sh.uniforms.uTime = W.windU;
    sh.vertexShader = 'uniform float uTime;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      #ifdef USE_INSTANCING
        vec3 wo = instanceMatrix[3].xyz;
      #else
        vec3 wo = vec3(0.0);
      #endif
      float hh = pow(max(position.y, 0.0), ${pow.toFixed(1)});
      float ph = uTime * 1.6 + wo.x * 0.31 + wo.z * 0.23;
      transformed.x += (sin(ph) * 0.7 + sin(ph * 2.3 + 1.0) * 0.3) * hh * ${amp.toFixed(3)};
      transformed.z += cos(ph * 0.8) * hh * ${(amp * 0.6).toFixed(3)};`);
  };
  m.customProgramCacheKey = () => 'wind' + amp + pow;
}

/* ---------- geometría ---------- */
// Caja con las UV en metros (la textura se repite cada `tile` metros)
function boxGeo(w, h, d, tile = 1) {
  const g = new THREE.BoxGeometry(w, h, d);
  const uv = g.attributes.uv, dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let i = 0; i < 4; i++) { const k = f * 4 + i; uv.setXY(k, uv.getX(k) * dims[f][0] / tile, uv.getY(k) * dims[f][1] / tile); }
  return g;
}
function cylGeo(rt, rb, h, seg = 12, tile = 1, open = false) {
  const g = new THREE.CylinderGeometry(rt, rb, h, seg, 1, open);
  const uv = g.attributes.uv, circ = Math.PI * (rt + rb);
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * circ / tile, uv.getY(i) * h / tile);
  return g;
}
// Colisionador: caja girada (en planta) con altura. Sirve para chocar, pisar y subir escalones.
function addCol(x, z, hx, hz, rot, y0, y1, extra) {
  const c = Object.assign({ x, z, hx, hz, c: Math.cos(rot), s: Math.sin(rot), y0, y1, on: true }, extra || {});
  W.colliders.push(c); return c;
}
const _m4 = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _v = new THREE.Vector3(), _s = new THREE.Vector3(1, 1, 1);
function pushStatic(geo, mat, matrix, noShadow) { W.statics.push({ geo, mat, m: matrix.clone(), noShadow }); }
// Pieza estática: y es la base. Se junta con las demás de su material al final.
function box(mat, w, h, d, x, y, z, rot = 0, o = {}) {
  const g = boxGeo(w, h, d, o.tile || 1);
  _m4.compose(_v.set(x, y + h / 2, z), _q.setFromEuler(_e.set(o.rx || 0, rot, o.rz || 0)), _s.set(1, 1, 1));
  pushStatic(g, mat, _m4, o.noShadow);
  if (o.solid !== false) addCol(x, z, w / 2, d / 2, rot, y, y + h, o.col);
}
function cyl(mat, r, h, x, y, z, o = {}) {
  const g = cylGeo(o.rt ?? r, r, h, o.seg || 12, o.tile || 1);
  _m4.compose(_v.set(x, y + h / 2, z), _q.setFromEuler(_e.set(o.rx || 0, o.ry || 0, o.rz || 0)), _s.set(1, 1, 1));
  pushStatic(g, mat, _m4, o.noShadow);
  if (o.solid) addCol(x, z, r * 0.85, r * 0.85, 0, y, y + h);
}
// Pieza armada en un grupo (autos, tractor...): se pasan sus mallas al conjunto estático
function groupStatic(grp) {
  grp.updateMatrixWorld(true);
  grp.traverse(o => { if (o.isMesh) pushStatic(o.geometry, o.material, o.matrixWorld, o.userData.noShadow); });
}
function mergeGeos(items) {
  const parts = []; let n = 0, hasColor = false;
  for (const it of items) {
    const g = it.geo.index ? it.geo.toNonIndexed() : it.geo.clone();
    g.applyMatrix4(it.m);
    if (!g.attributes.normal) g.computeVertexNormals();
    if (g.attributes.color) hasColor = true;
    parts.push(g); n += g.attributes.position.count;
  }
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), col = hasColor ? new Float32Array(n * 3).fill(1) : null;
  let o = 0;
  for (const g of parts) {
    const c = g.attributes.position.count;
    pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3);
    if (g.attributes.uv) uv.set(g.attributes.uv.array, o * 2);
    if (col && g.attributes.color) col.set(g.attributes.color.array, o * 3);
    o += c; g.dispose();
  }
  const r = new THREE.BufferGeometry();
  r.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  r.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  r.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  if (col) r.setAttribute('color', new THREE.BufferAttribute(col, 3));
  r.computeBoundingBox(); r.computeBoundingSphere();
  return r;
}
function bakeStatics() {
  const groups = new Map();
  for (const s of W.statics) {
    const k = s.mat.uuid + (s.noShadow ? 'n' : '');
    if (!groups.has(k)) groups.set(k, { mat: s.mat, noShadow: s.noShadow, items: [] });
    groups.get(k).items.push(s);
  }
  for (const g of groups.values()) {
    const mesh = new THREE.Mesh(mergeGeos(g.items), g.mat);
    mesh.castShadow = !g.noShadow && !g.mat.transparent; mesh.receiveShadow = true;
    mesh.matrixAutoUpdate = false; mesh.updateMatrix();
    mesh.userData.surf = g.mat.userData.surf;
    W.scene.add(mesh); W.hitMeshes.push(mesh);
  }
  W.statics.length = 0;
}
// Pieza con varias copias (vegetación, piedras)
function instanced(geo, mat, list, o = {}) {
  const im = new THREE.InstancedMesh(geo, mat, list.length);
  const col = new THREE.Color();
  list.forEach((t, i) => {
    _m4.compose(_v.set(t[0], t[1], t[2]), _q.setFromEuler(_e.set(t[5] || 0, t[3] || 0, t[6] || 0)), _s.set(t[4] * (t[7] || 1), t[4] * (t[8] || 1), t[4] * (t[7] || 1)));
    im.setMatrixAt(i, _m4);
    if (o.tint) { o.tint(col, i); im.setColorAt(i, col); }
  });
  im.castShadow = !!o.shadow; im.receiveShadow = o.receive !== false;
  if (o.depth) im.customDepthMaterial = o.depth;
  W.scene.add(im);
  return im;
}
