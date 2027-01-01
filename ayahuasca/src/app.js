// Página y recorrido 3D. La luz viene horneada desde Blender: aquí sólo se dibuja, así va fluido en el celular.
import * as T from 'three';
const D = window.DATOS, P = D.plano, $ = s => document.querySelector(s), quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rad = Math.PI / 180, cuartos = Object.fromEntries(P.cuartos.map(c => [c.id, c])), V3 = (x, y, z) => new T.Vector3(x, z, -y);
const limite = (v, a, b) => Math.min(b, Math.max(a, v)), giroCorto = a => Math.atan2(Math.sin(a), Math.cos(a));

/* ---------- plano: por dónde se puede caminar ---------- */
const RADIO = .27;
function suelo(x, y, z) {
  let h = -9;
  for (const s of P.suelos) {
    let k = s.z;
    if (s.arco) { const [cx, cy, r0, r1, a0, a1] = s.arco, r = Math.hypot(x - cx, y - cy); if (r < r0 || r > r1) continue; let a = Math.atan2(y - cy, x - cx) / rad; while (a < a0) a += 360; while (a >= a0 + 360) a -= 360; if (a > a1) continue; if (s.z2 !== undefined) k += (s.z2 - s.z) * (a - a0) / (a1 - a0); }
    else { const [a, b, c, d] = s.caja; if (x < a || x > c || y < b || y > d) continue; }
    if (k <= z + .5 && k > h) h = k;
  }
  return h;
}
const MUROS = P.muros.map(m => { const L = Math.hypot(m.a[0] - m.de[0], m.a[1] - m.de[1]); return { z: 0, ...m, L, ux: (m.a[0] - m.de[0]) / L, uy: (m.a[1] - m.de[1]) / L, g: (m.g ?? P.grosor) / 2 }; });
const BULTOS = [...P.muebles.filter(m => m.r).map(m => [m.en[0], m.en[1], m.r, m.z || 0]), ...P.plantas.map(p => [p.en[0], p.en[1], .25, p.en[2]])];
function empuja(p, ax, ay, bx, by, r) {
  const dx = bx - ax, dy = by - ay, l = dx * dx + dy * dy || 1e-9, t = limite(((p.x - ax) * dx + (p.y - ay) * dy) / l, 0, 1), ex = p.x - ax - dx * t, ey = p.y - ay - dy * t, d = Math.hypot(ex, ey);
  if (d < r && d > 1e-6) { p.x += ex / d * (r - d); p.y += ey / d * (r - d); }
}
function choca(p) {
  for (let v = 0; v < 2; v++) {
    for (const m of MUROS) {
      if (m.z > p.z + 1.6 || m.z + m.alto < p.z + .3) continue;
      const pasos = (m.vanos || []).filter(o => ['paso', 'puerta', 'vaiven'].includes(o.tipo) && o.z < p.z + .4 && o.z + o.h > p.z + 1.7).sort((a, b) => a.en - b.en); let s = 0;
      for (const o of [...pasos, null]) { const i = s + (s ? m.g : 0), j = o ? o.en - o.w / 2 - m.g : m.L; if (j > i) empuja(p, m.de[0] + m.ux * i, m.de[1] + m.uy * i, m.de[0] + m.ux * j, m.de[1] + m.uy * j, RADIO + m.g); if (o) s = o.en + o.w / 2; }
    }
    for (const b of P.vallas) {
      const dx = b.a[0] - b.de[0], dy = b.a[1] - b.de[1], t = limite(((p.x - b.de[0]) * dx + (p.y - b.de[1]) * dy) / (dx * dx + dy * dy), 0, 1), z0 = b.z + (b.z2 - b.z) * t, z1 = z0 + (b.alto + ((b.alto2 ?? b.alto) - b.alto) * t);
      if (p.z + 1.6 > z0 && p.z + .15 < z1) empuja(p, ...b.de, ...b.a, RADIO);
    }
    if (p.z > -.3) for (const [a, b, c, d, r] of P.bloques) empuja(p, a, b, c, d, r + RADIO * .8);
    for (const [x, y, r, z] of BULTOS) if (Math.abs(z - p.z) < 1) empuja(p, x, y, x + 1e-5, y, r + RADIO * .8);
  }
}
const cuartoEn = (x, y, z) => { for (const c of P.cuartos) if (z >= c.z[0] - .4 && z < c.z[1] - 1 && (c.partes || [c.caja]).some(([a, b, d, e]) => x >= a && x <= d && y >= b && y <= e)) return c.id; return null; };
const ATRAS = { sofa: [0, -.44], cuero: [0, -.5], trepador: [0, -.5], esquinero: [-1.25, -.5] };   // dónde queda la persona dentro de cada mueble
const ASIENTOS = P.muebles.filter(m => m.asiento).map(m => { const [a, b] = ATRAS[m.t] || [0, 0], u = a + (m.dx || 0), g = (m.giro || 0) * rad; return { n: m.asiento, q: m.q, x: m.en[0] + Math.cos(g) * u - Math.sin(g) * b, y: m.en[1] + Math.sin(g) * u + Math.cos(g) * b, z: 0, ojo: m.ojo || 1.17, ve: m.ve ?? (m.giro || 0) + 180 }; });

