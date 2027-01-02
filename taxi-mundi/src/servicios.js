/* Servicios: tanque de gasolina, gasolineras, grúa y talleres. Los terrenos salen de TM.SERVICIOS (mapa.js) y se arman en mundo.js. */
(() => {
  const { cl, H } = TM.util, PI = Math.PI, JP = TM.Juego.prototype, UP = TM.Interfaz.prototype, h = TM.h, $$ = TM.plata;
  const LITROS = 50, PRECIO = 2, GRUA = 80, BAJO = .25, RINDE = 13500; TM.TANQUE = { LITROS, PRECIO, GRUA, BAJO };

  // ---------- tanque: cada carro guarda el suyo (S.autos[k].g, de 0 a 1) ----------
  JP.tanque = function (m = this.S.act) { const a = this.S.autos[m]; return a ? a.g ?? 1 : 1; };
  JP.ponTanque = function (v) { const a = this.S.autos[this.S.act]; if (a) a.g = Math.round(cl(v, 0, 1) * 1e5) / 1e5; };
  JP.servCerca = function (t, n = 1) { const y = this.yo, L = this.W.serv.filter(c => c.t == t).map(c => ({ c, d: H(c.px - y.x, c.pz - y.z) })).sort((a, b) => a.d - b.d); return n == 1 ? L[0] && L[0].c : L.slice(0, n).map(q => q.c); };
  // destino del GPS. sv: parada de servicio, sirve hasta en medio de un viaje
  TM.destServ = c => ({ e: c.e, s: c.s, x: c.px, y: c.py, z: c.pz, n: c.n, sv: 1 });
  JP.irA = function (d) { if (!d || this.car || this.viajo) return false; if (!d.sv) { if (this.taxi.via) return false; if (this.taxi.on) this.turnoOff(); } if (!d.e) { const c = this.W.cercaPista(d.x, d.z) || TM.cercano(this.W, d.x, d.z); d.e = c.e; d.s = c.s; } this.gps = d; this.ruT = 0; this.son.clic(); this.aviso('GPS a ' + d.n + '.'); return true; };

  JP.pasoServicios = function (dt) { const y = this.yo, libre = this.modo == 'mundo' && !this.car && !this.viajo && !this.dz, k = libre ? this.W.servEn(y.x, y.z) : null, c = k && k.c; this.enBomba = c && c.t == 'gasolinera' && Math.abs(k.u) < 9 && k.v > -4 && k.v < 8.4 ? c : null; this.enTaller = c && c.t == 'taller' && k.v > -1 ? c : null;
    if (!libre || this.lec) { this.seco = 0; if (this.llena) this.finLlenado(); return; } // en carreras y en la lección no se gasta
    let g = this.tanque(); const L = this.llena;
    if (L) { L.t += dt; const max = Math.min(1, L.g0 + this.S.plata / (LITROS * PRECIO)); g = Math.min(max, g + dt * .14); this.ponTanque(g); L.l = (g - L.g0) * LITROS; L.$ = Math.round(L.l * PRECIO); if (g >= max || !this.enBomba) this.finLlenado(); this.seco = 0; return; }
    const v = y.rap, a = g; if (v > .5) g -= v * dt / RINDE * (.7 + (v / 38) ** 2 * .9) + (y.usaNitro ? dt / 110 : 0); g = Math.max(0, g); if (g != a) this.ponTanque(g); this.seco = g <= 0 ? 1 : 0;
    if (a > BAJO && g <= BAJO) { this.ui.consejo('Te queda poca gasolina. Con esta tecla el GPS te lleva a la gasolinera más cercana.', 'KeyF'); this.son.voz(TM.LOLA.c_gas, 'Lola'); } if (a > 0 && g <= 0) { this.ui.consejo('Te quedaste sin gasolina. Llama a la grúa, o sigue despacito.', 'KeyF'); this.son.voz(TM.LOLA.c_seco, 'Lola'); } };
  JP.llenar = function () { if (this.llena || !this.enBomba) return; const g = this.tanque(); this.llena = { g0: g, t: 0, l: 0, $: 0 }; this.son.puerta(); };
  JP.finLlenado = function () { const L = this.llena; if (!L) return; this.llena = null; if (L.$ > 0) this.paga(-L.$, 'Gasolina'); this.son.uno('tope', .3, { r: 1.5 }); if (this.gps && this.gps.sv) this.gps = null; this.aviso(this.tanque() > .99 ? 'Tanque lleno.' : 'Cargaste ' + Math.round(L.l) + ' litros.'); this.guarda(); };
  // la grúa te deja junto al surtidor más cercano, con unos litros para arrancar
  JP.grua = function () { const c = this.servCerca('gasolinera'); if (!c) return; const p = c.P(-1, 4.5, .12), k = Math.cos(c.rot), q = Math.sin(c.rot), $ = Math.min(GRUA, this.S.plata); this.ui.negro(); this.yo.en(p[0], p[2], Math.atan2(-k, q), p[1]); this.camYa = 1; this.estre = this.calor = 0; this.polis = []; if (this.gps && this.gps.sv) this.gps = null; if (this.taxi.via) this.taxi.via.conf = Math.max(0, this.taxi.via.conf - 12); if ($) this.paga(-$, 'Grúa'); this.ponTanque(Math.max(this.tanque(), this.S.plata < 20 ? .4 : .06)); this.seco = 0; this.aviso(this.S.plata < 20 ? 'La grúa te dejó en ' + c.n + '. Lola te invita media carga.' : 'La grúa te dejó en ' + c.n + '. Llena el tanque.'); };

  // ---------- sitio donde se arregla el carro: tu casa o un taller ----------
  JP.irSitio = function () { const c = this.sitio; if (!c) return this.irCasa(); const p = c.P(0, 6.4, .12); this.yo.en(p[0], p[2], c.rot + PI, p[1]); this.cam.r = this.yo.rot; this.camYa = 1; };

  // ---------- lo que hace la tecla F ----------
  const antes = UP.accion; UP.accion = function () { const J = this.J, y = J.yo; if (J.car || J.viajo || J.lec) return antes.call(this); if (J.llena) return { t: 'Parar de llenar', f: () => J.finLlenado() }; const g = J.tanque();
    if (J.enBomba && y.rap < 3 && g < .985) return J.S.plata >= PRECIO ? { t: 'Llenar el tanque · ' + $$(Math.min(J.S.plata, Math.ceil((1 - g) * LITROS * PRECIO))), f: () => J.llenar() } : J.seco ? { t: 'Pedir ayuda a Lola', f: () => J.grua() } : null; if (J.enTaller && y.rap < 4 && !J.taxi.via) return { t: 'Entrar al taller', f: () => this.garaje(0, J.enTaller) }; if (J.seco && y.rap < 9) return { t: 'Llamar a la grúa · ' + $$(Math.min(GRUA, J.S.plata)), f: () => J.grua() };
    const a = antes.call(this); return a || (g <= BAJO && !(J.gps && J.gps.sv) ? { t: 'Ir a la gasolinera más cercana', f: () => J.irA(TM.destServ(J.servCerca('gasolinera'))) } : null); };

  // ---------- luces y marcas ----------
  JP.dibujaServicios = function (g) { const c = g.cam.position, y = this.yo, fa = Math.min(1, g.u.uFarol.value); for (const s of this.W.serv) { const d = H(s.x - c.x, s.z - c.z); if (d > 420) continue; const P = s.P, gas = s.t == 'gasolinera'; if (fa > .15) for (const u of gas ? [-5.4, 0, 5.4] : [-3.95, 3.95]) { const p = P(u, gas ? 1.7 : -3.4, .2); g.luces.pon(p[0], p[1], p[2], s.rot, 1, .88, .68, fa * (gas ? .5 : .42), gas ? 4.6 : 3.8, gas ? 7 : 5, 0); for (const v of gas ? [4.6, -1.2] : [-2.2, -5.4]) { const q = P(u, v, gas ? 4.6 : 4.8); g.halos.pon(q[0], q[1], q[2], gas ? .8 : .7, 1, .9, .7, fa * .35); } }
      if (this.modo != 'mundo' || this.car || this.lec || this.viajo) continue; const dy = H(s.x - y.x, s.z - y.z); if (dy > 130) continue; if (gas && !this.enBomba && this.tanque() < .985) { const p = P(0, 4.5, .1); g.faro(p[0], p[1], p[2], 2.6, 5, '#ffd23f'); } if (!gas && !this.enTaller && !this.taxi.via) { const p = P(0, 6.4, .1); g.faro(p[0], p[1], p[2], 2.6, 5, '#ff9a4a'); } } };

  // ---------- tablero: medidor de gasolina y cuenta del surtidor ----------
  const arma = UP.arma; UP.arma = function () { arma.call(this); this.vel.append(h('div', { class: 'gas', 'aria-label': 'Gasolina' }, TM.signo('gas'), h('div', { class: 'nit' }, this.vg = h('i')))); this.lle = h('div', { id: 'llena', hidden: true, role: 'status' }, h('b', {}, 'Llenando el tanque'), this.llT = h('span', { class: 'num' }), h('div', { class: 'nit' }, this.llB = h('i'))); this.hud.append(this.lle); };
  const cuadro = UP.cuadro; UP.cuadro = function (dt) { cuadro.call(this, dt); if (this.hud.hidden) return; const J = this.J, g = J.tanque(), L = J.llena; this.vg.style.transform = 'scaleX(' + g.toFixed(3) + ')'; const b = J.car ? 'gas' : g <= .1 ? 'gas seco' : g <= BAJO ? 'gas bajo' : 'gas', e = this.vg.parentNode.parentNode; if (e.className != b) e.className = b; if (this.lle.hidden == !!L) this.lle.hidden = !L; if (L) { this.llT.textContent = Math.round(L.l) + ' litros · ' + $$(L.$); this.llB.style.transform = 'scaleX(' + g.toFixed(3) + ')'; } };

  // pictogramas dibujados: surtidor y llave de tuercas
  const SIG = { gas: 'M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16zM6.500 6h5v4h-5zM14 12h1.500a1.500 1.500 0 0 1 1.500 1.500V17a1.500 1.500 0 0 0 3 0V9l-3-3', taller: 'M21 7.500a5 5 0 0 1-6.700 4.700L7 19.500a2.100 2.100 0 0 1-3-3l7.300-7.300A5 5 0 0 1 17.500 3l-2.800 2.800 1 2.500 2.500 1z' };
  TM.signo = k => { const N = 'http://www.w3.org/2000/svg', s = document.createElementNS(N, 'svg'), p = document.createElementNS(N, 'path'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('class', 'sig'); s.setAttribute('aria-hidden', 'true'); p.setAttribute('d', SIG[k]); p.setAttribute('fill-rule', 'evenodd'); s.append(p); return s; }; TM.SIGNO = SIG;
})();
