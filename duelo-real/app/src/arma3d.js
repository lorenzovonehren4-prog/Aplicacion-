// Armas en 3D encima de la cámara. Diseños propios de estilo juguete (punta naranja, como las armas
// de juguete de verdad). Solo se dibuja cuando algo se mueve, para gastar menos batería.
(function () {
  'use strict';
  const T = window.THREE;
  const A3 = window.ARMA3D = { listo: false };
  let ren, escena, cam, raiz, actual = null, tipo = null, sucio = true, anim = [], fogon = null, cv = null;
  const MODELOS = {};

  const mats = {};
  function mat(color, opts) {
    const k = color + JSON.stringify(opts || {});
    if (!mats[k]) mats[k] = new T.MeshStandardMaterial(Object.assign({ color, roughness: 0.55, metalness: 0.08 }, opts || {}));
    return mats[k];
  }
  // caja con bordes biselados (se ve menos "de cubitos")
  function caja(g, w, h, d, x, y, z, m, rx, rz) {
    const s = new T.Shape(), r = Math.min(w, h) * 0.18;
    s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r);
    s.lineTo(w / 2, h / 2 - r); s.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2); s.lineTo(-w / 2 + r, h / 2);
    s.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r); s.lineTo(-w / 2, -h / 2 + r); s.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2);
    const bv = Math.min(w, h, d) * 0.12;
    const geo = new T.ExtrudeGeometry(s, { depth: Math.max(0.001, d - bv * 2), bevelEnabled: true, bevelThickness: bv, bevelSize: bv * 0.8, bevelSegments: 2, curveSegments: 3 });
    geo.translate(0, 0, -(d - bv * 2) / 2);
    const me = new T.Mesh(geo, m);
    me.position.set(x, y, z); if (rx) me.rotation.x = rx; if (rz) me.rotation.z = rz;
    g.add(me); return me;
  }
  function cil(g, r, largo, x, y, z, m, seg) {
    const me = new T.Mesh(new T.CylinderGeometry(r, r, largo, seg || 18), m);
    me.rotation.x = Math.PI / 2; me.position.set(x, y, z); g.add(me); return me;
  }
  function mano(g, x, y, z, rx) { // guante simple
    const m = mat(0x2b2b30, { roughness: 0.9 });
    const h = new T.Group(); h.position.set(x, y, z); h.rotation.x = rx || 0;
    caja(h, 0.07, 0.085, 0.09, 0, 0, 0, m);
    for (let i = 0; i < 4; i++) caja(h, 0.075, 0.018, 0.03, 0.005, 0.03 - i * 0.021, -0.055, m);
    caja(h, 0.09, 0.05, 0.12, 0, -0.06, 0.06, mat(0x30475e, { roughness: 0.85 })); // manga
    g.add(h); return h;
  }
  const NARANJA = 0xff7a00;

  const fabricas = {
    pistola() {
      const g = new T.Group(), cuerpo = mat(0x3d4459), acento = mat(0xffc21a), gris = mat(0x6b7489);
      const corredera = caja(g, 0.05, 0.05, 0.24, 0, 0.03, -0.02, cuerpo);
      caja(g, 0.045, 0.03, 0.2, 0, -0.005, -0.01, gris);
      caja(g, 0.046, 0.13, 0.065, 0, -0.08, 0.06, acento, -0.22);
      caja(g, 0.012, 0.035, 0.03, 0, -0.035, 0.0, gris); // gatillo
      cil(g, 0.016, 0.03, 0, 0.03, -0.15, mat(NARANJA)); // punta naranja
      caja(g, 0.012, 0.012, 0.012, 0, 0.06, -0.12, acento); caja(g, 0.03, 0.012, 0.012, 0, 0.06, 0.08, acento);
      mano(g, 0, -0.1, 0.075, -0.22);
      g.userData = { corredera, boca: new T.Vector3(0, 0.03, -0.17) };
      return g;
    },
    escopeta() {
      const g = new T.Group(), madera = mat(0xb5652b, { roughness: 0.7 }), cuerpo = mat(0x4a5163), acento = mat(0x2fd27a);
      caja(g, 0.065, 0.075, 0.24, 0, 0.0, 0.02, cuerpo);
      cil(g, 0.022, 0.5, 0, 0.02, -0.33, mat(0x353b47)); cil(g, 0.018, 0.42, 0, -0.022, -0.3, mat(0x353b47));
      const bomba = caja(g, 0.06, 0.05, 0.16, 0, -0.025, -0.25, madera);
      caja(g, 0.055, 0.09, 0.22, 0, -0.03, 0.22, madera, 0.12); caja(g, 0.05, 0.11, 0.06, 0, -0.07, 0.1, madera, -0.3);
      caja(g, 0.067, 0.012, 0.2, 0, 0.042, 0.02, acento);
      cil(g, 0.025, 0.035, 0, 0.02, -0.59, mat(NARANJA));
      mano(g, 0, -0.1, 0.11, -0.3); mano(g, -0.01, -0.06, -0.25, 0.1);
      g.userData = { bomba, boca: new T.Vector3(0, 0.02, -0.6) };
      return g;
    },
    subfusil() { // el "cuadrado": compacto, con asa arriba
      const g = new T.Group(), cuerpo = mat(0x4d566c), acento = mat(0x1fc6b5), oscuro = mat(0x343a47);
      caja(g, 0.075, 0.1, 0.3, 0, 0.0, -0.02, cuerpo);
      caja(g, 0.06, 0.03, 0.2, 0, 0.075, -0.02, acento); // asa
      caja(g, 0.02, 0.05, 0.03, 0, 0.05, -0.1, acento); caja(g, 0.02, 0.05, 0.03, 0, 0.05, 0.06, acento);
      const cargador = caja(g, 0.045, 0.14, 0.05, 0, -0.11, -0.06, oscuro, 0.08);
      caja(g, 0.05, 0.11, 0.055, 0, -0.09, 0.08, oscuro, -0.2);
      caja(g, 0.06, 0.06, 0.12, 0, 0.0, 0.18, cuerpo); // culata corta
      cil(g, 0.02, 0.06, 0, 0.01, -0.2, oscuro); cil(g, 0.022, 0.03, 0, 0.01, -0.24, mat(NARANJA));
      mano(g, 0, -0.12, 0.09, -0.2);
      g.userData = { cargador, boca: new T.Vector3(0, 0.01, -0.26) };
      return g;
    },
    rifle() {
      const g = new T.Group(), cuerpo = mat(0x5d687f), acento = mat(0xa3e635), oscuro = mat(0x373e4b);
      caja(g, 0.065, 0.09, 0.36, 0, 0.0, 0.0, cuerpo);
      caja(g, 0.06, 0.07, 0.22, 0, 0.0, -0.28, oscuro); cil(g, 0.016, 0.16, 0, 0.0, -0.46, oscuro);
      cil(g, 0.02, 0.03, 0, 0.0, -0.55, mat(NARANJA));
      const cargador = caja(g, 0.04, 0.15, 0.06, 0, -0.11, -0.06, oscuro, 0.25);
      caja(g, 0.045, 0.1, 0.05, 0, -0.08, 0.1, oscuro, -0.25);
      caja(g, 0.055, 0.09, 0.2, 0, -0.01, 0.27, cuerpo);
      caja(g, 0.067, 0.012, 0.3, 0, 0.05, -0.02, acento);
      // mira de punto rojo
      caja(g, 0.06, 0.06, 0.07, 0, 0.09, -0.02, oscuro);
      const vidrio = new T.Mesh(new T.CircleGeometry(0.022, 20), new T.MeshBasicMaterial({ color: 0x66ffee, transparent: true, opacity: 0.25 }));
      vidrio.position.set(0, 0.095, -0.058); vidrio.rotation.y = Math.PI; g.add(vidrio);
      const punto = new T.Mesh(new T.CircleGeometry(0.004, 10), new T.MeshBasicMaterial({ color: 0xff2020 }));
      punto.position.set(0, 0.095, -0.059); punto.rotation.y = Math.PI; g.add(punto);
      mano(g, 0, -0.12, 0.11, -0.25); mano(g, -0.01, -0.05, -0.28, 0.1);
      g.userData = { cargador, boca: new T.Vector3(0, 0, -0.57) };
      return g;
    },
    francotirador() {
      const g = new T.Group(), cuerpo = mat(0x434c61), acento = mat(0xa78bfa), oscuro = mat(0x30353f);
      caja(g, 0.06, 0.085, 0.4, 0, 0.0, 0.02, cuerpo);
      cil(g, 0.017, 0.55, 0, 0.01, -0.45, oscuro); cil(g, 0.026, 0.07, 0, 0.01, -0.7, oscuro);
      cil(g, 0.027, 0.03, 0, 0.01, -0.75, mat(NARANJA));
      caja(g, 0.055, 0.1, 0.26, 0, -0.015, 0.33, acento, 0.05);
      caja(g, 0.045, 0.1, 0.05, 0, -0.08, 0.13, oscuro, -0.25);
      const cargador = caja(g, 0.04, 0.07, 0.07, 0, -0.07, -0.02, oscuro);
      // mira telescópica
      cil(g, 0.026, 0.28, 0, 0.1, -0.02, oscuro); cil(g, 0.035, 0.06, 0, 0.1, -0.17, oscuro); cil(g, 0.032, 0.05, 0, 0.1, 0.12, oscuro);
      caja(g, 0.02, 0.04, 0.03, 0, 0.06, -0.08, oscuro); caja(g, 0.02, 0.04, 0.03, 0, 0.06, 0.05, oscuro);
      const cerrojo = cil(g, 0.008, 0.05, 0.045, 0.02, 0.1, acento); cerrojo.rotation.z = Math.PI / 2;
      mano(g, 0, -0.12, 0.14, -0.25); mano(g, -0.01, -0.05, -0.3, 0.1);
      g.userData = { cargador, cerrojo, boca: new T.Vector3(0, 0.01, -0.77) };
      return g;
    },
  };

  A3.iniciar = function (canvas) {
    cv = canvas;
    ren = new T.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'low-power' });
    ren.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    ren.outputColorSpace = T.SRGBColorSpace;
    escena = new T.Scene();
    cam = new T.PerspectiveCamera(52, 1, 0.01, 10);
    escena.add(new T.HemisphereLight(0xffffff, 0x667788, 2.4));
    const sol = new T.DirectionalLight(0xffffff, 2.2); sol.position.set(-0.4, 1, 0.9); escena.add(sol);
    const borde = new T.DirectionalLight(0xffe2c0, 1.2); borde.position.set(1, 0.3, -0.6); escena.add(borde);
    raiz = new T.Group(); escena.add(raiz);
    const fm = new T.MeshBasicMaterial({ color: 0xffd27a, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false });
    fogon = new T.Mesh(new T.PlaneGeometry(0.16, 0.16), fm); escena.add(fogon);
    A3.listo = true; A3.ajustar();
    window.addEventListener('resize', A3.ajustar);
    requestAnimationFrame(bucle);
  };
  A3.ajustar = function () {
    if (!ren) return;
    const w = cv.clientWidth || innerWidth, h = cv.clientHeight || innerHeight;
    ren.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
    // más a la derecha en pantallas anchas
    // en vertical la pantalla es angosta: el arma va más al centro y apuntando un poco hacia la mira
    const vert = h > w;
    raiz.position.set(vert ? 0.1 : 0.3, vert ? -0.22 : -0.22, vert ? -0.85 : -0.75);
    raiz.rotation.set(0.04, vert ? 0.32 : 0.12, 0);
    sucio = true;
  };
  A3.poner = function (t) {
    if (!A3.listo || t === tipo) return;
    tipo = t;
    if (!MODELOS[t]) MODELOS[t] = fabricas[t]();
    const nuevo = MODELOS[t];
    animar(0.18, k => { if (actual) actual.position.y = -0.4 * k; }, () => {
      if (actual) raiz.remove(actual);
      actual = nuevo; actual.position.set(0, -0.4, 0); actual.rotation.set(0, 0.06, 0); raiz.add(actual);
      animar(0.22, k => { actual.position.y = -0.4 * (1 - k) * (1 - k); });
    });
  };
  A3.visible = function (v) { if (raiz.visible !== v) { raiz.visible = v; sucio = true; } };
  A3.retroceso = function (fuerza) {
    if (!actual) return;
    const u = actual.userData, f = fuerza || 1;
    animar(0.14, k => {
      const e = Math.sin(Math.min(1, k * 1.6) * Math.PI) * (1 - k * 0.4);
      actual.position.z = 0.05 * f * e; actual.rotation.x = 0.12 * f * e;
      if (u.corredera) u.corredera.position.z = -0.02 + 0.04 * e;
    });
    if (u.bomba) setTimeout(() => animar(0.35, k => { u.bomba.position.z = -0.25 + 0.08 * Math.sin(k * Math.PI); }), 160);
    if (u.cerrojo) setTimeout(() => animar(0.5, k => { u.cerrojo.position.z = 0.1 + 0.06 * Math.sin(k * Math.PI); }), 250);
    // fogonazo
    const b = u.boca.clone(); actual.localToWorld(b);
    fogon.position.copy(b); fogon.rotation.z = Math.random() * 6; fogon.material.opacity = 1; fogon.scale.setScalar(0.8 + f * 0.5);
    animar(0.07, k => { fogon.material.opacity = 1 - k; });
  };
  A3.recargar = function (dur) {
    if (!actual) return;
    const u = actual.userData, base = u.cargador ? u.cargador.position.y : 0;
    animar(dur, k => {
      const e = Math.sin(k * Math.PI);
      actual.rotation.x = -0.35 * e; actual.rotation.z = 0.25 * e; actual.position.y = -0.05 * e;
      if (u.cargador) u.cargador.position.y = base - (k > 0.2 && k < 0.7 ? 0.25 : 0);
    }, () => { actual.rotation.set(0, 0.06, 0); actual.position.y = 0; if (u.cargador) u.cargador.position.y = base; });
  };
  function animar(dur, paso, fin) { anim.push({ t0: performance.now(), dur: dur * 1000, paso, fin }); sucio = true; }
  function bucle() {
    requestAnimationFrame(bucle);
    if (!ren || document.hidden) return;
    const now = performance.now();
    if (anim.length) {
      const sig = [];
      for (const a of anim) {
        const k = Math.min(1, (now - a.t0) / a.dur);
        a.paso(k);
        if (k >= 1) { if (a.fin) a.fin(); } else sig.push(a);
      }
      anim = sig; // las que se agregan durante el recorrido también pasan por el for (el arreglo crece)
      sucio = true;
    }
    if (!sucio) return;
    sucio = anim.length > 0;
    ren.render(escena, cam);
  }
  A3.redibujar = () => { sucio = true; };
})();