/* ---------- escena ---------- */
const lienzo = $('#lienzo'), R = new T.WebGLRenderer({ canvas: lienzo, antialias: true, powerPreference: 'high-performance' }), E = new T.Scene(), cam = new T.PerspectiveCamera(70, 1, .06, 90);
R.toneMapping = T.AgXToneMapping; R.toneMappingExposure = D.expo || 1.5; cam.rotation.order = 'YXZ';
const u8 = b => Uint8Array.from(atob(b), c => c.charCodeAt(0)), tex = {};
const imagen = (n, tipo) => tex[n] ||= new Promise((ok, mal) => { const i = new Image(); i.onload = () => { const t = new T.Texture(i); t.wrapS = t.wrapT = tipo === 'lm' ? T.ClampToEdgeWrapping : T.RepeatWrapping; t.colorSpace = tipo === 'n' ? T.NoColorSpace : T.SRGBColorSpace; t.anisotropy = tipo === 'lm' ? 1 : 8; if (tipo === 'lm' || n === 'paleta') { t.generateMipmaps = false; t.minFilter = T.LinearFilter; } if (n === 'paleta') t.magFilter = T.NearestFilter; t.needsUpdate = true; ok(t); }; i.onerror = mal; i.src = D.img[n]; });
const grande = c => (c.partes || [c.caja]).reduce((a, b) => (b[2] - b[0]) * (b[3] - b[1]) > (a[2] - a[0]) * (a[3] - a[1]) ? b : a);
const caja = (q, def) => { const c = cuartos[q], b = grande(c); return c.aire ? def : [new T.Vector3(b[0], c.z[0], -b[3]), new T.Vector3(b[2], c.z[1], -b[1])]; };
const TINTE = s => { s.vertexShader = s.vertexShader.replace('#include <color_vertex>', '#ifdef USE_COLOR_ALPHA\nvColor = vec4( pow( color.rgb, vec3( 2.2 ) ), 1. );\n#endif'); }, viento = { value: 0 };
// cómo se armó: una onda sale de la persona y pasa del plano a la maqueta y de ahí a los materiales reales
const onda = { value: 99 }, centro = { value: new T.Vector3() };
const ARMA = (real, barro) => `
  if ( onda < 98. ) {
    vec3 nM = abs( normalize( cross( dFdx( vMundo ), dFdy( vMundo ) ) ) ), q2 = vMundo * 2., gr = abs( fract( q2 - .5 ) - .5 ) / max( fwidth( q2 ), vec3( 1e-4 ) ) + step( .8, nM ) * 99., g2 = abs( fract( vMundo * .5 - .5 ) - .5 ) / max( fwidth( vMundo * .5 ), vec3( 1e-4 ) ) + step( .8, nM ) * 99.;
    float li = ( 1. - clamp( min( gr.x, min( gr.y, gr.z ) ), 0., 1. ) ) * .35 + 1. - clamp( min( g2.x, min( g2.y, g2.z ) ) * .6, 0., 1. ), dd = distance( vMundo, centro );
    vec3 azul = vec3( .012, .035, .1 ) * ( .6 + nM.y + nM.x * .5 ) + vec3( .2, .42, .8 ) * li * exp( - dd * .08 );
    ${real} = mix( azul, mix( ${barro}, ${real}, smoothstep( onda - 5.2, onda - 5.6, dd ) ), smoothstep( onda, onda - .25, dd ) ) + vec3( 1., .32, .55 ) * ( smoothstep( .09, 0., abs( dd - onda ) ) + smoothstep( .09, 0., abs( dd - onda + 5.4 ) ) * .8 );
  }`;
const REFLEJO = T.ShaderChunk.envmap_physical_pars_fragment.replace('vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );', `
  if ( cajaA.x < cajaB.x ) { vec3 rA = ( cajaB - vMundo ) / reflectVec, rB = ( cajaA - vMundo ) / reflectVec; vec3 rM = max( rA, rB ); float k = min( min( rM.x, rM.y ), rM.z ); reflectVec = vMundo + reflectVec * max( k, 0. ) - foco; }
  vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );`);
