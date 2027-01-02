/* Lección de manejo dentro del mundo (11 pasos con Lola, la voz de la central) y consejos de primera vez. */
(() => {
  const { cl, H } = TM.util, PI = Math.PI;
  const TEC = { KeyW: 'W', KeyA: 'A', KeyS: 'S', KeyD: 'D', Space: 'Espacio', ShiftLeft: 'Shift', KeyC: 'C', KeyT: 'T', KeyF: 'F', KeyM: 'M', KeyR: 'R', KeyN: 'N', KeyP: 'P', KeyH: 'H', KeyY: 'Y', KeyG: 'G' };
  const TAC = { KeyW: 'Gas', KeyA: '◀', KeyS: 'Freno', KeyD: '▶', Space: 'Mano', ShiftLeft: 'Nitro', KeyT: 'Taxi', KeyF: 'Usar', KeyM: 'Menú', KeyP: 'Menú', KeyC: 'Arrastra' };
  const MAN = { KeyW: 'RT', KeyA: 'Palanca ◀', KeyS: 'LT', KeyD: 'Palanca ▶', Space: 'A', ShiftLeft: 'B', KeyC: 'Y', KeyT: 'Cruceta ▲', KeyF: 'X', KeyM: 'View', KeyR: 'Cruceta ▼', KeyP: 'Menu', KeyH: 'RB' };
  // nombre de la tecla según con qué se esté jugando: teclado, mando o pantalla táctil
  TM.nomTecla = (J, k) => (J.ui.tactil ? TAC[k] : J.conMando ? MAN[k] : 0) || TEC[k] || k;
  const OTRA = { KeyW: 'ArrowUp', KeyA: 'ArrowLeft', KeyS: 'ArrowDown', KeyD: 'ArrowRight', ShiftLeft: 'ShiftRight' };

  const PASOS = [
    { t: 'Acelera', d: 'Mantén la tecla y llega hasta el círculo.', k: ['KeyW'], ini: L => L.pon([[62, 0]]), ok: L => L.aros.length ? L.cerca(62) : 1 },
    { t: 'Dobla', d: 'Pasa por dentro de los tres círculos.', k: ['KeyA', 'KeyD'], ini: L => L.pon([[48, 2], [88, -1.6], [128, 2]]), ok: L => 1 - L.aros.length / 3 },
    { t: 'Frena', d: 'Detente dentro del círculo. Si sigues apretando, el carro va en reversa.', k: ['KeyS'], ini: L => L.pon([[72, 0, 6.5]], 1), ok: L => { const a = L.aros[0], y = L.J.yo, d = a ? H(a.x - y.x, a.z - y.z) : 99; if (d > 30 && L.pas) L.pon([[60, 0, 6.5]], 1); return d < 7.5 && y.rap < 1.2 ? 1 : d < 7.5 ? .8 : 0; } },
    { t: 'Derrapa', d: 'Toma velocidad y dobla con la tecla apretada. Cada derrape llena tu nitro y da plata.', k: ['Space', 'KeyA', 'KeyD'], ok: (L, dt) => { const y = L.J.yo; if (y.derrape > .3 && y.rap > 6 && y.aire < .1) L.n += dt; return L.n; } },
    { t: 'Usa el nitro', d: 'Es la barra celeste bajo la velocidad. Apriétalo en una recta.', k: ['ShiftLeft', 'KeyW'], ini: L => { L.J.yo.nitro = 1; }, ok: (L, dt) => { if (L.J.yo.usaNitro) L.n += dt; return L.n / .9; } },
    { t: 'Mira alrededor', d: 'Cambia de cámara con la tecla o arrastra el mouse.', dt: 'Arrastra el dedo por la pantalla para mirar.', k: ['KeyC'], ini: L => { L.cam = L.J.cam.m; }, ok: L => L.J.cam.m != L.cam || Math.abs(L.J.cam.ox) > .5 ? 1 : 0 },
    { t: 'Abre tu turno', d: 'Se enciende el letrero del techo y la gente te empieza a llamar.', k: ['KeyT'], ini: L => { if (L.J.taxi.on) L.J.turno(false); }, ok: L => L.J.taxi.on ? 1 : 0 },
    { t: 'Recoge a Lucía', d: 'Sigue las flechas amarillas y detente a su lado, dentro del círculo.', k: ['KeyS'], ini: L => { L.lucia(); }, ok: L => { const T = L.J.taxi; if (T.via) return 1; if (!T.on) { L.J.turno(true); } if (!T.cl.length) L.lucia(); return 0; } },
    { t: 'Llévala a su destino', d: 'Llegar rápido da propina. Los golpes se la quitan: la barra rosada es su comodidad.', ini: L => { L.viajes = L.J.S.est.viajes; }, ok: L => { const T = L.J.taxi; if (L.J.S.est.viajes > L.viajes) return 1; if (!T.via) { L.ir(7); return 0; } return cl(1 - (T.via.d || 400) / 400, 0, .95); } },
    { t: 'Entra a tu garaje', d: 'Tu casa es la casita celeste del mapa. Párate en su círculo y entra.', d2: 'Aquí compras carros, mejoras, pintura y neones. Mira lo que quieras y sal cuando termines.', k: ['KeyF'], ini: L => { const J = L.J, c = J.casa, m = J.W.cercaPista(c.sx, c.sz) || TM.cercano(J.W, c.sx, c.sz); if (J.taxi.on) J.turno(false); J.gps = { e: m.e, s: m.s, x: c.sx, z: c.sz, y: c.y, n: 'Tu garaje' }; J.ruT = 0; }, ok: L => { const a = L.J.ui.abierta; if (a == 'garaje') L.dentro = 1; return L.dentro ? a == 'garaje' ? .7 : 1 : 0; } },
    { t: 'Abre el mapa', d: 'Ahí ves todo el mundo: París, Roma, los Andes y las carreras.', d2: 'Toca cualquier lugar y el GPS te lleva. Cierra el mapa para terminar.', k: ['KeyM'], ok: L => { const a = L.J.ui.abierta; if (a == 'mapa') L.dentro = 1; return L.dentro ? a == 'mapa' ? .7 : 1 : 0; } },
  ];

  // lo que dice Lola en cada paso (TM.LOLA, en frases.js)
  const HABLA = ['acelera', 'dobla', 'frena', 'derrapa', 'nitro', 'camara', 'turno', 'recoge', 'lleva', 'garaje', 'mapa'];

  TM.Leccion = class {
    constructor(J) { this.J = J; this.i = -1; this.aros = []; this.fin = 0; const W = J.W, m = W.cercaPista(TM.ox(190), 190) || TM.cercano(W, TM.ox(190), 190), dir = m.dz < 0 ? 1 : -1, p = W.sec(m.e, m.s, TM.carril(m.e, 0, dir)); J.turnoOff(); J.estre = J.calor = 0; J.polis = []; J.yo.en(p[0], p[2], Math.atan2(-m.dx * dir, -m.dz * dir), p[1] + .05); J.yo.nitro = .6; J.camYa = 1; J.cam.m = 0; J.ui.negro(); J.limpiaTrafico(); this.ir(0); }
    get calma() { return this.i < 6; }
    ir(i) { this.i = i; this.n = 0; this.t = 0; this.esp = 0; this.dentro = 0; this.aros = []; const p = PASOS[i]; if (!p) return this.termina(); p.ini && p.ini(this); this.J.ui.leccion(this, p, PASOS.length); this.habla(); }
    habla() { const i = this.i; clearTimeout(this.hT); this.hT = setTimeout(() => this.J.son.voz(TM.LOLA[HABLA[i]], 'Lola'), 350); }
    // camino por delante del carro, siguiendo la calle que continúa más derecho
    adelante(n) { const J = this.J, W = J.W, y = J.yo, a = W.cercaPista(y.x, y.z) || TM.cercano(W, y.x, y.z), R = []; let e = a.e, s = a.s, hx = -Math.sin(y.rot), hz = -Math.cos(y.rot), dir = hx * a.dx + hz * a.dz >= 0 ? 1 : -1; if (e.uni) dir = 1; const o = {}; for (let r = 0; r < n; r += 4) { s += dir * 4; if (dir > 0 ? s > e.s1 : s < e.s0) { const nodo = dir > 0 ? e.b : e.a; let b = null, v = -2; for (const q of W.E) { if (q == e || q.tipo == 'pista' || q.a != nodo && q.b != nodo) continue; const d = q.a == nodo ? 1 : -1; if (q.uni && d < 0) continue; TM.enTramo(q, d > 0 ? q.s0 + 2 : q.s1 - 2, o); const c = (o.dx * hx + o.dz * hz) * d; if (c > v) { v = c; b = [q, d]; } } if (!b) break; e = b[0]; dir = b[1]; s = dir > 0 ? e.s0 + 2 : e.s1 - 2; } TM.enTramo(e, s, o); hx = o.dx * dir; hz = o.dz * dir; R.push({ e, s, dir, hx, hz }); } return R; }
    punto(q, u) { const p = this.J.W.sec(q.e, q.s, TM.carril(q.e, 0, q.dir)); return [p[0] - q.hz * u, p[1], p[2] + q.hx * u]; }
    pon(L, para) { const C = this.adelante(L[L.length - 1][0]); this.para = para; this.pas = 0; this.aros = L.map(([d, u, r]) => { const q = C[Math.min(C.length - 1, Math.round(d / 4) - 1)], p = this.punto(q, u); return { x: p[0], y: p[1], z: p[2], r: r || 4.6, hx: q.hx, hz: q.hz, u }; }); this.d0 = L[0][0]; }
    cerca(d0) { const a = this.aros[0], y = this.J.yo; return cl(1 - H(a.x - y.x, a.z - y.z) / d0, 0, .95); }
    lucia() { const J = this.J, W = J.W, T = J.taxi, C = this.adelante(120), q = C.slice(14).reverse().find(q => q.e.sw && q.s > q.e.s0 + 7 && q.s < q.e.s1 - 7) || C[C.length - 1], k = TM.carril(q.e, 0, q.dir) >= 0 ? 1 : -1, p = W.sec(q.e, q.s, k * (q.e.hw + .9)), c = W.sec(q.e, q.s, k * (q.e.hw - 1.6)), D = l => Math.abs(H(l.x2 - p[0], l.z2 - p[2]) - 330), L = W.lugares.filter(l => l.e && l.reg == 'miami').sort((a, b) => D(a) - D(b))[0]; T.cl = [{ e: q.e, s: q.s, x: p[0], y: p[1] + .16, z: p[2], qx: c[0], qz: c[2], v4: 1, c: [1, .84, .4], tipo: TM.TIPOS[0], n: 'Lucía', L, tar: 120, ev: false, rot: 0 }]; T.obj = null; }
    paso(dt) { const J = this.J, p = PASOS[this.i], y = J.yo, u = J.ui; if (!p || J.modo == 'menu') return; if (J.pausa && !['garaje', 'mapa'].includes(u.abierta)) { u.lecVer(false); return; } u.lecVer(!u.abierta || u.abierta == 'garaje' || u.abierta == 'mapa'); this.t += dt;
      // círculos: se cumplen al pasar; si te los saltas, aparecen otra vez más adelante
      const a = this.aros[0]; if (a && !this.esp) { const dx = a.x - y.x, dz = a.z - y.z, d = H(dx, dz), del = dx * a.hx + dz * a.hz; if (d < a.r + 1.2) { if (!this.para) { this.aros.shift(); J.son.clic(); J.son.nota && J.son.ok && J.son.nota('arpa', 76 + (3 - this.aros.length) * 3, J.son.c.currentTime, .3, .5, J.son.ui); } } else if (del < -9 || d > 210) { if (this.para) this.pas = 1; else this.pon(this.aros.map((q, i) => [45 + i * 40, q.u, q.r])); } }
      if (this.esp) { this.esp -= dt; if (this.esp <= 0) this.ir(this.i + 1); return; }
      const v = cl(p.ok(this, dt) || 0, 0, 1); if (PASOS[this.i] != p) return; u.lecAvance(v, this.t > 30 && !u.abierta, this.dentro && p.d2); if (v >= 1) { this.esp = .9; this.aros = []; J.son.bien(); if (this.i < 7 || this.i > 8) J.son.voz(TM.LOLA[['bien', 'bien2', 'bien3'][this.i % 3]], 'Lola'); u.lecBien(); } }
    dibuja(g) { this.aros.forEach((a, i) => g.faro(a.x, a.y, a.z, a.r, i ? 3 : 8, i ? '#8f6bff' : '#ffd23f')); }
    salta() { if (!this.esp) { if (this.i == 7 || this.i == 8) this.J.turnoOff(); this.ir(this.i == 7 ? 9 : this.i + 1); } }
    sale() { const J = this.J; clearTimeout(this.hT); J.lec = null; J.S.tut = 1; J.guarda(); J.ui.leccion(null); }
    termina() { const J = this.J; this.sale(); J.gps = null; const nueva = !J.S.lic; J.S.lic = 1; if (nueva) { J.paga(500, 'Licencia de taxista'); J.xp(40); } J.son.gana(1); setTimeout(() => J.son.voz(TM.LOLA.licencia, 'Lola'), 900); J.ui.licencia(nueva); }
  };

  // ---------- consejos: cada uno sale una sola vez, cuando hace falta ----------
  const CONS = [
    ['taxi', J => J.t > 40 && !J.S.est.viajes && !J.taxi.on && !J.car, 'Abre tu turno y la gente te llamará. Es la forma más rápida de ganar plata.', 'KeyT'],
    ['policia', J => J.estre > 0, 'Te busca la policía. Aléjate hasta que se apaguen las estrellas; si te alcanzan, pagas multa.'],
    ['dano', J => J.S.op.dano && J.golpes() > .08, 'Tu carro se golpeó. Arréglalo en un taller o en tu casa. En Opciones eliges si el daño es real o no.'],
    ['conf', J => J.taxi.via && J.taxi.via.conf < 62, 'Tu pasajero se está asustando. Sin golpes ni derrapes, la barra rosada se cuida y la propina sube.'],
    ['lluvia', J => J.g.lluviaOn && J.yo.rap > 8, 'Con lluvia la pista resbala: frena antes de la curva.'],
    ['campo', J => J.yo.tipo == 0 && J.yo.rap > 11, 'Fuera de la pista pierdes agarre. Unas mejores llantas ayudan.'],
    ['nitro', J => J.yo.nitro < .04, 'Te quedaste sin nitro. Derrapa para llenarlo otra vez.', 'Space'],
    ['carrera', J => !J.car && !J.taxi.via && TM.CARRERAS.some(d => { const p = J.inicio(d); return H(p[0] - J.yo.x, p[2] - J.yo.z) < 70; }), 'Ese círculo rosado es una carrera. Párate encima, apuesta y corre.', 'KeyF'],
    ['tokio', J => J.reg == 'tokio' && !J.car, 'Llegaste a Tokio. Busca el cruce gigante, la torre roja y la carrera nocturna.'],
    ['derrape', J => !J.car && !J.dz && !J.taxi.via && TM.DERRAPES.some(d => { const p = J.iniDerr(d); return H(p[0] - J.yo.x, p[2] - J.yo.z) < 70; }), 'Ese círculo morado es un desafío de derrape. Párate encima y gana una medalla.', 'KeyF'],
    ['postal', J => J.cercaP && !J.car && !J.dz, 'Hay una postal escondida cerca: mira el cuadrito crema del minimapa.'],
    ['mejora', J => J.S.plata >= 1300 && !J.car && !Object.values(J.S.autos).some(a => Object.values(a.m || {}).some(n => n > 0)), 'Ya te alcanza para mejorar el motor o las llantas. Ve a tu garaje: la casita celeste del mapa.'],
    ['nivel', J => J.nivel >= 2 && !J.car, 'Cada nivel abre carreras con premios más grandes. Míralas todas en la pausa.', 'KeyP'],
    ['amigos', J => J.red && J.red.on && J.red.P.size > 0, 'Hay alguien más en la ciudad. Con las teclas 1 a 8 le hablas; párate a su lado y usa la tecla para subir a su carro.', 'KeyF'],
    ['taller', J => !J.taxi.via && !J.car && J.W.serv.some(c => c.t == 'taller' && H(c.x - J.yo.x, c.z - J.yo.z) < 75), 'Ese taller pinta, decora y mejora tu carro. Entra despacio y usa la tecla.', 'KeyF'],
    ['camara', J => J.t > 100 && J.cam.m == 0 && J.yo.rap > 12 && !J.ui.tactil, 'Hay siete vistas. Prueba la de adentro del carro.', 'KeyC'],
    ['radio', J => J.t > 150 && !J.ui.tactil, 'Cada ciudad tiene su emisora. Con esta tecla eliges otra.', 'KeyN'],
  ];
  let ta = 0, tb = 0, esp = 6;
  TM.consejos = (J, dt) => { if (J.modo != 'mundo' || J.ui.abierta || J.lec || !J.S.op.tips) return; const y = J.yo; // atorado: éste sí se repite
    ta = (J.K.KeyW || J.K.ArrowUp) && y.rap < .8 && !J.quieto && !J.viajo ? ta + dt : 0; tb -= dt; if (ta > 2.5 && tb < 0) { tb = 30; ta = 0; J.ui.consejo('¿Atorado? Vuelve a la calle.', 'KeyR'); J.son.voz(TM.LOLA.c_atorado, 'Lola'); return; }
    if ((esp -= dt) > 0) return; esp = .5; const S = J.S.tips, c = CONS.find(c => !S[c[0]] && c[1](J)); if (!c) return; S[c[0]] = 1; esp = 14; J.ui.consejo(c[2], c[3]); J.son.voz(TM.LOLA['c_' + c[0]], 'Lola'); };
})();
