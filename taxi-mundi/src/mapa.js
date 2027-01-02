/* Mapa del mundo: trazos de las calles, cruces automáticos, alturas y terreno. Todo sale de estos números (generación procedural). */
var TM = globalThis.TM = globalThis.TM || {};
(() => {
  const H = Math.hypot, cl = (v, a, b) => v < a ? a : v > b ? b : v, ss = (a, b, x) => { x = cl((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }, mix = (a, b, t) => a + (b - a) * t;
  // azar con semilla: la ciudad entera sale de un número
  TM.azar = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const hash = (x, z) => { let h = Math.imul(x, 374761393) + Math.imul(z, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
  const ruido = (x, z) => { const i = Math.floor(x), j = Math.floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return mix(mix(hash(i, j), hash(i + 1, j), a), mix(hash(i, j + 1), hash(i + 1, j + 1), a), b); };
  TM.util = { cl, ss, mix, hash, ruido, H };

  const TIPOS = TM.TIPOS = {
    calle: { hw: 5.2, sw: 4, car: 1, vel: 50 }, avenida: { hw: 8.4, sw: 5.5, car: 2, vel: 60 }, autopista: { hw: 11.6, sw: 0, car: 3, vel: 120, riel: 1 },
    rural: { hw: 5, sw: 0, car: 1, vel: 70, riel: 1 }, ronda: { hw: 8, sw: 4.5, car: 2, vel: 45, uni: 1 }, pista: { hw: 9, sw: 0, car: 2, vel: 200, uni: 1, riel: 1 },
  };
  const V = [], via = (nombre, tipo, pts, o = {}) => V.push({ nombre, tipo, pts, ...o });
  const circ = (cx, cz, a, b, n, g0 = 0) => Array.from({ length: n }, (_, i) => { const t = g0 - i / n * Math.PI * 2; return [cx + Math.cos(t) * a, cz + Math.sin(t) * b]; });   // sentido antihorario visto desde arriba (se circula por la derecha)
  // ---- Miami ----
  const ox = TM.ox = z => 1322 - ((z - 140) / 560) ** 2 * 55, fil = [-420, -280, -140, 0, 140, 280, 420, 560, 700];
  ['Ocean Drive', 'Avenida Coral', 'Avenida Neón'].forEach((n, i) => via(n, i == 2 ? 'avenida' : i ? 'calle' : 'avenida', fil.map(z => [ox(z) - i * 118, z])));
  fil.forEach((z, j) => via('Calle ' + (j + 1), j == 4 ? 'avenida' : 'calle', [[ox(z), z], [ox(z) - 118, z], [ox(z) - 236, z]]));
  // ---- París ----
  const A = TM.ARCO = [-1080, -640], C = TM.OBELISCO = [-700, -560], t0 = Math.atan2(80, 380), rad = (k, r) => [A[0] + Math.cos(t0 + k * Math.PI / 4) * r, A[1] + Math.sin(t0 + k * Math.PI / 4) * r];
  via('Plaza de la Estrella', 'ronda', circ(A[0], A[1], 54, 54, 24, t0), { cerrada: 1 }); via('Plaza del Obelisco', 'ronda', circ(C[0], C[1], 40, 40, 20, t0), { cerrada: 1 });
  via('Campos Elíseos', 'avenida', [rad(0, 54), rad(0, 150), rad(0, 250), rad(0, 388 - 40)]);
  via('Bulevar Exterior', 'calle', circ(A[0], A[1], 232, 232, 32, t0), { cerrada: 1 });
  [['Avenida Iéna', 1], ['Avenida Kléber', 2], ['Avenida Foch', 3], ['Gran Armada', 4], ['Avenida Wagram', 5], ['Avenida Hoche', 6], ['Avenida Friedland', 7]].forEach(([n, k]) => via(n, k == 4 ? 'avenida' : 'calle', [rad(k, 54), rad(k, 140), rad(k, k == 4 ? 330 : 232)]));
  via('Muelle Norte', 'avenida', [[-1440, -430], [-1290, -408], [-1150, -395], [-1010, -395], [-900, -398], [-800, -424], [-700, -455], [-580, -470], [-450, -462]]);
  via('Muelle Sur', 'calle', [[-1440, -292], [-1290, -270], [-1160, -262], [-1010, -262], [-850, -268], [-700, -322], [-560, -338], [-440, -332]]);
  via('Periférico', 'calle', [rad(4, 330), [-1440, -560], [-1440, -430], [-1446, -360], [-1440, -292], [-1400, -130], [-1300, -10], [-1190, 20]]);
  via('Rue Royale', 'calle', [[C[0] - 8, C[1] - 39], [-716, -690], [-750, -800]]); via('Puente Concordia', 'avenida', [[C[0] + 6, C[1] + 39], [-696, -455], [-700, -322], [-702, -190], [-720, 30]]);
  via('Rivoli', 'calle', [[C[0] + 33, C[1] - 22], [-560, -612], [-380, -575]]); via('Rue del Louvre', 'calle', [[-380, -575], [-405, -520], [-450, -462]]);
  via('Puente de Iéna', 'calle', [[-1010, -395], [-1010, -262], [-1010, -150], [-1010, 30]]); via('Rue Cler', 'calle', [[-850, -268], [-858, -150], [-866, 30]]); via('Saint-Germain', 'calle', [[-858, -140], [-702, -176], [-560, -190], [-425, -200]]);
  via('Bulevar del Sur', 'avenida', [[-1190, 20], [-1010, 30], [-866, 30], [-720, 30], [-560, 0], [-405, -60]]); via('Rue de Grenelle', 'calle', [[-1160, -262], [-1176, -120], [-1190, 20]]);
  via('Gran Bulevar', 'calle', [rad(7, 232), [-820, -810], [-750, -800], [-600, -770], [-440, -690], [-380, -575]]);
  // ---- Roma ----
  const K = TM.COLISEO = [-820, 640];
  via('Plaza del Coliseo', 'ronda', circ(K[0], K[1], 92, 80, 28), { cerrada: 1 });
  via('Via del Corso', 'avenida', [[-1010, 30], [-1020, 190], [-1018, 380], [-1006, 530], [-996, 690], [-1000, 850], [-980, 1000]]);
  via('Via Aurelia', 'avenida', [[-1340, 420], [-1180, 396], [-1018, 380], [-850, 396], [-690, 400], [-560, 420]]);
  via('Via dei Fori', 'avenida', [[-1006, 530], [-950, 575], [-900, 605]]); via('Via Cavour', 'calle', [[-728, 640], [-660, 640], [-540, 640]]); via('Via Claudia', 'calle', [[-820, 720], [-828, 790], [-835, 860]]); via('Via Labicana', 'calle', [[-826, 560], [-842, 480], [-850, 396]]);
  via('Via Appia', 'calle', [[-1320, 820], [-1160, 832], [-1000, 850], [-835, 860], [-660, 850], [-520, 790]]); via('Via Giulia', 'calle', [[-1180, 396], [-1206, 540], [-1196, 690], [-1160, 832], [-1140, 980]]);
  via('Via Nazionale', 'calle', [[-690, 400], [-676, 520], [-660, 640], [-650, 750], [-660, 850], [-650, 965]]); via('Via Condotti', 'calle', [[-1390, 620], [-1196, 680], [-996, 690]]); via('Trastevere', 'calle', [[-1340, 420], [-1390, 620], [-1320, 820]]);
  via('Lungotevere', 'calle', [[-1320, 820], [-1260, 930], [-1140, 980], [-980, 1000], [-800, 995], [-650, 965], [-540, 900], [-520, 790]]); via('Via Sacra', 'calle', [[-1196, 530], [-1100, 500], [-1008, 500]].slice(0)); via('Via Tiburtina', 'calle', [[-560, 420], [-536, 530], [-540, 640], [-520, 790]]);
  // ---- Autopistas, puente, costa ----
  const X = [-320, 100];
  via('Autopista del Sol', 'autopista', [[ox(140) - 236, 140], [930, 132], [680, 96], [380, 62], [50, 60], [-160, 78], X]);
  via('Autopista del Sol', 'autopista', [X, [-385, 20], [-405, -60], [-425, -200], [-440, -332], [-450, -462]]); via('Autopista del Sol', 'autopista', [X, [-400, 220], [-480, 340], [-560, 420]]);
  via('Puente del Mar', 'autopista', [[ox(700), 700], [1200, 860], [1060, 985], [860, 1050], [640, 1030], [440, 920], [240, 830], [0, 790], [-260, 770], [-520, 790]]);
  via('Costa Norte', 'autopista', [[-750, -800], [-640, -900], [-420, -1010], [-120, -1090], [200, -1120], [520, -1080], [800, -960], [980, -770], [1030, -580], [ox(-420) - 236, -420]], { tunel: [[-60, 330]] });
  via('Camino de la Playa', 'avenida', [[ox(-420), -420], [1240, -560], [1150, -640], [1022, -630]]);
  // ---- Andes ----
  via('Paso de los Andes', 'rural', [[-380, -575], [-270, -560], [-170, -470], [-40, -405], [110, -372], [250, -330], [345, -345], [370, -410], [300, -450], [180, -470], [120, -530], [165, -600], [290, -625], [400, -628], [510, -610], [585, -660], [680, -690], [735, -630], [690, -560], [620, -500], [650, -430], [760, -400], [880, -450], [960, -430], [ox(-420) - 236, -420]], { suave: 1 });
  via('Camino del Lago', 'rural', [[-170, -470], [-250, -330], [-240, -180], [-130, -60], [50, 60]], { suave: 1 });
  // ---- Autódromo ----
  TM.CIRCUITO = [[470, 330], [565, 420], [520, 560], [360, 600], [230, 530], [90, 610], [-90, 610], [-180, 500], [-110, 385], [60, 400], [180, 400], [300, 320]];
  via('Autódromo Mundi', 'pista', TM.CIRCUITO, { cerrada: 1 }); via('Acceso Norte', 'calle', [[50, 60], [70, 210], [60, 400]]); via('Acceso Sur', 'calle', [[0, 790], [20, 700], [0, 612]]);

  // ---- Tokio ----
  const Mx = z => ox(z) - 236;
  via('Avenida Shibuya', 'avenida', [[803, 114], [802, 205], [800, 335], [800, 465], [800, 590], [800, 692]]); via('Calle Sakura', 'calle', [[690, 205], [688, 335], [690, 465], [694, 590], [704, 688]]); via('Calle Akiba', 'calle', [[914, 205], [916, 335], [914, 465], [910, 590], [900, 684]]);
  via('Calle Ginza', 'calle', [[690, 205], [802, 205], [914, 205]]); via('Avenida Shinjuku', 'avenida', [[688, 335], [800, 335], [916, 335], [1000, 318], [Mx(280), 280]]); via('Calle Asakusa', 'calle', [[690, 465], [800, 465], [914, 465]]);
  via('Avenida Odaiba', 'avenida', [[694, 590], [800, 590], [910, 590], [1000, 582], [Mx(560), 560]]); via('Paseo de la Bahía', 'calle', [[704, 688], [800, 692], [900, 684]]);
  via('Rampa de Tokio', 'calle', [[704, 688], [622, 764], [532, 848], [440, 920]]); via('Camino del Circuito', 'calle', [[690, 205], [560, 190], [330, 196], [68, 206]]);
  TM.TORRE_T = [743, 527]; TM.TEMPLO = [860, 527]; TM.TORII = [800, 527]; TM.SHIBUYA = [800, 335];

  // ---- gasolineras y talleres: tipo, nombre, calle, punto de la calle (x, z) y lado ----
  TM.SERVICIOS = [
    ['gasolinera', 'Gasolina Playa Norte', 'Avenida Coral', 1160, -350, 1], ['gasolinera', 'Gasolina Neón', 'Avenida Neón', 1082, 212, -1],
    ['gasolinera', 'Gasolina Muelle', 'Muelle Norte', -1225, -401, -1], ['gasolinera', 'Gasolina Bulevar', 'Bulevar del Sur', -612, 13, 1],
    ['gasolinera', 'Gasolina Aurelia', 'Via Aurelia', -1210, 400, 1], ['gasolinera', 'Gasolina Tiburtina', 'Via Tiburtina', -536, 702, -1],
    ['gasolinera', 'Gasolina del Inca', 'Paso de los Andes', 318, -627, -1], ['gasolinera', 'Gasolina Autódromo', 'Acceso Norte', 62, 138, 1],
    ['taller', 'Taller Coral', 'Avenida Coral', 1197, 348, -1], ['taller', 'Taller Saint-Germain', 'Saint-Germain', -655, -182, 1], ['taller', 'Taller Condotti', 'Via Condotti', -1268, 661, 1],
    ['taller', 'Taller del Lago', 'Camino del Lago', -180, -104, -1], ['taller', 'Taller Autódromo', 'Acceso Norte', 70, 262, 1],
    ['gasolinera', 'Gasolina Akiba', 'Calle Akiba', 915, 400, -1], ['taller', 'Taller Ginza', 'Calle Ginza', 745, 205, -1],
  ];
  // ---- regiones y terreno natural ----
  const caja = (x, z, x0, z0, x1, z1, b) => ss(x0 - b, x0, x) * (1 - ss(x1, x1 + b, x)) * ss(z0 - b, z0, z) * (1 - ss(z1, z1 + b, z));
  const rio = TM.RIO = [[-1900, -380], [-1600, -372], [-1446, -360], [-1290, -338], [-1150, -328], [-1010, -328], [-880, -332], [-780, -366], [-698, -390], [-570, -404], [-445, -396], [-330, -330], [-200, -260], [-90, -240]];
  const LAGO = TM.LAGO = [-60, -215, 105, 72];
  const dRio = (x, z) => { if (x > 0 || z < -480 || z > -130) return 999; let m = 999; for (let i = 0; i < rio.length - 1; i++) { const a = rio[i], b = rio[i + 1], dx = b[0] - a[0], dz = b[1] - a[1], t = cl(((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz), 0, 1); m = Math.min(m, H(x - a[0] - dx * t, z - a[1] - dz * t)); } return m; };
  let REL = null; TM.ponRelieve = b => { const s = atob(b); REL = Uint8Array.from(s, c => c.charCodeAt(0)); };
  const relieve = (u, v) => { u = cl(u, 0, .9999) * 127; v = cl(v, 0, .9999) * 127; const i = u | 0, j = v | 0, a = u - i, b = v - j, g = (i, j) => REL[Math.min(j, 127) * 128 + Math.min(i, 127)] / 255; return mix(mix(g(i, j), g(i + 1, j), a), mix(g(i, j + 1), g(i + 1, j + 1), a), b); };
  const PL = { miami: 3.2, paris: 7, roma: 11, pista: 9, tokio: 5.5 };
  TM.region = (x, z) => {
    const m = caja(x, z, 1000, -500, 1420, 790, 70), p = caja(x, z, -1480, -900, -360, 60, 60), r = caja(x, z, -1430, 190, -490, 1030, 60), c = caja(x, z, -240, 250, 620, 690, 70), t = caja(x, z, 655, 165, 955, 730, 42);
    const a = ss(1, .55, H((x - 330) / 620, (z + 600) / 440)); return { m, p, r, c, a, t };
  };
  TM.regionDe = (x, z) => { const q = TM.region(x, z); let n = 'campo', v = .45; for (const [k, w] of [['miami', q.m], ['paris', q.p], ['roma', q.r], ['pista', q.c * .96], ['andes', q.a * 1.2], ['tokio', q.t]]) if (w > v) { v = w; n = k; } return n; };
  const natural = TM.natural = (x, z) => {
    const q = TM.region(x, z), n = ruido(x / 210, z / 210) * .65 + ruido(x / 70 + 9, z / 70) * .35;
    // costa: isla redondeada con playa larga al este y bahía al sureste
    const ang = Math.atan2(z, x), borde = 1 + .035 * Math.sin(ang * 5 + 1) + .025 * Math.sin(ang * 11), e = Math.pow(Math.pow(Math.abs(x + 40) / 1560, 3.2) + Math.pow(Math.abs(z + 20) / 1260, 3.2), 1 / 3.2) / borde;
    let costa = (1 - e) * 900; costa = Math.min(costa, (1430 + (ox(z) - 1322) * .9 - x) * 1.0 + (z < -460 || z > 760 ? 30 : 0)); costa = Math.min(costa, (H((x - 860) / 300, (z - 960) / 190) - 1) * 190);
    let h = 5 + n * 13 * ss(20, 240, costa); h = mix(h, PL.miami, q.m); h = mix(h, PL.paris, q.p); h = mix(h, PL.roma, q.r); h = mix(h, PL.pista, q.c); h = mix(h, PL.tokio, q.t);
    if (q.a > 0 && REL) { const R = relieve((x + 330) / 1300, (z + 1060) / 920); h += q.a * (20 + Math.pow(R, 1.15) * 330); const pl = ss(125, 70, H((x - 400) / 1.15, z + 690)); h = mix(h, 118, pl * .96); }
    h = mix(-9, h, ss(-26, 46, costa)); if (costa < 60) h = Math.min(h, mix(-9, 3.4, ss(-30, 44, costa)));
    const d = dRio(x, z); if (d < 60) h = mix(-4.5, h, ss(21, 31, d)); const l = H((x - LAGO[0]) / LAGO[2], (z - LAGO[1]) / LAGO[3]); if (l < 1.5) h = mix(-5, h, ss(.92, 1.25, l)); return h;
  };

  // ---- de trazos a grafo ----
  const spline = (P, cer, paso) => {
    const n = P.length, out = [], g = i => cer ? P[(i + n) % n] : P[cl(i, 0, n - 1)];
    for (let i = 0; i < (cer ? n : n - 1); i++) { const a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2), L = H(c[0] - b[0], c[1] - b[1]), k = Math.max(1, Math.round(L / paso));
      const d1 = Math.max(1, H(b[0] - a[0], b[1] - a[1])), d2 = Math.max(1, L), d3 = Math.max(1, H(d[0] - c[0], d[1] - c[1])), m = (p, q, r, da, db, j) => ((q[j] - p[j]) / da - (r[j] - p[j]) / (da + db) + (r[j] - q[j]) / db) * d2;
      for (let s = 0; s < k; s++) { const t = s / k, t2 = t * t, t3 = t2 * t; out.push([0, 1].map(j => { const m1 = (i || cer) ? m(a, b, c, d1, d2, j) : c[j] - b[j], m2 = (i < n - 2 || cer) ? m(b, c, d, d2, d3, j) : c[j] - b[j]; return (2 * t3 - 3 * t2 + 1) * b[j] + (t3 - 2 * t2 + t) * m1 + (-2 * t3 + 3 * t2) * c[j] + (t3 - t2) * m2; })); } }
    if (!cer) out.push(P[n - 1].slice()); return out;
  };
  TM.armarGrafo = () => {
    const L = V.map(v => ({ v, p: spline(v.pts, v.cerrada, 7), cut: [] })); L.forEach(l => { if (l.v.cerrada) l.p.push(l.p[0].slice()); });
    const grid = new Map(), G = 40; L.forEach((l, i) => { for (let s = 0; s < l.p.length - 1; s++) { const a = l.p[s], b = l.p[s + 1]; for (let x = Math.floor((Math.min(a[0], b[0]) - 14) / G); x <= Math.floor((Math.max(a[0], b[0]) + 14) / G); x++) for (let z = Math.floor((Math.min(a[1], b[1]) - 14) / G); z <= Math.floor((Math.max(a[1], b[1]) + 14) / G); z++) { const k = x + ',' + z; grid.has(k) || grid.set(k, []); grid.get(k).push([i, s]); } } });
    const visto = new Set(), toca = (i, s, t) => L[i].cut.push(s + t);
    for (const c of grid.values()) for (let a = 0; a < c.length; a++) for (let b = a + 1; b < c.length; b++) { const [i, s] = c[a], [j, r] = c[b]; if (i == j) continue; const k = i < j ? i + '.' + s + '.' + j + '.' + r : j + '.' + r + '.' + i + '.' + s; if (visto.has(k)) continue; visto.add(k);
      const p = L[i].p[s], q = L[i].p[s + 1], u = L[j].p[r], w = L[j].p[r + 1], d = (q[0] - p[0]) * (w[1] - u[1]) - (q[1] - p[1]) * (w[0] - u[0]); if (Math.abs(d) < 1e-9) continue; const t = ((u[0] - p[0]) * (w[1] - u[1]) - (u[1] - p[1]) * (w[0] - u[0])) / d, m = ((u[0] - p[0]) * (q[1] - p[1]) - (u[1] - p[1]) * (q[0] - p[0])) / d; if (t >= 0 && t <= 1 && m >= 0 && m <= 1) { toca(i, s, t); toca(j, r, m); } }
    L.forEach((l, i) => { if (l.v.cerrada) return; for (const fin of [0, 1]) { const e = fin ? l.p[l.p.length - 1] : l.p[0]; toca(i, fin ? l.p.length - 2 : 0, fin); const mejor = new Map(); for (const [j, s] of grid.get(Math.floor(e[0] / G) + ',' + Math.floor(e[1] / G)) || []) { if (i == j) continue; const a = L[j].p[s], b = L[j].p[s + 1], dx = b[0] - a[0], dz = b[1] - a[1], t = cl(((e[0] - a[0]) * dx + (e[1] - a[1]) * dz) / (dx * dx + dz * dz), 0, 1), d = H(e[0] - a[0] - dx * t, e[1] - a[1] - dz * t); if (d < 13 && (!mejor.has(j) || d < mejor.get(j)[2])) mejor.set(j, [s, t, d]); } for (const [j, [s, t]] of mejor) toca(j, s, t); } });
    const N = [], E = [], en = (l, k) => { const s = Math.min(l.p.length - 2, Math.floor(k)), t = k - s; return [0, 1].map(j => mix(l.p[s][j], l.p[s + 1][j], t)); };
    const nodo = p => { for (const n of N) if (H(n.sx / n.c - p[0], n.sz / n.c - p[1]) < 15) { n.sx += p[0]; n.sz += p[1]; n.c++; return n; } const n = { id: N.length, sx: p[0], sz: p[1], c: 1, e: [] }; N.push(n); return n; };
    L.forEach(l => { l.cut.sort((a, b) => a - b); l.n = []; for (const k of l.cut) { const n = nodo(en(l, k)), u = l.n[l.n.length - 1]; if (u && u.n == n) { u.k1 = k; continue; } l.n.push({ n, k0: k, k1: k }); } }); N.forEach(n => { n.x = n.sx / n.c; n.z = n.sz / n.c; });
    L.forEach(l => { const q = l.n, m = q.length, T = TIPOS[l.v.tipo]; const tramo = (a, b, k0, k1, vuelta) => { const pts = [[a.x, a.z]]; if (!vuelta) { for (let s = Math.ceil(k0); s <= k1; s++) pts.push(l.p[s]); } else { for (let s = Math.ceil(k0); s < l.p.length - 1; s++) pts.push(l.p[s]); for (let s = 0; s <= k1; s++) pts.push(l.p[s]); } pts.push([b.x, b.z]); const P = pts.filter((p, i) => i == 0 || i == pts.length - 1 || (H(p[0] - a.x, p[1] - a.z) > 5 && H(p[0] - b.x, p[1] - b.z) > 5)).map(p => [p[0], 0, p[1]]);
        const e = { id: E.length, a, b, tipo: l.v.tipo, nombre: l.v.nombre, hw: T.hw, sw: T.sw, car: T.car, uni: !!T.uni, vel: T.vel, riel: !!T.riel, p: P, tunel: l.v.tunel || null, suave: l.v.suave }; E.push(e); a.e.push(e); b.e.push(e); };
      for (let i = 0; i < m - 1; i++) tramo(q[i].n, q[i + 1].n, q[i].k1, q[i + 1].k0); if (l.v.cerrada && m > 1 && q[m - 1].n != q[0].n) tramo(q[m - 1].n, q[0].n, q[m - 1].k1, q[0].k0, true); });
    // alturas: se relajan sobre toda la red para que no haya escalones ni cuestas imposibles
    const ag = (x, z) => { let h = natural(x, z); return Math.max(h, 2.6); };
    N.forEach(n => { n.y = ag(n.x, n.z); }); E.forEach(e => e.p.forEach((p, i) => { p[1] = ag(p[0], p[2]); p.n = p[1]; }));
    E.forEach(e => { e.p[0] = e.a.pt = e.a.pt || Object.assign([e.a.x, e.a.y, e.a.z], { n: e.a.y }); e.p[e.p.length - 1] = e.b.pt = e.b.pt || Object.assign([e.b.x, e.b.y, e.b.z], { n: e.b.y }); });
    for (let it = 0; it < 420; it++) { const k = it < 300 ? .012 : 0; E.forEach(e => { const p = e.p; for (let i = 1; i < p.length - 1; i++) p[i][1] += ((p[i - 1][1] + p[i + 1][1]) / 2 - p[i][1]) * .8 + (p[i].n - p[i][1]) * k; }); N.forEach(n => { let s = 0, c = 0; n.e.forEach(e => { const q = e.p[0] == n.pt ? e.p[1] : e.p[e.p.length - 2]; s += q[1]; c++; }); n.pt[1] += (s / c - n.pt[1]) * .8 + (n.pt.n - n.pt[1]) * k; }); }
    // pendiente máxima: se baja cada punto hasta cumplir el límite (en los montes la pista queda en corte, nunca flotando)
    const P = new Set(); E.forEach(e => e.p.forEach(p => { p.lo = p[1]; P.add(p); }));
    for (let it = 0, mov = 1; it < 60 && mov; it++) { mov = 0; E.forEach(e => { const M = e.suave ? .1 : .065, p = e.p, paso = (a, b) => { const d = H(a[0] - b[0], a[2] - b[2]) * M; if (b.lo > a.lo + d + 1e-4) { b.lo = a.lo + d; mov = 1; } }; for (let i = 1; i < p.length; i++) paso(p[i - 1], p[i]); for (let i = p.length - 1; i; i--) paso(p[i], p[i - 1]); }); }
    P.forEach(p => { p[1] = p.lo; }); for (let it = 0; it < 40; it++) E.forEach(e => { const p = e.p; for (let i = 1; i < p.length - 1; i++) p[i][1] += ((p[i - 1][1] + p[i + 1][1]) / 2 - p[i][1]) * .5; });
    E.forEach(e => { if (e.nombre == 'Puente del Mar') e.p.forEach(p => { const u = ss(1270, 1150, p[0]) * ss(430, 600, p[0]); p[1] += u * 13 * 1; }); });
    N.forEach(n => { n.y = n.pt[1]; });
    E.forEach(e => { e.p = e.p.map(p => [p[0], p[1], p[2]]); let s = 0; e.s = [0]; for (let i = 1; i < e.p.length; i++) { s += H(e.p[i][0] - e.p[i - 1][0], e.p[i][2] - e.p[i - 1][2]); e.s.push(s); } e.len = s; e.reg = TM.regionDe(...(m => [m[0], m[2]])(e.p[e.p.length >> 1])); if (e.reg == 'campo' || e.reg == 'andes' || e.reg == 'pista') { if (e.tipo == 'calle' || e.tipo == 'avenida') { e.sw = 0; e.campo = 1; } } });
    return { N, E };
  };
  // punto y dirección a una distancia s del tramo
  TM.enTramo = (e, s, o = {}) => { s = cl(s, 0, e.len); const S = e.s; let a = 0, b = S.length - 1; while (b - a > 1) { const m = a + b >> 1; if (S[m] <= s) a = m; else b = m; } const p = e.p[a], q = e.p[a + 1], L = S[a + 1] - S[a] || 1, t = (s - S[a]) / L; o.x = mix(p[0], q[0], t); o.y = mix(p[1], q[1], t); o.z = mix(p[2], q[2], t); o.dx = (q[0] - p[0]) / L; o.dz = (q[2] - p[2]) / L; o.dy = (q[1] - p[1]) / L; o.i = a; return o; };
})();
