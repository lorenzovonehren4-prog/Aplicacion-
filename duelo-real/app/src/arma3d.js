// Armas en 3D encima de la cámara. Los modelos salen de Blender (tools/armas_blender.py →
// app/modelos/*.json): metal, polímero y goma con reflejos de un estudio de luces, luz que se ajusta
// a lo que ve la cámara, balanceo al mover el celular, apuntar por la mira, casquillos y fogonazo.
(function () {
  'use strict';
  const T = window.THREE;
  const A3 = window.ARMA3D = { listo: false, cargadas: {} };
  let ren, escena, cam, raiz, balanceo, actual = null, tipo = null, anim = [], cv = null, env = null;
  let fogon, luzFogon, casquillos = [], ultimo = 0, activo = true;
  let apuntando = false, kAds = 0, luz = 1;

  // ---------- Poses (cadera y apuntando) por arma ----------
  // cadera: posición/rotación del arma con la pantalla en horizontal. ads: distancia de la mira al ojo.
  const POSES = {
    pistola: { cadera: [0.1, -0.065, -0.42], giro: [0.02, 0.1, 0.03], ads: 0.34, ret: 1.0 },
    escopeta: { cadera: [0.15, -0.1, -0.46], giro: [0.015, 0.025, 0.04], ads: 0.42, ret: 1.6 },
    subfusil: { cadera: [0.14, -0.09, -0.4], giro: [0.015, 0.03, 0.03], ads: 0.3, ret: 0.55 },
    rifle: { cadera: [0.145, -0.095, -0.4], giro: [0.015, 0.025, 0.03], ads: 0.22, ret: 0.7 },
    francotirador: { cadera: [0.15, -0.1, -0.44], giro: [0.015, 0.02, 0.03], ads: 0.2, ret: 1.8 },
  };

  // ---------- Materiales ----------
  const MATS = {};
  function texturas() {
    // ruido para que el metal no se vea de plástico (rayones y roce)
    const c = document.createElement('canvas'); c.width = c.height = 256;
    const x = c.getContext('2d'), img = x.createImageData(256, 256);
    for (let i = 0; i < img.data.length; i += 4) { const v = 150 + Math.random() * 60; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
    x.putImageData(img, 0, 0);
    x.globalAlpha = 0.25; x.strokeStyle = '#fff';
    for (let i = 0; i < 90; i++) { x.lineWidth = Math.random() * 1.2; x.beginPath(); const a = Math.random() * 256, b = Math.random() * 256; x.moveTo(a, b); x.lineTo(a + (Math.random() - 0.5) * 60, b + (Math.random() - 0.5) * 10); x.stroke(); }
    const rug = new T.CanvasTexture(c); rug.wrapS = rug.wrapT = T.RepeatWrapping; rug.repeat.set(6, 6);
    // punteado de los mangos
    const g = document.createElement('canvas'); g.width = g.height = 128;
    const y = g.getContext('2d'); y.fillStyle = '#808080'; y.fillRect(0, 0, 128, 128);
    for (let i = 0; i < 900; i++) { const v = Math.random() > 0.5 ? 255 : 0; y.fillStyle = `rgba(${v},${v},${v},.6)`; y.beginPath(); y.arc(Math.random() * 128, Math.random() * 128, 0.8 + Math.random() * 1.2, 0, 7); y.fill(); }
    const punteado = new T.CanvasTexture(g); punteado.wrapS = punteado.wrapT = T.RepeatWrapping; punteado.repeat.set(40, 40);
    // tela del guante
    const t = document.createElement('canvas'); t.width = t.height = 64;
    const z = t.getContext('2d'); z.fillStyle = '#808080'; z.fillRect(0, 0, 64, 64);
    for (let i = 0; i < 64; i += 4) { z.fillStyle = 'rgba(255,255,255,.35)'; z.fillRect(i, 0, 2, 64); z.fillStyle = 'rgba(0,0,0,.3)'; z.fillRect(0, i, 64, 2); }
    const tela = new T.CanvasTexture(t); tela.wrapS = tela.wrapT = T.RepeatWrapping; tela.repeat.set(60, 60);
    return { rug, punteado, tela };
  }
  function crearMateriales() {
    const tx = texturas();
    const S = (o) => new T.MeshStandardMaterial(o);
    Object.assign(MATS, {
      acero_negro: S({ color: 0x3c3f45, metalness: 0.8, roughness: 0.33, roughnessMap: tx.rug }),
      acero: S({ color: 0x9a9da3, metalness: 1, roughness: 0.28, roughnessMap: tx.rug }),
      aluminio_negro: S({ color: 0x303338, metalness: 0.55, roughness: 0.4, roughnessMap: tx.rug }),
      aluminio_gris: S({ color: 0x4d5056, metalness: 0.7, roughness: 0.38, roughnessMap: tx.rug }),
      polimero: S({ color: 0x25272b, metalness: 0, roughness: 0.55 }),
      polimero_od: S({ color: 0x4f5440, metalness: 0, roughness: 0.68 }),
      goma_grip: S({ color: 0x18191b, metalness: 0, roughness: 0.92, bumpMap: tx.punteado, bumpScale: 0.6 }),
      goma: S({ color: 0x111214, metalness: 0, roughness: 0.9 }),
      guante: S({ color: 0x2f2b26, metalness: 0, roughness: 0.88, bumpMap: tx.tela, bumpScale: 0.4 }),
      tela: S({ color: 0x3b4136, metalness: 0, roughness: 0.95, bumpMap: tx.tela, bumpScale: 0.5 }),
      blanco: S({ color: 0xf2f2f2, roughness: 0.5, emissive: 0x666666 }),
      laton: S({ color: 0xd4aa5c, metalness: 1, roughness: 0.25 }),
      lente: new T.MeshPhysicalMaterial({ color: 0x0b1530, metalness: 0.1, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 2.2 }),
      vidrio_rd: new T.MeshPhysicalMaterial({ color: 0x99ffee, metalness: 0, roughness: 0.02, transparent: true, opacity: 0.18, depthWrite: false }),
    });
    for (const m of Object.values(MATS)) m.userData.envBase = m.envMapIntensity || 1;
  }
  // luz de estudio para los reflejos (sin bajar ninguna imagen)
  function estudio() {
    const s = new T.Scene();
    s.add(new T.Mesh(new T.BoxGeometry(10, 6, 10), new T.MeshBasicMaterial({ color: 0x6a6e77, side: T.BackSide })));
    const panel = (w, h, pos, int, color) => {
      const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(color || 0xffffff).multiplyScalar(int), side: T.DoubleSide }));
      m.position.set(...pos); m.lookAt(0, 0, 0); s.add(m);
    };
    panel(6, 1.6, [0, 2.9, 0], 9);
    panel(2.6, 3, [-4.8, 0.6, 1], 6, 0xfff1dd);
    panel(2.6, 3, [4.8, 0.4, -1.5], 4, 0xdbe8ff);
    panel(3, 2, [0, 0.5, 4.8], 3.5, 0xffffff);
    panel(8, 1, [0, -2.9, 0], 0.5, 0x8a7a66);
    const pm = new T.PMREMGenerator(ren);
    const t = pm.fromScene(s, 0.035).texture; pm.dispose();
    return t;
  }

  // ---------- Cargar modelos de Blender ----------
  function b64(s, Tipo) { const bin = atob(s), u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); return new Tipo(u.buffer); }
  function geometria(p) {
    const q = b64(p.pos, Int16Array), n = b64(p.nor, Int8Array), nv = p.nv;
    const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), uv = new Float32Array(nv * 2);
    for (let i = 0; i < nv * 3; i++) { const k = i % 3; pos[i] = (q[i] + 32767) * p.esc[k] + p.min[k]; nor[i] = n[i] / 127; }
    for (let v = 0; v < nv; v++) { // UV según hacia dónde mira la cara (rayones, punteado, tela)
      const ax = Math.abs(nor[v * 3]), ay = Math.abs(nor[v * 3 + 1]), az = Math.abs(nor[v * 3 + 2]);
      const x = pos[v * 3], y = pos[v * 3 + 1], z = pos[v * 3 + 2];
      if (ax >= ay && ax >= az) { uv[v * 2] = z; uv[v * 2 + 1] = y; }
      else if (ay >= az) { uv[v * 2] = x; uv[v * 2 + 1] = z; }
      else { uv[v * 2] = x; uv[v * 2 + 1] = y; }
    }
    const g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(pos, 3));
    g.setAttribute('normal', new T.BufferAttribute(nor, 3));
    g.setAttribute('uv', new T.BufferAttribute(uv, 2));
    g.setIndex(new T.BufferAttribute(p.i32 ? b64(p.idx, Uint32Array) : b64(p.idx, Uint16Array), 1));
    g.computeBoundingSphere();
    return g;
  }
  async function cargar(nombre) {
    if (A3.cargadas[nombre]) return A3.cargadas[nombre];
    const d = await (await fetch(`modelos/${nombre}.json`)).json();
    const g = new T.Group(), partes = {};
    for (const p of d.partes) {
      const m = new T.Mesh(geometria(p), MATS[p.mat] || MATS.polimero);
      if (!partes[p.parte]) { partes[p.parte] = new T.Group(); g.add(partes[p.parte]); }
      partes[p.parte].add(m);
    }
    if (partes.cerrojo) { // el cerrojo gira alrededor del eje del cañón
      const piv = new T.Group(); piv.position.set(0, d.boca[1], 0);
      g.remove(partes.cerrojo); partes.cerrojo.position.set(0, -d.boca[1], 0); piv.add(partes.cerrojo); g.add(piv);
      partes.cerrojoPiv = piv;
    }
    if (nombre === 'rifle') { // punto rojo brillante dentro de la mira
      const pr = new T.Mesh(new T.CircleGeometry(0.0011, 16), new T.MeshBasicMaterial({ color: 0xff2a1a, toneMapped: false }));
      pr.position.set(d.mira[0], d.mira[1], d.mira[2] - 0.001); g.add(pr);
    }
    const arma = { g, partes, d, base: {} };
    for (const k of Object.keys(partes)) arma.base[k] = partes[k].position.clone();
    A3.cargadas[nombre] = arma;
    return arma;
  }
  A3.precargar = lista => Promise.all(lista.map(n => cargar(n).catch(() => null)));

  // ---------- Arranque ----------
  A3.iniciar = function (canvas) {
    cv = canvas;
    ren = new T.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'default' });
    ren.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    ren.outputColorSpace = T.SRGBColorSpace;
    ren.toneMapping = T.ACESFilmicToneMapping; ren.toneMappingExposure = 1.05;
    escena = new T.Scene();
    env = estudio(); escena.environment = env;
    cam = new T.PerspectiveCamera(42, 1, 0.01, 10);
    escena.add(new T.HemisphereLight(0xdfe8ff, 0x4a4236, 1.1));
    const sol = new T.DirectionalLight(0xfff6ea, 3.0); sol.position.set(-0.6, 1, 0.8); escena.add(sol);
    const contra = new T.DirectionalLight(0xcfe0ff, 1.4); contra.position.set(0.8, 0.4, -0.6); escena.add(contra);
    luzFogon = new T.PointLight(0xffb060, 0, 1.2, 2); escena.add(luzFogon);
    crearMateriales();
    balanceo = new T.Group(); escena.add(balanceo);
    raiz = new T.Group(); balanceo.add(raiz);
    fogon = crearFogon(); escena.add(fogon);
    A3.listo = true; A3.ajustar();
    addEventListener('resize', A3.ajustar);
    addEventListener('deviceorientation', girar);
    requestAnimationFrame(bucle);
  };
  A3.ajustar = function () {
    if (!ren) return;
    const w = cv.clientWidth || innerWidth, h = cv.clientHeight || innerHeight;
    ren.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  };
  A3.activo = v => { activo = v; };
  A3.depurar = () => ({ raiz, cam, escena, balanceo });
  A3._render = () => ren.render(escena, cam);

  function crearFogon() {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const x = c.getContext('2d');
    const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    gr.addColorStop(0, 'rgba(255,255,230,1)'); gr.addColorStop(0.25, 'rgba(255,200,90,.9)'); gr.addColorStop(0.6, 'rgba(255,120,20,.35)'); gr.addColorStop(1, 'rgba(255,80,0,0)');
    x.fillStyle = gr; x.beginPath();
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, r = i % 2 ? 22 : 62; x.lineTo(64 + Math.cos(a) * r, 64 + Math.sin(a) * r); }
    x.fill();
    const m = new T.SpriteMaterial({ map: new T.CanvasTexture(c), blending: T.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0, toneMapped: false });
    const s = new T.Sprite(m); s.scale.setScalar(0.09);
    return s;
  }

  // ---------- Poner arma ----------
  A3.poner = async function (t) {
    if (!A3.listo || t === tipo) return;
    tipo = t;
    const arma = await cargar(t).catch(() => null);
    if (!arma || tipo !== t) return;
    const viejo = actual;
    animar(viejo ? 0.16 : 0, k => { if (viejo) viejo.g.position.y = -0.25 * k; }, () => {
      if (viejo) raiz.remove(viejo.g);
      actual = arma; arma.g.position.set(0, -0.25, 0); arma.g.rotation.set(0, 0, 0);
      raiz.add(arma.g);
      animar(0.28, k => { arma.g.position.y = -0.25 * Math.pow(1 - k, 3); arma.g.rotation.z = 0.35 * Math.pow(1 - k, 3); });
    });
  };
  A3.visible = v => { if (raiz) raiz.visible = v; };
  A3.apuntar = v => { apuntando = v; };

  // ---------- Disparo ----------
  let patada = 0, patadaGiro = 0;
  A3.retroceso = function () {
    if (!actual) return;
    const P = POSES[tipo], u = actual.partes, base = actual.base;
    patada = Math.min(1.6, patada + P.ret); patadaGiro += (Math.random() - 0.5) * 0.03 * P.ret;
    if (u.corredera) animar(0.09, k => { u.corredera.position.z = base.corredera.z + 0.022 * Math.sin(k * Math.PI); });
    if (u.gatillo) animar(0.12, k => { u.gatillo.rotation.x = -0.25 * Math.sin(k * Math.PI); });
    if (u.bomba) setTimeout(() => animar(0.38, k => { u.bomba.position.z = base.bomba.z + 0.075 * Math.sin(k * Math.PI); }), 220);
    if (u.cerrojoPiv) setTimeout(() => animar(0.75, k => {
      const sube = k < 0.2 ? k / 0.2 : k > 0.8 ? (1 - k) / 0.2 : 1;
      const atras = k < 0.2 || k > 0.8 ? 0 : Math.sin((k - 0.2) / 0.6 * Math.PI);
      u.cerrojoPiv.rotation.z = -1.1 * sube; u.cerrojo.position.z = base.cerrojo.z + 0.075 * atras;
      if (k > 0.45 && !u._echado) { u._echado = true; casquillo(); }
      if (k >= 1) u._echado = false;
    }), 320);
    const b = new T.Vector3(...actual.d.boca); actual.g.localToWorld(b);
    fogon.position.copy(b); fogon.material.rotation = Math.random() * 6;
    const big = tipo === 'escopeta' || tipo === 'francotirador';
    fogon.scale.setScalar((big ? 0.16 : 0.1) * (0.8 + Math.random() * 0.4));
    luzFogon.position.copy(b);
    animar(0.06, k => { fogon.material.opacity = 1 - k; luzFogon.intensity = 3 * (1 - k); });
    if (!u.cerrojoPiv && !u.bomba) casquillo();
    if (u.bomba) setTimeout(() => casquillo(0xb32020), 330);
  };
  const geoCas = new T.CylinderGeometry(0.0045, 0.0045, 0.02, 10);
  const geoCart = new T.CylinderGeometry(0.0095, 0.0095, 0.06, 12);
  function casquillo(color) {
    if (!actual || casquillos.length > 12) return;
    const p = new T.Vector3(...actual.d.casquillo); actual.g.localToWorld(p);
    const m = new T.Mesh(color ? geoCart : geoCas, color ? new T.MeshStandardMaterial({ color, roughness: 0.5 }) : MATS.laton);
    m.position.copy(p);
    m.userData = { v: new T.Vector3(0.6 + Math.random() * 0.3, 0.7 + Math.random() * 0.3, 0.15), w: new T.Vector3(Math.random() * 20, Math.random() * 20, 15), t: 0 };
    escena.add(m); casquillos.push(m);
  }
  A3.recargar = function (dur) {
    if (!actual) return;
    const u = actual.partes, base = actual.base;
    animar(dur, k => {
      const e = Math.sin(Math.min(1, k * 1.15) * Math.PI);
      actual.g.rotation.x = 0.28 * e; actual.g.rotation.z = -0.32 * e; actual.g.position.y = -0.03 * e;
      if (u.cargador) {
        const baja = k < 0.15 ? 0 : k < 0.3 ? (k - 0.15) / 0.15 : k < 0.55 ? 1 : k < 0.7 ? 1 - (k - 0.55) / 0.15 : 0;
        u.cargador.position.y = base.cargador.y - 0.22 * baja;
        u.cargador.visible = baja < 0.95;
      }
      if (u.bomba) u.bomba.position.z = base.bomba.z + (k > 0.8 ? 0.075 * Math.sin((k - 0.8) / 0.2 * Math.PI) : 0);
    }, () => { actual.g.rotation.set(0, 0, 0); actual.g.position.y = 0; if (u.cargador) { u.cargador.position.copy(base.cargador); u.cargador.visible = true; } });
  };
  // la luz del arma sigue a la luz de la cámara (si estás en la sombra, el arma también)
  A3.luz = l => { luz = Math.max(0.35, Math.min(1.5, l)); };

  // ---------- Balanceo con el movimiento del celular ----------
  let ori = null;
  const inercia = { x: 0, y: 0 };
  function girar(e) {
    if (e.beta == null) return;
    const o = { a: e.alpha || 0, g: e.gamma || 0 };
    if (ori) {
      let da = o.a - ori.a; if (da > 180) da -= 360; if (da < -180) da += 360;
      inercia.x += Math.max(-8, Math.min(8, da)) * 0.004;
      inercia.y += Math.max(-8, Math.min(8, o.g - ori.g)) * 0.004;
    }
    ori = o;
  }

  function animar(dur, paso, fin) {
    if (dur <= 0) { paso(1); if (fin) fin(); return; }
    anim.push({ t0: performance.now(), dur: dur * 1000, paso, fin });
  }

  // ---------- Bucle (30 cuadros por segundo para cuidar la batería) ----------
  function bucle(now) {
    requestAnimationFrame(bucle);
    if (!ren || document.hidden || !activo) return;
    if (now - ultimo < 32) return;
    const dt = Math.min(0.05, (now - ultimo) / 1000); ultimo = now;
    if (anim.length) {
      const sig = [];
      for (const a of anim) { const k = Math.min(1, (now - a.t0) / a.dur); a.paso(k); if (k >= 1) { if (a.fin) a.fin(); } else sig.push(a); }
      anim = sig;
    }
    kAds += ((apuntando ? 1 : 0) - kAds) * Math.min(1, dt * 14);
    if (actual) {
      const P = POSES[tipo], m = actual.d.mira;
      const ads = [-m[0], -m[1], -P.ads - m[2]];
      const t = now / 1000, resp = 1 - kAds * 0.8;
      raiz.position.set(
        P.cadera[0] + (ads[0] - P.cadera[0]) * kAds + Math.sin(t * 1.1) * 0.0018 * resp,
        P.cadera[1] + (ads[1] - P.cadera[1]) * kAds + Math.sin(t * 2.2) * 0.0012 * resp,
        P.cadera[2] + (ads[2] - P.cadera[2]) * kAds + patada * 0.03);
      raiz.rotation.set(P.giro[0] * (1 - kAds) + patada * 0.09, P.giro[1] * (1 - kAds) + patadaGiro, P.giro[2] * (1 - kAds));
      patada *= Math.pow(0.0008, dt); patadaGiro *= Math.pow(0.002, dt);
    }
    inercia.x *= Math.pow(0.02, dt); inercia.y *= Math.pow(0.02, dt);
    balanceo.position.set(-inercia.x * 0.04, inercia.y * 0.02, 0);
    balanceo.rotation.set(inercia.y * 0.05, inercia.x * 0.08, 0);
    for (let i = casquillos.length - 1; i >= 0; i--) {
      const c = casquillos[i], u = c.userData; u.t += dt;
      u.v.y -= 9.8 * dt * 0.6; c.position.addScaledVector(u.v, dt);
      c.rotation.x += u.w.x * dt; c.rotation.y += u.w.y * dt; c.rotation.z += u.w.z * dt;
      if (u.t > 0.7) { escena.remove(c); casquillos.splice(i, 1); }
    }
    for (const m of Object.values(MATS)) m.envMapIntensity = m.userData.envBase * luz;
    ren.toneMappingExposure = 0.95 + 0.4 * luz;
    ren.render(escena, cam);
  }
})();