function hornear(m, l, q, es) {
  const [a, b] = caja(q, [new T.Vector3(1, 0, 0), new T.Vector3(0, 0, 0)]);
  m.defines = { ...m.defines, ['LUZ_' + l]: 1 }; m.userData.u = { cajaA: { value: a }, cajaB: { value: b }, foco: { value: new T.Vector3() }, esc: { value: new T.Vector3(...es) } };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, m.userData.u); TINTE(s);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMundo; uniform vec3 esc;\n#ifdef LUZ_v\nattribute vec3 luz; varying vec3 vLuz;\n#endif').replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nobjectNormal *= esc;').replace('#include <project_vertex>', `#include <project_vertex>\nvMundo = ( modelMatrix * vec4( transformed, 1. ) ).xyz;\n#ifdef LUZ_v\nvLuz = pow( luz, vec3( 2.2 ) ) * ${D.casa.kl.toFixed(1)};\n#endif`);
    s.uniforms.onda = onda; s.uniforms.centro = centro;
    s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', ARMA('outgoingLight', 'irradiance * .2') + '\n#include <opaque_fragment>').replace('#include <common>', '#include <common>\nvarying vec3 vMundo; uniform vec3 cajaA, cajaB, foco, centro; uniform float onda;\n#ifdef LUZ_v\nvarying vec3 vLuz;\n#endif').replace('#include <envmap_physical_pars_fragment>', REFLEJO).replace('#include <emissivemap_fragment>', '#ifdef BRILLO\ntotalEmissiveRadiance += diffuseColor.rgb * BRILLO;\n#endif').replace('#include <lights_fragment_maps>', `
      #ifdef LUZ_v
        vec3 horno = vLuz;
      #else
        vec3 horno = texture2D( lightMap, vLightMapUv ).rgb * ${D.casa.kl.toFixed(1)};
      #endif
      horno *= max( .25, 1. + 1.3 * dot( normal - nonPerturbedNormal, normalize( ( viewMatrix * vec4( .25, 1., .2, 0. ) ).xyz ) ) );   // relieve de costuras y tablas
      #ifdef TERCIOPELO
        horno *= 1. + 1.1 * pow( 1. - clamp( dot( normal, geometryViewDir ), 0., 1. ), 2.5 );
      #endif
      irradiance = horno * PI;
      #ifdef USE_ENVMAP
        radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness ) * clamp( dot( horno, vec3( .9 ) ) + .12, 0., 1. );
      #endif`);
  };
  m.customProgramCacheKey = () => 'horno' + l + (m.defines.BRILLO || '') + (m.defines.TERCIOPELO || '');
}
const materiales = [];
async function armar(avance) {
  const flujo = new Blob([u8(D.bin)]).stream().pipeThrough(new DecompressionStream('deflate-raw')), buf = await new Response(flujo).arrayBuffer(); avance(.35);
  const lm = await imagen('lm', 'lm'); lm.channel = 1; avance(.5); let k = 0;
  const M = D.casa.materiales, n = Object.values(M).flatMap(m => [m.t && [m.t, 't'], m.n && [m.n, 'n']]).filter(Boolean); await Promise.all(n.map(([a, b]) => imagen(a, b).then(() => avance(.5 + .3 * ++k / n.length))));
  for (const g of D.casa.mallas) {
    const d = M[g.m], G = new T.BufferGeometry(), at = (o, C, w, norm) => new T.BufferAttribute(new C(buf, o, g.n * w), w, norm);
    G.setAttribute('position', at(g.p, Uint16Array, 4, true)); G.setAttribute('normal', at(g.nn, Int8Array, 4, true)); if (g.u !== undefined) G.setAttribute('uv', at(g.u, Uint16Array, 2, true)); if (g.t !== undefined) G.setAttribute('color', at(g.t, Uint8Array, 4, true));
    if (g.l === 'v') G.setAttribute('luz', at(g.e, Uint8Array, 4, true)); if (g.l === 'm') G.setAttribute('uv1', at(g.e, Uint16Array, 2, true));
    G.setIndex(new T.BufferAttribute(new (g.g ? Uint32Array : Uint16Array)(buf, g.x, g.i), 1)); G.boundingSphere = new T.Sphere(new T.Vector3(.5, .5, .5), .8661);
    const c = new T.Color(d.c || '#fff'), lado = d.doble || d.vidrio ? T.DoubleSide : T.FrontSide, comun = { side: lado, vertexColors: g.t !== undefined, alphaTest: d.a ? .5 : 0 }; let m; if (d.b) c.multiplyScalar(d.b);
    const mapa = async (nom, esc) => { const t = (await imagen(nom)).clone(); t.repeat.set(esc, esc); t.needsUpdate = true; return t; };
    if (d.e) {
      m = new T.MeshBasicMaterial({ color: c.multiplyScalar(d.e), toneMapped: !d.foto, ...comun }); const mece = g.m === 'flecos' && !quieto;
      m.onBeforeCompile = s => { TINTE(s); s.uniforms.onda = onda; s.uniforms.centro = centro; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMundo;').replace('#include <project_vertex>', '#include <project_vertex>\nvMundo = ( modelMatrix * vec4( transformed, 1. ) ).xyz;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vMundo; uniform vec3 centro; uniform float onda;').replace('#include <opaque_fragment>', ARMA('outgoingLight', 'vec3( .75 )') + '\n#include <opaque_fragment>'); if (mece) { s.uniforms.viento = viento; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float viento;').replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed.xz += ( 1. - position.y ) * .0045 * sin( viento * 1.4 + position.zx * 26. + position.y * 3. );'); } }; m.customProgramCacheKey = () => 'luz' + mece;
    }
    else if (d.vidrio) m = new T.MeshStandardMaterial({ color: 0x0c1418, roughness: .04, transparent: true, opacity: .09, depthWrite: false, side: lado });
    else { m = new T.MeshStandardMaterial({ color: c, roughness: d.r, metalness: d.k || 0, ...comun }); m.defines = { ...m.defines, ...(d.v && { TERCIOPELO: 1 }), ...(d.e2 && { BRILLO: d.e2.toFixed(2) }) }; if (g.l === 'm') m.lightMap = lm; hornear(m, g.l, g.q, g.es); }
    if (d.t) m.map = await mapa(d.t, g.eu); if (d.n && m.normalMap !== undefined) { m.normalMap = await mapa(d.n, g.eu); m.normalScale.set(.8, .8); }
    const o = new T.Mesh(G, m); o.position.set(...g.lo); o.scale.set(...g.es); o.updateMatrix(); o.matrixAutoUpdate = false; if (d.vidrio) o.renderOrder = 2; E.add(o);
    materiales.push({ m, q: g.q, d }); (MALLAS[g.q] ||= []).push(o);
  }
  const cielo = new T.Mesh(new T.SphereGeometry(80, 24, 16), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 d;float h(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}void main(){float y=max(d.y,0.);vec3 c=mix(vec3(.62,.36,.3),vec3(.2,.27,.55),smoothstep(0.,.3,y));c=mix(c,vec3(.045,.085,.27),smoothstep(.22,.9,y));vec3 g=floor(d*150.);c+=step(.9985,h(g))*smoothstep(.3,.7,y)*.4;gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' })); E.add(cielo);
  const H = D.casa.halos, hp = new Float32Array(H.length * 3), hs = new Float32Array(H.length); H.forEach(([x, y, z, s], i) => { hp.set([x, z, -y], i * 3); hs[i] = s; }); const hg = new T.BufferGeometry(); hg.setAttribute('position', new T.BufferAttribute(hp, 3)); hg.setAttribute('t', new T.BufferAttribute(hs, 1));
  halos = new T.Points(hg, new T.ShaderMaterial({ uniforms: { alto: { value: 800 } }, transparent: true, depthWrite: false, blending: T.AdditiveBlending, vertexShader: 'attribute float t;uniform float alto;varying float f;void main(){vec4 p=modelViewMatrix*vec4(position,1.);float l=length(p.xyz);f=smoothstep(.3,1.6,l);p.xyz*=max(0.,1.-min(.35,t*.5)/l);gl_Position=projectionMatrix*p;gl_PointSize=min(alto*t*1.5/-p.z,alto*.7);}', fragmentShader: 'varying float f;void main(){float r=length(gl_PointCoord-.5)*2.;float a=pow(max(0.,1.-r),2.6)*.42*f;gl_FragColor=vec4(vec3(1.,.62,.3)*a,1.);}' })); halos.frustumCulled = false; E.add(halos);
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'); x.fillStyle = '#ff7fb2'; x.beginPath(); x.arc(64, 64, 52, 0, 7); x.fill(); x.strokeStyle = '#2a0a14'; x.lineWidth = 8; x.lineCap = x.lineJoin = 'round'; x.beginPath(); x.moveTo(46, 34); x.lineTo(46, 92); x.moveTo(46, 66); x.lineTo(80, 66); x.lineTo(80, 92); x.stroke(); const st = new T.CanvasTexture(cv); st.colorSpace = T.SRGBColorSpace;
  for (const a of ASIENTOS) { const s = new T.Sprite(new T.SpriteMaterial({ map: st, transparent: true, depthWrite: false, toneMapped: false })); s.position.copy(V3(a.x, a.y, a.z + 1.5)); s.scale.setScalar(.26); s.visible = false; a.s = s; E.add(s); }
  // reflejos: cada cuarto se fotografía a sí mismo
  avance(.85); const pm = new T.PMREMGenerator(R), env = {}; halos.visible = false; await new Promise(r => setTimeout(r));
  for (const c of P.cuartos) { const [a, b, d, e] = grande(c), [x, y] = P.web.foto[c.id] || [(a + d) / 2 + .3, (b + e) / 2]; const p = V3(x, y, c.z[0] + 1.7); mostrar([c.id]); env[c.id] = [pm.fromScene(E, .015, .1, 90, { size: 128, position: p }).texture, p]; }
  for (const { m, q, d } of materiales) if (m.isMeshStandardMaterial) { m.envMap = env[q][0]; m.userData.u?.foco.value.copy(env[q][1]); m.envMapIntensity = d.k ? 1.25 : 1; m.needsUpdate = true; }
  mostrar(['jardin']); halos.visible = true; avance(1);
}
const MALLAS = {}, mostrar = ids => { const k = ids.join(); if (mostrar.k === k) return; mostrar.k = k; const v = new Set(ids.flatMap(i => D.casa.ve[i] || [])); for (const q in MALLAS) for (const o of MALLAS[q]) o.visible = v.has(q); };   // sólo se dibuja lo que se alcanza a ver
let halos, listo = false, dentro = false, visible = true, sucio = true;

/* ---------- persona ---------- */
const yo = { x: 0, y: -8, z: -2.35, g: 0, m: 0, ojo: 1.62, vx: 0, vy: 0, paso: 0 }, mando = { x: 0, y: 0 }, teclas = {}; let meta = null, asiento = null, guia = null, aqui = '', girando = null;
const ojo = $('#tour'), cuerpo = document.body, pista = (t, s = 4) => { const p = $('#pista'); p.textContent = t; p.classList.add('v'); clearTimeout(pista.t); pista.t = setTimeout(() => p.classList.remove('v'), s * 1000); };
const tactil = matchMedia('(pointer: coarse)').matches;
function medida() { const r = lienzo.parentElement.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height); if (!w || !h) return; R.setPixelRatio(calidad); R.setSize(w, h, false); cam.aspect = w / h; cam.fov = w < h ? 80 : 62; cam.updateProjectionMatrix(); if (halos) halos.material.uniforms.alto.value = h * calidad; sucio = true; }
let calidad = Math.min(devicePixelRatio || 1, 2);
const funde = f => { const v = $('#fundido'); v.classList.add('v'); setTimeout(() => { f(); setTimeout(() => v.classList.remove('v'), 60); }, quieto ? 0 : 280); };
function pararse() { if (!asiento) return; const a = asiento; asiento = null; cuerpo.classList.remove('sentado'); yo.z = suelo(a.x, a.y, a.z + .2);
  for (let r = .8; r < 3; r += .2) for (const d of [0, .5, -.5, 1, -1, 1.5, -1.5, 2.2, -2.2]) { const g = a.ve * rad + d, x = a.x - Math.sin(g) * r, y = a.y + Math.cos(g) * r, q = { x, y, z: yo.z }; choca(q); if (Math.hypot(q.x - x, q.y - y) < .02 && cuartoEn(x, y, yo.z) === a.q) { yo.x = x; yo.y = y; return; } } }
function irA(id) { const c = cuartos[id]; funde(() => { paraOnda(); asiento = guia = meta = null; cuerpo.classList.remove('sentado', 'guiando'); [yo.x, yo.y] = c.ir; yo.z = suelo(yo.x, yo.y, c.z[0] + .3); yo.g = c.ir[2] * rad; yo.m = c.mira || 0; botones(); }); }
function sentarse(a) { funde(() => { paraOnda(); guia = meta = null; asiento = a; cuerpo.classList.remove('guiando'); cuerpo.classList.add('sentado'); Object.assign(yo, { x: a.x, y: a.y, z: a.z, g: a.ve * rad, m: -.03 }); botones(); pista('Estás en: ' + a.n + '. Arrastra para mirar alrededor.', 4); }); }
function guiar() { funde(() => { paraOnda(); asiento = meta = null; cuerpo.classList.remove('sentado'); cuerpo.classList.add('guiando'); const p = P.recorrido[0].p[0]; Object.assign(yo, { x: p[0], y: p[1], z: suelo(p[0], p[1], 0), g: 0, m: 0 }); guia = { i: 0, j: 0, espera: 0 }; botones(); }); }
function botones() { const s = $('#sentar'), p = $('#parar'); p.hidden = !(asiento || guia); p.textContent = asiento ? 'Levantarme' : 'Seguir por mi cuenta'; if (asiento || guia) s.hidden = true; sucio = true; }
let visto = false;
function armarse() {   // repite la onda desde donde uno está
  onda.value = -1.2; centro.value.copy(V3(yo.x, yo.y, yo.z + 1)); $('#hoja').hidden = true; if (halos) halos.visible = false; armarse.p = -1;
}
const PASOS = [[-9, 'Plano: la cuadrícula es de medio metro'], [1.2, 'Maqueta: los muebles, medidos en las fotos'], [7.2, 'Materiales y luz']];
function paraOnda() { if (onda.value < 98) { onda.value = 99; halos.visible = true; visto = true; } }   // al saltar a otro cuarto se corta
function avanzaOnda(dt) {
  if (onda.value > 98) return; onda.value += dt * (onda.value < 0 ? .75 : 2.3 + onda.value * .12); const i = PASOS.findLastIndex(p => onda.value >= p[0]); if (i !== armarse.p) { armarse.p = i; pista(PASOS[i][1], 3.4); }
  if (onda.value > 27) { onda.value = 99; halos.visible = true; if (!visto) { visto = true; pista(ayuda(), 7); } }
}
const ayuda = () => tactil ? 'Palanca: arriba caminas, a los lados giras. O toca el piso y te llevo ahí.' : 'Camina con las flechas o WASD y arrastra para mirar. O haz clic en el piso y te llevo ahí.';
function entrar(id, modo) {
  if (!listo) return; dentro = true; cuerpo.classList.add('dentro'); ojo.hidden = false; $('#hoja').hidden = true; $('#nota').hidden = true; scrollTo(0, 0); medida(); if (modo === 'guia') guiar(); else irA(id || 'jardin');
  if (modo === 'guia') return; if (visto || quieto || id !== 'jardin') pista(ayuda(), 7); else setTimeout(() => dentro && !guia && armarse(), 290);
}
function salir() { dentro = false; onda.value = 99; if (halos) halos.visible = true; asiento = guia = meta = null; cuerpo.classList.remove('dentro', 'sentado', 'guiando'); ojo.hidden = true; for (const a of ASIENTOS) if (a.s) a.s.visible = false; medida(); $('#entrar').focus({ preventScroll: true }); }
const notaDe = c => { const n = $('#nota'); n.textContent = c.texto; const e = document.createElement('em'); e.textContent = c.remodelacion ? 'La arquitecta: ' + c.remodelacion : 'Nota de la arquitecta: por escribir.'; n.append(e); };

/* ---------- tocar el piso: busca un camino que rodee muebles y pase por las puertas ---------- */
const PX = .15, LIBRE = new Map();
function pisa(i, j, z) {   // altura del piso en esa casilla, o null si ahí no cabe una persona
  const x = i * PX, y = j * PX, h = suelo(x, y, z); if (h < -5 || Math.abs(h - z) > .45) return null;
  const k = (i + 400) * 1000 + j + 400 + Math.round(h + 5) * 1e6; let l = LIBRE.get(k); if (l === undefined) { const q = { x, y, z: h }; choca(q); LIBRE.set(k, l = Math.hypot(q.x - x, q.y - y) < .08); } return l ? h : null;
}
function recto(a, b) {   // ¿se puede ir derecho de a hasta b?
  const L = Math.hypot(b.x - a.x, b.y - a.y), n = Math.ceil(L / .1); let z = a.z;
  for (let i = 1; i <= n; i++) { const x = a.x + (b.x - a.x) * i / n, y = a.y + (b.y - a.y) * i / n, h = suelo(x, y, z); if (h < -5 || Math.abs(h - z) > .45) return false; const q = { x, y, z: h }; choca(q); if (Math.hypot(q.x - x, q.y - y) > .05) return false; z = h; } return true;
}
function ruta(x, y) {
  const de = { x: yo.x, y: yo.y, z: yo.z }, fin = { x, y }; if (recto(de, fin)) return [fin];
  const i0 = Math.round(yo.x / PX), j0 = Math.round(yo.y / PX), dist = (i, j) => Math.hypot(i * PX - x, j * PX - y), nodos = [], ya = new Map(), pila = [];
  const sube = n => { let c = pila.push(n) - 1; while (c) { const p = (c - 1) >> 1; if (pila[p].f <= n.f) break; pila[c] = pila[p]; c = p; } pila[c] = n; };
  const saca = () => { const r = pila[0], n = pila.pop(), L = pila.length; if (L) { let c = 0; for (;;) { let h = 2 * c + 1; if (h >= L) break; if (h + 1 < L && pila[h + 1].f < pila[h].f) h++; if (pila[h].f >= n.f) break; pila[c] = pila[h]; c = h; } pila[c] = n; } return r; };
  const nuevo = (i, j, z, g, de) => { const k = i * 4096 + j + Math.round(z + 5) * 1e8, v = ya.get(k); if (v && v.g <= g + 1e-6) return; const n = { i, j, z, g, de, d: dist(i, j), f: 0 }; n.f = g + n.d * 1.15; ya.set(k, n); sube(n); };
  for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) { const h = pisa(i0 + a, j0 + b, yo.z); if (h !== null) nuevo(i0 + a, j0 + b, h, Math.hypot((i0 + a) * PX - yo.x, (j0 + b) * PX - yo.y), null); }
  let mejor = null, cerca = .1;   // si tocaste un mueble, basta con quedar a su lado
  for (let r = 0; r < 12 && cerca === .1; r++) for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) if (Math.max(Math.abs(a), Math.abs(b)) === r && pisa(Math.round(x / PX) + a, Math.round(y / PX) + b, suelo(x, y, yo.z + 1)) !== null) cerca = Math.max(cerca, .12 + r * PX);
  for (let v = 0; pila.length && v < 9000; v++) {
    const n = saca(); if (!mejor || n.d < mejor.d) mejor = n; if (n.d <= cerca) break;
    for (const [a, b, c] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414]]) { const h = pisa(n.i + a, n.j + b, n.z); if (h === null || (a && b && (pisa(n.i + a, n.j, n.z) === null || pisa(n.i, n.j + b, n.z) === null))) continue; nuevo(n.i + a, n.j + b, h, n.g + c * PX, n); }
  }
  if (!mejor) return []; for (let n = mejor; n; n = n.de) nodos.unshift({ x: n.i * PX, y: n.j * PX, z: n.z });
  const r = []; let a = de, k = 0; while (k < nodos.length) { let s = k; while (s + 1 < nodos.length && s - k < 60 && recto(a, nodos[s + 1])) s++; r.push(a = nodos[s]); k = s + 1; } return r;   // quita las vueltas de más
}
const enMuro = (x, y, z) => MUROS.some(m => { if (z < m.z || z > m.z + m.alto) return false; const dx = x - m.de[0], dy = y - m.de[1], s = dx * m.ux + dy * m.uy; return s > -m.g && s < m.L + m.g && Math.abs(dx * m.uy - dy * m.ux) < m.g && !(m.vanos || []).some(o => ['paso', 'puerta', 'vaiven'].includes(o.tipo) && Math.abs(s - o.en) < o.w / 2 && z < o.z + o.h); });
const aro = new T.Mesh(new T.RingGeometry(.15, .23, 32).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ color: 0xff7fb2, transparent: true, depthWrite: false, toneMapped: false })); aro.visible = false; E.add(aro);
function caminarA(x, y) { const p = ruta(x, y); if (!p.length) return; meta = { p, gira: !mira }; const f = p[p.length - 1]; aro.position.copy(V3(f.x, f.y, suelo(f.x, f.y, (f.z ?? yo.z) + .3) + .02)); }

