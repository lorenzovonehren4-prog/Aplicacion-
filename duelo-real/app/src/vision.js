// Visión: cámara del celular, detección de personas con MediaPipe Pose (en el mismo celular, sin
// mandar video a ningún lado), firma de color del polo y prueba de impacto contra el esqueleto.
(function () {
  'use strict';
  const MODELOS = { normal: 'models/pose_landmarker_lite.task', maxima: 'models/pose_landmarker_full.task' };
  const V = window.VISION = { stream: null, video: null, lm: null, lmZ: null, modelo: null, cargando: null, dets: [], detT: 0, ultTs: 0, ultTsZ: 0, zoomHW: 1, cara: 'environment',
    lejos: false, kRecorte: 2.5, estado: 'sin-modelo' };

  // ---------- Modelo ----------
  V.cargar = function (precision) {
    precision = MODELOS[precision] ? precision : 'normal';
    if (V.lm && V.modelo === precision) return Promise.resolve(V.lm);
    if (V.cargando && V.cargandoP === precision) return V.cargando;
    V.cargandoP = precision;
    V.cargando = (async () => {
      const base = new URL('vendor/mediapipe/', document.baseURI).href;
      const vision = await import(base + 'vision_bundle.mjs');
      const files = await vision.FilesetResolver.forVisionTasks(base.replace(/\/$/, ''));
      const opciones = delegate => ({
        baseOptions: { modelAssetPath: new URL(MODELOS[precision], document.baseURI).href, delegate },
        runningMode: 'VIDEO', numPoses: 3,
        minPoseDetectionConfidence: 0.5, minPosePresenceConfidence: 0.5, minTrackingConfidence: 0.5,
      });
      let lm;
      try { lm = await vision.PoseLandmarker.createFromOptions(files, opciones('GPU')); V.delegado = 'GPU'; }
      catch (e) { lm = await vision.PoseLandmarker.createFromOptions(files, opciones('CPU')); V.delegado = 'CPU'; }
      if (V.lm) try { V.lm.close(); } catch (e) { /* ya cerrado */ }
      V.lm = lm; V.modelo = precision; V.ultTs = 0;
      // segundo detector solo para el centro de la imagen con zoom: ve a la gente lejana (aire libre)
      V.crearLejos = async () => {
        if (V.lmZ && V.lmZ.precision === precision) return;
        try {
          const z = await vision.PoseLandmarker.createFromOptions(files, { ...opciones(V.delegado), numPoses: 2 });
          if (V.lmZ) try { V.lmZ.close(); } catch (e) { /* ya cerrado */ }
          z.precision = precision; V.lmZ = z; V.ultTsZ = 0;
        } catch (e) { V.lmZ = null; }
      };
      if (V.lejos) V.crearLejos();
      return lm;
    })();
    V.cargando.catch(() => { V.cargando = null; });
    return V.cargando;
  };

  // ---------- Cámara ----------
  // alta: 1280×720 para el aire libre (la gente lejos se ve con más píxeles)
  V.camara = async function (video, cara, alta) {
    V.parar();
    const tam = alta ? { width: { ideal: 1280 }, height: { ideal: 720 } } : { width: { ideal: 640 }, height: { ideal: 480 } };
    V.stream = await navigator.mediaDevices.getUserMedia({
      audio: false,
      video: { facingMode: { ideal: cara }, ...tam, frameRate: { ideal: 30, max: 30 } },
    });
    V.alta = !!alta;
    video.muted = true; video.playsInline = true; video.setAttribute('playsinline', '');
    video.srcObject = V.stream;
    await video.play().catch(() => {});
    V.video = video; V.cara = cara; V.zoomHW = 1;
    return V.stream;
  };
  V.parar = function () {
    if (V.stream) { V.stream.getTracks().forEach(t => t.stop()); V.stream = null; }
    if (V.video) V.video.srcObject = null;
  };
  // Zoom real de la cámara si el celular lo permite (se ve más nítido que el digital).
  V.zoom = async function (z) {
    const t = V.stream && V.stream.getVideoTracks()[0];
    const cap = t && t.getCapabilities && t.getCapabilities();
    if (!cap || !cap.zoom) { V.zoomHW = 1; return 1; }
    const val = Math.max(cap.zoom.min, Math.min(cap.zoom.max, z * cap.zoom.min));
    try { await t.applyConstraints({ advanced: [{ zoom: val }] }); V.zoomHW = val / cap.zoom.min; }
    catch (e) { V.zoomHW = 1; }
    return V.zoomHW;
  };

  // ---------- Color ----------
  const muestra = document.createElement('canvas');
  const mctx = muestra.getContext('2d', { willReadFrequently: true });
  const NB = 27; // 12 tonos × 2 saturaciones + negro, gris, blanco
  function hsv(r, g, b) {
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
    let h = 0;
    if (d) {
      if (mx === r) h = ((g - b) / d) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4;
      h /= 6; if (h < 0) h += 1;
    }
    return [h, mx ? d / mx : 0, mx / 255];
  }
  function histograma(img, x0, y0, x1, y1) {
    const h = new Float32Array(NB), d = img.data, w = img.width;
    x0 = Math.max(0, Math.floor(x0)); y0 = Math.max(0, Math.floor(y0));
    x1 = Math.min(img.width, Math.ceil(x1)); y1 = Math.min(img.height, Math.ceil(y1));
    let n = 0;
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const i = (y * w + x) * 4;
      const [hh, s, v] = hsv(d[i], d[i + 1], d[i + 2]);
      if (v < 0.17) h[24] += 1;
      else if (s < 0.22) h[v > 0.72 ? 26 : 25] += 1;
      else {
        // reparto suave entre los dos tonos más cercanos: aguanta cambios de luz
        const f = hh * 12 - 0.5, a = Math.floor(f), t = f - a, sb = s < 0.5 ? 0 : 1;
        h[(((a % 12) + 12) % 12) * 2 + sb] += 1 - t;
        h[((((a + 1) % 12) + 12) % 12) * 2 + sb] += t;
      }
      n++;
    }
    if (n) for (let k = 0; k < NB; k++) h[k] /= n;
    return n > 12 ? Array.from(h) : null;
  }
  // Parecido entre dos polos: 1 = mismo color, 0 = nada que ver (coeficiente de Bhattacharyya).
  V.parecido = function (a, b) {
    if (!a || !b) return 0;
    let s = 0;
    for (let k = 0; k < NB; k++) s += Math.sqrt((a[k] || 0) * (b[k] || 0));
    return Math.max(s, V.parecidoLuz(a, b) * 0.93);
  };
  // Con sol fuerte o sombra el color pierde o gana saturación: se compara solo el tono (12) y
  // oscuro / claro (2), sin separar saturaciones.
  V.parecidoLuz = function (a, b) {
    const f = h => { const o = new Array(14).fill(0); for (let t = 0; t < 12; t++) o[t] = (h[t * 2] || 0) + (h[t * 2 + 1] || 0); o[12] = (h[24] || 0) + (h[25] || 0) * 0.5; o[13] = (h[26] || 0) + (h[25] || 0) * 0.5; return o; };
    const x = f(a), y = f(b); let s = 0;
    for (let k = 0; k < 14; k++) s += Math.sqrt(x[k] * y[k]);
    return s;
  };
  V.colores = function (h) {
    if (!h) return [];
    return h.map((v, k) => [v, k]).sort((p, q) => q[0] - p[0]).filter(p => p[0] > 0.08).slice(0, 3).map(([, k]) => {
      if (k === 24) return '#141414';
      if (k === 25) return '#8a8a8a';
      if (k === 26) return '#f2f2f2';
      const hue = Math.round(((k >> 1) + 0.5) * 30), sat = k & 1 ? 80 : 45;
      return `hsl(${hue} ${sat}% 50%)`;
    });
  };

  // ---------- Personas ----------
  const vis = p => p && p.v > 0.45;
  const dd = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  // Distancia de la cámara (en px) del lado largo del video: celulares ≈ 66° de campo de visión.
  const focal = (W, H) => (Math.max(W, H) / 2) / Math.tan((66 * Math.PI / 180) / 2) * V.zoomHW;

  // rec: si la detección se hizo sobre un recorte del centro, dónde está ese recorte en el cuadro
  function persona(lm, W, H, img, rec) {
    const r0 = rec || { ox: 0, oy: 0, cw: W, ch: H };
    const p = lm.map(q => ({ x: r0.ox + q.x * r0.cw, y: r0.oy + q.y * r0.ch, v: q.visibility == null ? 1 : q.visibility }));
    const vistos = p.filter(vis);
    if (vistos.length < 5) return null;
    const hombros = vis(p[11]) && vis(p[12]);
    let sw = hombros ? dd(p[11], p[12]) : 0;
    if (!sw && vis(p[7]) && vis(p[8])) sw = dd(p[7], p[8]) * 2.4;
    if (!sw) return null;
    sw = Math.max(sw, 8);
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const q of vistos) { x0 = Math.min(x0, q.x); y0 = Math.min(y0, q.y); x1 = Math.max(x1, q.x); y1 = Math.max(y1, q.y); }
    // cabeza: centro en la nariz (o entre orejas), radio según la cara
    const cab = vis(p[0]) ? p[0] : (vis(p[7]) && vis(p[8])) ? { x: (p[7].x + p[8].x) / 2, y: (p[7].y + p[8].y) / 2 } : null;
    const rc = vis(p[7]) && vis(p[8]) ? Math.max(dd(p[7], p[8]) * 0.75, sw * 0.32) : sw * 0.4;
    y0 = Math.min(y0, cab ? cab.y - rc * 1.2 : y0);
    const caderas = vis(p[23]) && vis(p[24]);
    // zona del polo: entre hombros y caderas, sin los bordes (brazos)
    let tor = null;
    if (hombros) {
      const xs = [p[11].x, p[12].x], ys = [p[11].y, p[12].y];
      if (caderas) { xs.push(p[23].x, p[24].x); ys.push(p[23].y, p[24].y); }
      let a = Math.min(...xs), b = Math.max(...xs), c = Math.min(...ys), e = caderas ? Math.max(...ys) : c + sw * 1.2;
      const iw = (b - a) * 0.18, ih = (e - c);
      tor = { x0: a + iw, x1: b - iw, y0: c + ih * 0.12, y1: e - ih * 0.12 };
    }
    let hist = null, histAbajo = null;
    if (tor && img) {
      const s = img.width / r0.cw, hz = (a, b, c, e) => histograma(img, (a - r0.ox) * s, (b - r0.oy) * s, (c - r0.ox) * s, (e - r0.oy) * s);
      hist = hz(tor.x0, tor.y0, tor.x1, tor.y1);
      // pantalón: de las caderas a las rodillas, sin los bordes
      if (caderas && vis(p[25]) && vis(p[26])) {
        const xs = [p[23].x, p[24].x, p[25].x, p[26].x], a = Math.min(...xs), b = Math.max(...xs);
        const c = Math.min(p[23].y, p[24].y), e = Math.max(p[25].y, p[26].y), iw = (b - a) * 0.15, ih = (e - c);
        if (ih > 4) histAbajo = hz(a + iw, c + ih * 0.15, b - iw, e - ih * 0.1);
      }
    }
    // distancia: largo del torso ≈ 0,50 m; si no se ven las caderas, ancho de hombros ≈ 0,38 m
    const f = focal(W, H);
    let dist;
    if (hombros && caderas) {
      const t = dd({ x: (p[11].x + p[12].x) / 2, y: (p[11].y + p[12].y) / 2 }, { x: (p[23].x + p[24].x) / 2, y: (p[23].y + p[24].y) / 2 });
      dist = Math.max(0.50 * f / Math.max(t, 1), 0.38 * f / Math.max(sw, 1) * 0.85);
    } else dist = 0.38 * f / sw;
    return { p, sw, cab, rc, caja: { x0, y0, x1, y1 }, tor, hist, histAbajo, dist: Math.max(0.5, Math.min(250, dist)), W, H, cerca: !!rec };
  }

  // Corre la detección sobre el cuadro actual de la cámara. Al aire libre se alterna: un cuadro
  // completo (para ver a todos) y uno del centro con zoom (para ver a quien está lejos en la mira).
  const recorte = document.createElement('canvas'), rctx = recorte.getContext('2d', { willReadFrequently: true });
  const muestraZ = document.createElement('canvas'), zctx = muestraZ.getContext('2d', { willReadFrequently: true });
  let turno = 0, detsTodo = [], tTodo = 0, detsZ = [], tZ = 0;
  V.detectar = function () {
    const v = V.video;
    if (V.falsas) { V.dets = V.falsas(); V.detT = performance.now(); V.estado = V.dets.length ? 'ok' : 'nadie'; return V.dets; }
    if (!V.lm) { V.estado = 'sin-modelo'; return null; }
    if (!v || v.readyState < 2 || !v.videoWidth) { V.estado = 'sin-camara'; return null; }
    const W = v.videoWidth, H = v.videoHeight;
    turno++;
    const zoom = V.lejos && V.lmZ && turno % 2 === 0;
    const ahora = performance.now();
    if (!zoom) {
      let now = ahora; if (now <= V.ultTs) now = V.ultTs + 1; V.ultTs = now;
      let r;
      try { r = V.lm.detectForVideo(v, now); } catch (e) { return null; }
      const s = 160 / Math.max(W, H);
      muestra.width = Math.round(W * s); muestra.height = Math.round(H * s);
      mctx.drawImage(v, 0, 0, muestra.width, muestra.height);
      const img = mctx.getImageData(0, 0, muestra.width, muestra.height);
      let sl = 0, nl = 0;
      for (let i = 0; i < img.data.length; i += 32) { sl += img.data[i] * 0.3 + img.data[i + 1] * 0.59 + img.data[i + 2] * 0.11; nl++; }
      V.luz = nl ? sl / nl / 255 : 0.5;
      detsTodo = (r.landmarks || []).map(lm => persona(lm, W, H, img)).filter(Boolean); tTodo = ahora;
    } else {
      const k = Math.max(1.5, V.kRecorte), cw = Math.round(W / k), ch = Math.round(H / k), ox = Math.round((W - cw) / 2), oy = Math.round((H - ch) / 2);
      recorte.width = cw; recorte.height = ch;
      rctx.drawImage(v, ox, oy, cw, ch, 0, 0, cw, ch);
      let now = ahora; if (now <= V.ultTsZ) now = V.ultTsZ + 1; V.ultTsZ = now;
      let r;
      try { r = V.lmZ.detectForVideo(recorte, now); } catch (e) { r = null; }
      if (r) {
        const s = Math.min(1, 240 / cw);
        muestraZ.width = Math.round(cw * s); muestraZ.height = Math.round(ch * s);
        zctx.drawImage(recorte, 0, 0, muestraZ.width, muestraZ.height);
        const img = zctx.getImageData(0, 0, muestraZ.width, muestraZ.height);
        detsZ = (r.landmarks || []).map(lm => persona(lm, W, H, img, { ox, oy, cw, ch })).filter(Boolean); tZ = ahora;
      }
    }
    // se juntan las dos: si alguien sale en las dos, vale la del zoom (más nítida)
    const z = ahora - tZ < 350 ? detsZ : [], t = ahora - tTodo < 350 ? detsTodo : [];
    V.dets = z.concat(t.filter(d => !z.some(e => solape(d.caja, e.caja) > 0.25 || dentro(e.caja, d.caja))));
    V.detT = ahora;
    V.estado = V.dets.length ? 'ok' : 'nadie';
    return V.dets;
  };
  const dentro = (a, b) => { const cx = (a.x0 + a.x1) / 2, cy = (a.y0 + a.y1) / 2; return cx > b.x0 && cx < b.x1 && cy > b.y0 && cy < b.y1; };

  // ¿Quién es quién? Cada persona de la cámara se compara con la ropa de TODOS los jugadores (foto
  // del polo, color de arriba y color del pantalón). Se reparte de la mejor pareja a la peor, sin
  // repetir, y solo se nombra a alguien si el parecido es alto y no se confunde con alguien del
  // otro equipo: así el tiro siempre le cae a la persona correcta (y nunca a un desconocido).
  V.UMBRAL = 0.58; V.MARGEN = 0.06;
  const previos = new Map(); // id → última caja (seguimiento entre cuadros)
  const vivos = new Map();   // id → cómo se ve AHORA su ropa (se aprende en la partida: luz real)
  V.olvidar = () => { vivos.clear(); previos.clear(); };
  V.puntaje = function (d, pf) {
    if (!d.hist) return 0;
    let arriba = 0;
    if (pf.polo) arriba = V.parecido(d.hist, pf.polo);
    if (pf.arriba) arriba = Math.max(arriba, V.parecido(d.hist, pf.arriba) * 0.97);
    let sc = arriba;
    if (pf.abajo && d.histAbajo) {
      const abajo = V.parecido(d.histAbajo, pf.abajo);
      sc = pf.polo || pf.arriba ? arriba * 0.65 + abajo * 0.35 : abajo * 0.9;
    }
    const vv = vivos.get(pf.id);
    if (vv) sc = Math.max(sc, V.parecido(d.hist, vv) * 0.95);
    return sc;
  };
  function aprender(id, h, sc) {
    if (!h || sc < 0.6) return;
    const v = vivos.get(id);
    vivos.set(id, v ? v.map((x, k) => x * 0.85 + h[k] * 0.15) : h.slice());
  }
  function nombrar(d, pf, sc, miEquipo) { d.quien = pf.id; d.equipo = pf.equipo; d.rival = pf.equipo !== miEquipo; d.parecido = sc; }
  V.identificar = function (dets, perfiles, miEquipo) {
    for (const d of dets) { d.quien = null; d.equipo = null; d.rival = false; d.duda = false; d.parecido = 0; d.puntajes = {}; }
    const conRopa = perfiles.filter(pf => pf.polo || pf.arriba || pf.abajo);
    const uno = perfiles.length === 1 && perfiles[0].equipo !== miEquipo; // 1 contra 1
    if (!conRopa.length) { // nadie dio su ropa (solo 1 contra 1): la persona más grande es el rival
      const d = dets.slice().sort((a, b) => (b.caja.y1 - b.caja.y0) - (a.caja.y1 - a.caja.y0))[0];
      if (d && uno) nombrar(d, perfiles[0], 1, miEquipo);
      return dets;
    }
    const pares = [];
    for (const d of dets) {
      for (const pf of conRopa) {
        let sc = V.puntaje(d, pf);
        const prev = previos.get(pf.id);
        if (prev && solape(prev, d.caja) > 0.3) sc += 0.08;
        d.puntajes[pf.id] = sc;
        pares.push({ d, pf, sc });
      }
    }
    pares.sort((a, b) => b.sc - a.sc);
    // con una sola persona a la vista se puede ser menos exigente (la luz de afuera cambia los colores)
    const umbral = dets.length === 1 ? (uno ? 0.3 : 0.48) : uno ? 0.5 : V.UMBRAL;
    const usados = new Set();
    for (const { d, pf, sc } of pares) {
      if (sc < umbral || d.quien || usados.has(pf.id)) continue;
      // ¿se parece casi igual a alguien del otro bando? Entonces no estamos seguros: no cuenta
      const confuso = conRopa.some(o => o.id !== pf.id && o.equipo !== pf.equipo && d.puntajes[o.id] > sc - V.MARGEN);
      // en 1 contra 1 con varias personas: tiene que ganarle claro a las demás
      const otraIgual = uno && dets.length > 1 && dets.some(e => e !== d && (e.puntajes[pf.id] || 0) > sc - 0.08);
      if (confuso || otraIgual) { d.duda = true; continue; }
      nombrar(d, pf, sc, miEquipo); usados.add(pf.id);
    }
    previos.clear();
    for (const d of dets) if (d.quien) { previos.set(d.quien, d.caja); aprender(d.quien, d.hist, d.parecido); }
    return dets;
  };
  function solape(a, b) {
    const ix = Math.max(0, Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0)), iy = Math.max(0, Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0));
    const i = ix * iy, u = (a.x1 - a.x0) * (a.y1 - a.y0) + (b.x1 - b.x0) * (b.y1 - b.y0) - i;
    return u > 0 ? i / u : 0;
  }

  // ---------- Impacto ----------
  function segDist(q, a, b) {
    const vx = b.x - a.x, vy = b.y - a.y, l2 = vx * vx + vy * vy;
    let t = l2 ? ((q.x - a.x) * vx + (q.y - a.y) * vy) / l2 : 0;
    t = Math.max(0, Math.min(1, t));
    return Math.hypot(q.x - (a.x + t * vx), q.y - (a.y + t * vy));
  }
  function enPoligono(q, pts) {
    let dentro = false;
    for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
      const a = pts[i], b = pts[j];
      if ((a.y > q.y) !== (b.y > q.y) && q.x < (b.x - a.x) * (q.y - a.y) / (b.y - a.y) + a.x) dentro = !dentro;
    }
    return dentro;
  }
  const BRAZOS = [[11, 13], [13, 15], [12, 14], [14, 16]], PIERNAS = [[23, 25], [25, 27], [24, 26], [26, 28]];
  // q: punto en píxeles del video. tol: margen extra en píxeles (ayuda de puntería pequeña).
  V.zona = function (d, q, tol) {
    const p = d.p, sw = d.sw;
    if (d.cab && Math.hypot(q.x - d.cab.x, q.y - d.cab.y) <= d.rc + tol) return 'cabeza';
    if (vis(p[11]) && vis(p[12])) {
      const abajo = vis(p[23]) && vis(p[24]) ? [p[24], p[23]] : [{ x: p[12].x, y: p[12].y + sw * 1.3 }, { x: p[11].x, y: p[11].y + sw * 1.3 }];
      const quad = [p[11], p[12], abajo[0], abajo[1]];
      if (enPoligono(q, quad)) return 'cuerpo';
      for (let i = 0; i < 4; i++) if (segDist(q, quad[i], quad[(i + 1) % 4]) <= tol + sw * 0.06) return 'cuerpo';
      // cuello
      const cuello = { x: (p[11].x + p[12].x) / 2, y: (p[11].y + p[12].y) / 2 };
      if (d.cab && segDist(q, cuello, d.cab) <= sw * 0.16 + tol) return 'cuerpo';
    }
    for (const [a, b] of BRAZOS) if (vis(p[a]) && vis(p[b]) && segDist(q, p[a], p[b]) <= sw * 0.15 + tol) return 'extremidad';
    for (const [a, b] of PIERNAS) if (vis(p[a]) && vis(p[b]) && segDist(q, p[a], p[b]) <= sw * 0.2 + tol) return 'extremidad';
    return null;
  };

  // Persona falsa para las pruebas automáticas: de pie, de frente, centrada en (cx, cy) y de alto h (px).
  V.personaSintetica = function (W, H, cx, cy, h, hist, histAbajo) {
    const u = h / 8; // proporciones de 8 cabezas
    const L = (x, y) => ({ x: (cx + x * u) / W, y: (cy + y * u) / H, visibility: 0.99 });
    const lm = [];
    for (let i = 0; i < 33; i++) lm.push(L(0, -3.5));
    lm[0] = L(0, -3.4); lm[7] = L(-0.45, -3.45); lm[8] = L(0.45, -3.45);
    lm[11] = L(-1, -2.6); lm[12] = L(1, -2.6); lm[13] = L(-1.3, -1.2); lm[14] = L(1.3, -1.2); lm[15] = L(-1.4, 0); lm[16] = L(1.4, 0);
    lm[23] = L(-0.6, 0); lm[24] = L(0.6, 0); lm[25] = L(-0.65, 2); lm[26] = L(0.65, 2); lm[27] = L(-0.7, 4); lm[28] = L(0.7, 4);
    const d = persona(lm, W, H, null);
    d.hist = hist || null; d.histAbajo = histAbajo || null;
    return d;
  };

  // Foto del polo: promedia varios cuadros del torso. Si no ve a nadie, usa el centro de la imagen.
  V.firmaPolo = async function (cuadros) {
    const v = V.video, hs = [];
    let conPersona = 0;
    for (let k = 0; k < (cuadros || 8); k++) {
      if (!v || !v.videoWidth) break;
      const W = v.videoWidth, H = v.videoHeight;
      let h = null;
      if (V.lm) {
        const ds = V.detectar();
        const d = ds && ds.filter(x => x.hist).sort((a, b) => (b.caja.y1 - b.caja.y0) - (a.caja.y1 - a.caja.y0))[0];
        if (d) { h = d.hist; conPersona++; }
      }
      if (!h) {
        const s = 160 / Math.max(W, H);
        muestra.width = Math.round(W * s); muestra.height = Math.round(H * s);
        mctx.drawImage(v, 0, 0, muestra.width, muestra.height);
        const img = mctx.getImageData(0, 0, muestra.width, muestra.height);
        h = histograma(img, muestra.width * 0.3, muestra.height * 0.42, muestra.width * 0.7, muestra.height * 0.85);
      }
      if (h) hs.push(h);
      await new Promise(r => setTimeout(r, 110));
    }
    if (!hs.length) return null;
    const prom = new Array(NB).fill(0);
    for (const h of hs) for (let k = 0; k < NB; k++) prom[k] += h[k] / hs.length;
    return { hist: prom.map(x => Math.round(x * 1000) / 1000), colores: V.colores(prom), conPersona: conPersona > 0 };
  };
  V.histDeRopa = function (hex) {
    const n = parseInt(String(hex).slice(1), 16); if (isNaN(n)) return null;
    const r = n >> 16 & 255, g = n >> 8 & 255, b = n & 255;
    const [hh, sat, v] = hsv(r, g, b), h = new Array(NB).fill(0);
    if (v < 0.2) { h[24] = 0.75; h[25] = 0.25; }                       // negro (con algo de gris en la luz)
    else if (sat < 0.22) { if (v > 0.72) { h[26] = 0.7; h[25] = 0.3; } else { h[25] = 0.6; h[24] = 0.2; h[26] = 0.2; } }
    else {
      const k = Math.round(hh * 12 - 0.5), t = ((k % 12) + 12) % 12, alta = sat >= 0.5 ? 1 : 0;
      h[t * 2 + alta] = 0.42; h[t * 2 + 1 - alta] = 0.2;                 // el tono en las dos saturaciones
      h[((t + 1) % 12) * 2 + alta] = 0.1; h[((t + 11) % 12) * 2 + alta] = 0.1; // tonos vecinos
      h[24] = 0.1; h[25] = 0.08;                                         // sombras
    }
    return h;
  };
  V.histDeColor = function (r, g, b) { // para pruebas: polo de un solo color
    const img = { width: 4, height: 4, data: new Uint8ClampedArray(64) };
    for (let i = 0; i < 16; i++) img.data.set([r, g, b, 255], i * 4);
    return histograma(img, 0, 0, 4, 4) || (() => { throw new Error('hist'); })();
  };
})();