let inercia = 0;
function mover(dt) {
  if (!mira && Math.abs(inercia) > .04) { yo.g += inercia * dt; inercia *= Math.exp(-dt * 7); }   // la mirada frena suave al soltar
  if (asiento || guia) aro.visible = false;
  if (asiento) { yo.ojo += (asiento.ojo - yo.ojo) * Math.min(1, dt * 8); return; }
  yo.ojo += (1.62 - yo.ojo) * Math.min(1, dt * 6);
  if (guia) {
    const t = P.recorrido[guia.i];
    if (guia.espera > 0) { guia.espera -= dt; const osc = quieto ? 0 : Math.sin((6 - guia.espera) / 6 * Math.PI * 2) * .3; yo.g += giroCorto(t.ve * rad + osc - yo.g) * Math.min(1, dt * 1.6); yo.m += ((cuartos[t.q].mira || 0) - yo.m) * dt; if (guia.espera <= 0) { $('#nota').hidden = true; guia.j = 0; if (++guia.i >= P.recorrido.length) { guia = null; cuerpo.classList.remove('guiando'); botones(); pista('Fin de la visita. Ahora camina por donde quieras.', 5); } } return; }
    const p = t.p[guia.j], dx = p[0] - yo.x, dy = p[1] - yo.y, d = Math.hypot(dx, dy), v = 1.75 * dt;
    if (d <= v) { yo.x = p[0]; yo.y = p[1]; if (++guia.j >= t.p.length) { guia.espera = 6; notaDe(cuartos[t.q]); $('#nota').hidden = false; } } else { yo.x += dx / d * v; yo.y += dy / d * v; yo.g += giroCorto(Math.atan2(-dx, dy) - yo.g) * Math.min(1, dt * 2.6); yo.paso += v; }
    const z = suelo(yo.x, yo.y, yo.z); const s = z - yo.z; yo.m += (limite(s * 6, -.25, .12) - yo.m) * dt * 2; yo.z += s * Math.min(1, dt * 12); return;
  }
  let ad = mando.y + (teclas.w || teclas.arrowup ? 1 : 0) - (teclas.s || teclas.arrowdown ? 1 : 0), la = mando.x * (mira ? 1 : .2) + (teclas.d ? 1 : 0) - (teclas.a ? 1 : 0); const solo = !mira && (mando.x || mando.y);
  if (solo) { yo.g -= mando.x * Math.abs(mando.x) * dt * 2.1; if (mando.y > .4) yo.m -= yo.m * Math.min(1, dt * .7); }   // con un solo pulgar los lados giran; si el otro dedo está mirando, caminan de costado
  yo.g += ((teclas.arrowleft ? 1 : 0) - (teclas.arrowright ? 1 : 0)) * dt * 1.7;
  const l = Math.hypot(ad, la); if (l > 1) { ad /= l; la /= l; } let tx = 0, ty = 0; const vel = teclas.shift || mando.corre ? 3.6 : 2.4;
  if (l > .05) { meta = null; const c = Math.cos(yo.g), s = Math.sin(yo.g); tx = (-s * ad + c * la) * vel; ty = (c * ad + s * la) * vel; }
  else if (meta) {
    let [f] = meta.p, dx = f.x - yo.x, dy = f.y - yo.y, d = Math.hypot(dx, dy); const ultimo = meta.p.length === 1; if (mira) meta.gira = false;
    if (d < (ultimo ? .12 : .22)) { meta.p.shift(); if (ultimo) meta = null; } else { const v = ultimo ? Math.min(2.7, d * 4) : 2.7; tx = dx / d * v; ty = dy / d * v; if (meta.gira && d > .5) yo.g += giroCorto(Math.atan2(-dx, dy) - yo.g) * Math.min(1, dt * 2.4); }
  }
  aro.visible = !!meta; if (meta && !quieto) aro.scale.setScalar(1 + Math.sin(reloj * 7) * .12);
  const k = Math.min(1, dt * 9); yo.vx += (tx - yo.vx) * k; yo.vy += (ty - yo.vy) * k; const v = Math.hypot(yo.vx, yo.vy); if (v < .01) return;
  const ax = yo.x, ay = yo.y, n = Math.ceil(v * dt / .1); for (let i = 0; i < n; i++) { yo.x += yo.vx * dt / n; yo.y += yo.vy * dt / n; choca(yo); const z = suelo(yo.x, yo.y, yo.z); if (z < -5 || z < yo.z - .8) { yo.x = ax; yo.y = ay; meta = null; break; } yo.z += (z - yo.z) * Math.min(1, dt / n * 14); }
  const hecho = Math.hypot(yo.x - ax, yo.y - ay); yo.paso += hecho; if (meta && hecho < v * dt * .15 && (meta.t = (meta.t || 0) + dt) > .35) { meta = null; aro.visible = false; }
}
function hud() {
  const id = cuartoEn(yo.x, yo.y, yo.z) || aqui; if (id !== aqui) { aqui = id; $('#donde b').textContent = cuartos[id].nombre; if (!guia) notaDe(cuartos[id]); }
  let c = null, d = 1.9; const libre = !asiento && !guia;
  for (const a of ASIENTOS) { const l = Math.hypot(a.x - yo.x, a.y - yo.y), mismo = Math.abs(a.z - yo.z) < 1.2; a.s.visible = libre && mismo && l < 9 && l > 1.25 && cuartos[a.q] && a.q === aqui; if (libre && mismo && l < d) { d = l; c = a; } }
  const b = $('#sentar'); if (b.a !== c || b.hidden !== !c) { b.a = c; b.hidden = !c; if (c) b.textContent = 'Sentarme aquí'; }
  $('#yo').setAttribute('transform', `translate(${yo.x.toFixed(2)} ${(-Math.min(yo.y, -P.web.plano[1] - .8)).toFixed(2)}) rotate(${(-yo.g / rad).toFixed(0)})`);
  mostrar([...new Set([[0, 0], [.7, 0], [-.7, 0], [0, .7], [0, -.7]].map(([a, b]) => cuartoEn(yo.x + a, yo.y + b, yo.z)).filter(Boolean))]);
}
let bajar = false, antes = 0, lentos = 0, cuenta = 0, suma = 0, reloj = 0;
function cuadro(t) {
  requestAnimationFrame(cuadro); const bruto = (t - antes) / 1000; antes = t; if (!listo || document.hidden || (!dentro && !visible)) return; const dt = Math.min(bruto, .05); viento.value = reloj += dt; if (bajar) { bajar = false; medida(); }   // antes de dibujar: cambiar el tamaño borra el lienzo
  if (dentro) { mover(dt); avanzaOnda(Math.min(bruto, .25)); const b = quieto || asiento ? 0 : Math.sin(yo.paso * 4.4) * .018; cam.position.copy(V3(yo.x, yo.y, yo.z + yo.ojo + b)); cam.rotation.set(yo.m, yo.g, 0); hud(); }
  else { const a = quieto ? .3 : Math.sin(reloj * .16), alto = cam.aspect < 1; mostrar(['jardin']); const [y0, z0, y1, z1] = P.web.portada; cam.position.copy(V3(a * 1.6, y0, z0)); cam.lookAt(V3(a * .3, y1, z1 + (alto ? -.35 : 0))); }
  R.render(E, cam);
  if (bruto < .25) { suma += bruto; if (++cuenta === 45) { const f = suma / 45; suma = cuenta = 0; if (f > 1 / 38 && calidad > .8) { calidad = Math.max(.8, calidad * .82); bajar = true; } } }
}

/* ---------- dedos, ratón y teclado ---------- */
const rayo = new T.Raycaster(), palanca = $('#palanca'), perilla = $('#palanca i'); let pal = null, mira = null;
lienzo.addEventListener('pointerdown', e => {
  if (!dentro) return; lienzo.setPointerCapture(e.pointerId); inercia = 0; const r = palanca.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, W = innerWidth, H = innerHeight, t = performance.now(), sobre = Math.hypot(e.clientX - cx, e.clientY - cy) < r.width / 2 + 14;
  // la palanca se muda a donde pongas el pulgar, en toda la esquina de abajo a la izquierda
  if (r.width && pal === null && !asiento && !guia && (sobre || (e.pointerType !== 'mouse' && e.clientX < W * .5 && e.clientY > H * (H > W ? .56 : .3)))) {
    const x = sobre ? cx : limite(e.clientX, r.width / 2 + 6, W), y = sobre ? cy : limite(e.clientY, 0, H - r.width / 2 - 6); pal = { id: e.pointerId, cx: x, cy: y, sobre, x0: e.clientX, y0: e.clientY, t, R: r.width * .36 }; palanca.style.transform = `translate(${x - cx}px,${y - cy}px)`; if (sobre) mueve(e);
  } else if (mira === null) mira = { id: e.pointerId, x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: performance.now() };
});
function mueve(e) {
  if (pal && e.pointerId === pal.id) { let x = (e.clientX - pal.cx) / pal.R, y = (e.clientY - pal.cy) / pal.R; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } const k = limite((Math.min(l, 1) - .14) / .7, 0, 1) / Math.max(.001, Math.min(l, 1)); mando.x = x * k; mando.y = -y * k; mando.corre = l > 1.45 && y < -.6; if (k) palanca.classList.remove('nueva'); palanca.classList.toggle('corre', mando.corre); perilla.style.transform = `translate(${x * pal.R * .8}px,${y * pal.R * .8}px)`; }
  else if (mira && e.pointerId === mira.id) { const k = cam.fov * rad / lienzo.clientHeight * 1.15; const dg = (e.clientX - mira.x) * k * (e.pointerType === 'mouse' ? 1 : 1.55), t = performance.now(); yo.g += dg; if (!quieto) inercia = limite(inercia * .5 + dg / Math.max(8, t - (mira.u || t - 16)) * 500, -4, 4); mira.u = t; yo.m = limite(yo.m + (e.clientY - mira.y) * k, -1.35, 1.35); mira.x = e.clientX; mira.y = e.clientY; }
}
function suelta(e) {
  if (pal && e.pointerId === pal.id) { const p = pal; pal = null; mando.x = mando.y = 0; mando.corre = false; palanca.classList.remove('corre'); palanca.style.transform = perilla.style.transform = ''; if (!p.sobre && e.type === 'pointerup' && Math.hypot(e.clientX - p.x0, e.clientY - p.y0) < 9 && performance.now() - p.t < 350) toque(e); }
  else if (mira && e.pointerId === mira.id) { const m = mira; mira = null; if (performance.now() - (m.u || 0) > 70) inercia = 0; if (e.type === 'pointerup' && Math.hypot(e.clientX - m.x0, e.clientY - m.y0) < 9 && performance.now() - m.t < 450) toque(e); }
}
lienzo.addEventListener('pointermove', mueve); lienzo.addEventListener('pointerup', suelta); lienzo.addEventListener('pointercancel', suelta);
function toque(e) {
  if (asiento || guia) return; const r = lienzo.getBoundingClientRect(), nx = (e.clientX - r.left) / r.width * 2 - 1, ny = 1 - (e.clientY - r.top) / r.height * 2, v = new T.Vector3();
  for (const a of ASIENTOS) if (a.s.visible) { v.copy(a.s.position).project(cam); if (v.z < 1 && Math.hypot((v.x - nx) * r.width / 2, (v.y - ny) * r.height / 2) < 38) return sentarse(a); }
  rayo.setFromCamera({ x: nx, y: ny }, cam); const o = rayo.ray.origin, d = rayo.ray.direction;
  for (let s = .4; s < 16; s += .08) { const x = o.x + d.x * s, y = -(o.z + d.z * s), z = o.y + d.y * s, h = suelo(x, y, Math.max(yo.z, z)); if (enMuro(x, y, z)) { if (z < yo.z + 2.8) { const l = Math.hypot(d.x, d.z) || 1; caminarA(x - d.x / l * .55, y + d.z / l * .55); } return; } if (h > -5 && z <= h + .02) { if (Math.abs(h - yo.z) < 3) caminarA(x, y); return; } }
}
addEventListener('keydown', e => { if (!dentro) return; const k = e.key.toLowerCase(); if (k === 'escape') return $('#hoja').hidden ? salir() : ($('#hoja').hidden = true); if (/^(w|a|s|d|shift|arrow\w+)$/.test(k)) { teclas[k] = 1; if (k.startsWith('arrow')) e.preventDefault(); } });
addEventListener('keyup', e => { delete teclas[e.key.toLowerCase()]; }); addEventListener('blur', () => { for (const k in teclas) delete teclas[k]; });
$('#entrar').onclick = () => entrar('jardin'); $('#guiado0').onclick = () => entrar(null, 'guia'); $('#salir').onclick = salir; $('#guiado1').onclick = () => { $('#hoja').hidden = true; guiar(); };
$('#armado').onclick = armarse;
$('#abrePlano').onclick = () => { $('#hoja').hidden = false; $('#cierra').focus(); }; $('#cierra').onclick = () => { $('#hoja').hidden = true; };
$('#sentar').onclick = e => e.currentTarget.a && sentarse(e.currentTarget.a); $('#parar').onclick = () => { if (asiento) funde(() => { pararse(); botones(); }); else { guia = null; $('#nota').hidden = true; cuerpo.classList.remove('guiando'); botones(); } };
$('#donde').onclick = e => { const n = $('#nota'); if (guia) return; n.hidden = !n.hidden; e.currentTarget.setAttribute('aria-expanded', !n.hidden); };

/* ---------- página ---------- */
$('#tarjetas').innerHTML = P.cuartos.filter(c => c.ir && !c.vacio && !c.paso).map(c => `<button data-q="${c.id}"><img src="${D.img['foto-' + c.id]}" alt=""><span>${c.nombre}</span></button>`).join('');
$('#tarjetas').onclick = e => { const b = e.target.closest('button'); if (b) entrar(b.dataset.q); };
const elegir = id => { const c = cuartos[id]; $('#cambio img').src = D.img['foto-' + id]; $('#cambio img').alt = c.nombre; $('#cambio figcaption').textContent = c.nombre + ': ' + (c.remodelacion || 'nota de la arquitecta por escribir.'); for (const b of $('#elige').children) b.setAttribute('aria-pressed', b.dataset.q === id); };
$('#elige').innerHTML = ['vitrinas', 'barra', 'botellas', 'mascaras'].map(i => `<button data-q="${i}">${cuartos[i].nombre}</button>`).join(''); $('#elige').onclick = e => e.target.dataset.q && elegir(e.target.dataset.q); elegir('vitrinas');
const [VX, VY, VW, VH] = P.web.plano, TONO = { bar: '#7a4a5a', lavado: '#6b6a63', escI: '#4a2530', escD: '#4a2530', jardin: '#3f5a2c', galeria: '#7d1f33', trepador: '#a3275a', palos: '#1f5b5a', vitrinas: '#9a6a30', barra: '#6a3f8c', pasocina: '#8a7a68', mascaras: '#33262c', cocina: '#7d6a3a', botellas: '#3a3f6e', balcon: '#8a4a2c' };
$('#planos').innerHTML = `<svg viewBox="${P.web.plano.join(' ')}">${P.cuartos.filter(c => c.id !== 'patio').map(c => {
  const ps = (c.partes || [c.caja]).map(([a, b, d, e]) => [Math.max(a, VX), Math.max(b, -VY - VH), Math.min(d, VX + VW), Math.min(e, -VY)]).filter(([, b, , e]) => e - b > .6), [a, b, d, e] = ps.reduce((x, y) => (y[2] - y[0]) * (y[3] - y[1]) > (x[2] - x[0]) * (x[3] - x[1]) ? y : x), t = Math.min(1.5, (d - a) / Math.max(1, c.corto.length) * 1.62), at = c.ir ? `data-q="${c.id}" role="button" tabindex="0" aria-label="${c.nombre}"` : 'class="no"';
  return `<g ${at}>${ps.map(([a, b, d, e]) => `<rect x="${a}" y="${-e}" width="${d - a}" height="${e - b}" fill="${TONO[c.id] || '#5b4a4f'}"/>`).join('')}<text x="${(a + d) / 2}" y="${-(b + e) / 2 + t * .35 + ({ barra: 2.6, jardin: 1.6 }[c.id] || 0)}" style="font-size:${t.toFixed(2)}px">${c.corto}</text></g>`; }).join('')}<rect class="mostrador" x="${P.web.barra[0]}" y="${-P.web.barra[1] - P.web.barra[3]}" width="${P.web.barra[2]}" height="${P.web.barra[3]}"/><path id="yo" d="M0-1.1L.75.8 0 .4-.75.8z" stroke="#fff1e8" stroke-width=".14"/></svg><p class="chico">Los cuartos grises están vacíos: faltan sus fotos.</p>`;
$('#planos').onclick = e => { const g = e.target.closest('g'); if (g) { $('#hoja').hidden = true; irA(g.dataset.q); } }; $('#planos').onkeydown = e => { if (e.key === 'Enter') e.target.closest('g')?.dispatchEvent(new MouseEvent('click', { bubbles: true })); };
$('#asientos').innerHTML = ASIENTOS.map((a, i) => `<button data-i="${i}">${a.n}</button>`).join(''); $('#asientos').onclick = e => { const i = e.target.dataset.i; if (i !== undefined) { $('#hoja').hidden = true; sentarse(ASIENTOS[i]); } };
new IntersectionObserver(e => { visible = e[0].isIntersecting; }).observe($('#portada')); new ResizeObserver(medida).observe($('#escena'));
window.__casa = { ruta, caminarA, mando, get meta() { return meta; }, onda, armarse, yo, suelo, choca, ASIENTOS, P, R, E, cam, irA, sentarse, entrar, salir, mover, cuartoEn, probar(a) { asiento = a; pararse(); }, get guia() { return guia; }, get asiento() { return asiento; }, get listo() { return listo; }, get calidad() { return calidad; }, MALLAS, fijar(c) { calidad = c; medida(); } };
armar(k => { $('#barra i').style.width = k * 100 + '%'; }).then(() => { listo = true; medida(); cuerpo.classList.add('lista'); for (const [i, t] of [['#entrar', 'Entrar a la casona'], ['#guiado0', 'Visita guiada']]) { $(i).disabled = false; $(i).textContent = t; } requestAnimationFrame(cuadro); }).catch(e => { console.error(e); $('#entrar').textContent = 'Este navegador no pudo abrir el 3D'; });
