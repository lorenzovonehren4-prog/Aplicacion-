// Duelo Real: pantallas, sala, armas y partida. Creado por Von Ehren.
(function () {
  'use strict';
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const PRUEBA = new URLSearchParams(location.search).has('prueba');

  // ---------- Armas (lo que ve el celular; el daño lo decide el servidor) ----------
  const ARMAS = {
    pistola: { nombre: 'Pistola', cargador: 12, recarga: 1.2, cadencia: 0.25, auto: false, zoom: 1.25, mira: 'cruz', fuerza: 0.8 },
    escopeta: { nombre: 'Escopeta', cargador: 6, recarga: 2.2, cadencia: 0.8, auto: false, zoom: 1.15, mira: 'escopeta', fuerza: 1.6, perdigones: 9 },
    subfusil: { nombre: 'Subfusil', cargador: 30, recarga: 1.8, cadencia: 0.085, auto: true, zoom: 1.3, mira: 'cruz', fuerza: 0.5 },
    rifle: { nombre: 'Rifle', cargador: 25, recarga: 2.0, cadencia: 0.125, auto: true, zoom: 1.8, mira: 'punto', fuerza: 0.7 },
    francotirador: { nombre: 'Sniper', cargador: 4, recarga: 2.6, cadencia: 1.3, auto: false, zoom: 4, mira: 'tele', fuerza: 1.8 },
  };
  // valores de 0 a 100 para las barras del menú y del arsenal
  const FICHAS = {
    pistola: { dano: 45, cadencia: 50, alcance: 55, modos: ['Cerrado', 'Abierto'], mejor: 'Media · 5 a 25 m', txt: 'Confiable y rápida de sacar. Pega más fuerte a media distancia.' },
    escopeta: { dano: 95, cadencia: 18, alcance: 20, modos: ['Cerrado'], mejor: 'Muy corta · 0 a 4 m', txt: 'Devastadora de cerca: 9 perdigones por tiro. De lejos casi no hace nada.' },
    subfusil: { dano: 30, cadencia: 95, alcance: 30, modos: ['Cerrado'], mejor: 'Corta · 0 a 8 m', txt: 'Automático y ligero. Pega más de cerca, ideal para pasillos y cuartos.' },
    rifle: { dano: 50, cadencia: 80, alcance: 75, modos: ['Abierto'], mejor: 'Media y larga · 10 a 45 m', txt: 'Automático con mira de punto rojo. El todoterreno.' },
    francotirador: { dano: 100, cadencia: 10, alcance: 100, modos: ['Abierto'], mejor: 'Larga · más de 40 m', txt: 'Mira telescópica de 4×. Cuanto más lejos, más daño: de cerca pierde fuerza.' },
  };
  // multiplicador de daño según la distancia (misma tabla que el servidor, solo para mostrarlo)
  const RANGO = {
    pistola: [[0, 0.9], [5, 1], [10, 1.2], [20, 1.2], [30, 0.9], [45, 0.55], [70, 0.3]],
    escopeta: [[0, 1.2], [3, 1], [6, 0.75], [10, 0.45], [16, 0.2], [25, 0.1]],
    subfusil: [[0, 1.35], [4, 1.3], [8, 1], [15, 0.7], [25, 0.4], [40, 0.25]],
    rifle: [[0, 0.9], [8, 1], [25, 1.1], [45, 1], [70, 0.7], [100, 0.45]],
    francotirador: [[0, 0.75], [10, 0.85], [25, 1], [50, 1.2], [100, 1.3], [200, 1.1]],
  };
  function multRango(a, d) {
    const t = RANGO[a]; if (!t) return 1;
    if (d <= t[0][0]) return t[0][1];
    for (let i = 1; i < t.length; i++) if (d <= t[i][0]) { const [x0, y0] = t[i - 1], [x1, y1] = t[i]; return y0 + (y1 - y0) * (d - x0) / (x1 - x0); }
    return t[t.length - 1][1];
  }
  // colores para elegir la ropa
  const COLORES = [
    ['#111111', 'Negro'], ['#f4f4f4', 'Blanco'], ['#8a8f98', 'Gris'], ['#d62828', 'Rojo'], ['#f77f00', 'Naranja'],
    ['#fcbf49', 'Amarillo'], ['#2a9d4b', 'Verde'], ['#1f4d2b', 'Verde oscuro'], ['#4cc9f0', 'Celeste'], ['#1d4ed8', 'Azul'],
    ['#14213d', 'Azul marino'], ['#3b5b8a', 'Jean'], ['#7b2cbf', 'Morado'], ['#ff70a6', 'Rosado'], ['#6f4518', 'Marrón'], ['#d8c3a0', 'Beige'],
  ];
  const nombreColor = c => (COLORES.find(x => x[0] === c) || [0, ''])[1];
  const EQ = { A: 'Alfa', B: 'Bravo' };
  const otroEq = e => (e === 'A' ? 'B' : 'A');
  const MODO_ARMA = { pistola: 'Los dos terrenos', escopeta: 'Espacio cerrado', subfusil: 'Espacio cerrado', rifle: 'Espacio abierto', francotirador: 'Espacio abierto' };
  const barras = f => `<div class="stat">Daño<i style="--v:${f.dano}%"></i></div><div class="stat">Cadencia<i style="--v:${f.cadencia}%"></i></div><div class="stat">Alcance<i style="--v:${f.alcance}%"></i></div>`;
  const JUEGOS = { cerrado: ['pistola', 'escopeta', 'subfusil'], abierto: ['pistola', 'rifle', 'francotirador'] };
  const ICONOS = {
    pocion: '<path d="M17 2h10v5l6 7v8a3 3 0 0 1-3 3H14a3 3 0 0 1-3-3v-8l6-7z" fill="#34d399"/><path d="M20 12h4v3h3v4h-3v3h-4v-3h-3v-4h3z" fill="#fff"/>',
  };

  // ---------- Guardado ----------
  const CLAVE = 'duelo_real_v1';
  const G = Object.assign({ nombre: '', pid: '', cfg: { precision: 'normal', sonido: 'si', vibrar: 'si', mano: 'der' }, victorias: 0, partidas: 0, ropa: { arriba: null, abajo: null }, formato: 1 }, leer());
  G.cfg = Object.assign({ precision: 'normal', sonido: 'si', vibrar: 'si', mano: 'der', mira: 'toque', colorMira: 'lima' }, G.cfg);
  const COLOR_MIRA = { lima: '#b6ff00', amarillo: '#ffe600', cian: '#00e5ff', blanco: '#ffffff' };
  if (!G.pid) G.pid = Math.random().toString(36).slice(2, 12);
  function leer() { try { return JSON.parse(localStorage.getItem(CLAVE)) || {}; } catch (e) { return {}; } }
  function guardar() { try { localStorage.setItem(CLAVE, JSON.stringify(G)); } catch (e) { /* sin espacio */ } }
  guardar();

  // ---------- Estado de la partida ----------
  const S = {
    sala: null, modo: null, formato: 1, host: null, fase: 'menu', jugadores: [], yo: null, el: null, miPolo: null, miEquipo: 'A', perfiles: [],
    armas: [], slot: 0, balas: {}, recargando: null, ultimo: 0, gatillo: false, apuntando: false,
    hp: 100, vivo: true, cura: true, puntos: [0, 0], ronda: 0, listo: false,
    stats: { tiros: 0, aciertos: 0, cabeza: 0, dano: 0, fallos: 0, nadie: 0, otro: 0 }, rival: null, rivalPolo: null,
  };
  window.DR = { S, G, ARMAS, NET, VISION, multRango, disparar: () => disparar() }; // para pruebas

  // ---------- Utilidades ----------
  let tToast = null;
  function toast(msg, ms) {
    const t = $('#toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(tToast); tToast = setTimeout(() => t.classList.remove('on'), ms || 2600);
  }
  function vibrar(p) { if (G.cfg.vibrar === 'si' && navigator.vibrate) try { navigator.vibrate(p); } catch (e) { /* no */ } }
  // pantallas de menú: muestran la barra de arriba (como una app)
  const CON_BARRA = ['s-menu', 's-arsenal', 's-perfil', 's-amigos', 's-tipo', 's-modo', 's-unirse', 's-como', 's-ajustes'];
  function mostrar(id) {
    if (!document.getElementById(id)) id = 's-menu';
    $$('.pantalla').forEach(p => p.classList.toggle('activa', p.id === id));
    document.body.dataset.pantalla = id;
    document.body.classList.toggle('con-barra', CON_BARRA.includes(id));
    $$('#barra [data-tab]').forEach(b => b.classList.toggle('on', b.dataset.tab === id));
  }
  // pestañas: se esconden las que todavía no tienen pantalla
  $$('#barra [data-tab]').forEach(b => {
    if (!document.getElementById(b.dataset.tab)) { b.hidden = true; return; }
    b.addEventListener('click', () => { AUDIO.iniciar(); AUDIO.toque(); mostrar(b.dataset.tab); });
  });
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const swatch = cols => (cols && cols.length ? cols : ['#2c3344']).map(c => `<i style="background:${esc(c)}"></i>`).join('');

  // ---------- 1. Seguridad ----------
  (function () {
    const b = $('#seg-ok'); let n = PRUEBA ? 0 : 3;
    const tic = () => {
      if (n <= 0) { b.disabled = false; b.textContent = 'Entendido, jugaré con cuidado'; return; }
      b.textContent = `Espera ${n}…`; n--; setTimeout(tic, 1000);
    };
    tic();
    b.addEventListener('click', () => {
      AUDIO.iniciar();
      const sala = new URLSearchParams(location.search).get('sala');
      if (sala && /^\d{4}$/.test(sala)) { $('#codigo').value = sala; pintarCodigo(); mostrar('s-unirse'); }
      else mostrar('s-menu');
    });
  })();

  // ---------- 2. Menú y ajustes ----------
  $('#nombre').value = G.nombre;
  $('#nombre').addEventListener('input', e => { G.nombre = e.target.value.trim().slice(0, 16); guardar(); $('#barra-nombre').textContent = nombre(); });
  $$('[data-ir]').forEach(b => b.addEventListener('click', () => { AUDIO.iniciar(); AUDIO.toque(); mostrar(b.dataset.ir); }));
  function pintarAjustes() {
    $$('[data-ajuste]').forEach(s => s.querySelectorAll('button').forEach(b => b.classList.toggle('on', G.cfg[s.dataset.ajuste] === b.dataset.v)));
    AUDIO.activo = G.cfg.sonido === 'si';
    document.body.classList.toggle('zurdo', G.cfg.mano === 'izq');
    $('#mira').style.setProperty('--mc', COLOR_MIRA[G.cfg.colorMira] || COLOR_MIRA.lima);
  }
  $$('[data-ajuste] button').forEach(b => b.addEventListener('click', () => {
    G.cfg[b.parentElement.dataset.ajuste] = b.dataset.v; guardar(); pintarAjustes(); AUDIO.toque();
    if (b.parentElement.dataset.ajuste === 'precision' && VISION.lm) VISION.cargar(G.cfg.precision).catch(() => {});
  }));
  pintarAjustes();
  const nombre = () => G.nombre || 'Jugador';
  function pintarPerfil() {
    $('#p-victorias').textContent = G.victorias; $('#p-partidas').textContent = G.partidas;
    $('#barra-nombre').textContent = nombre();
    const nv = window.PERFIL && PERFIL.nivel ? PERFIL.nivel() : null;
    $('#barra-nivel').textContent = nv && nv.n ? nv.n : Math.min(99, 1 + Math.floor(G.victorias / 2));
  }
  pintarPerfil();
  // vitrina del menú: las armas van rotando con sus barras
  (function () {
    const orden = ['rifle', 'escopeta', 'francotirador', 'subfusil', 'pistola'];
    let i = 0;
    const pintar = () => {
      const a = orden[i], img = $('#vitrina-img');
      img.classList.add('sale');
      setTimeout(() => {
        img.src = `img/arma-${a}.webp`; img.alt = ARMAS[a].nombre;
        $('#vitrina-nombre').textContent = a === 'francotirador' ? 'Francotirador' : ARMAS[a].nombre;
        $('#vitrina-modo').textContent = MODO_ARMA[a];
        $('#vitrina-stats').innerHTML = barras(FICHAS[a]);
        img.classList.remove('sale');
      }, 300);
    };
    $('#vitrina-stats').innerHTML = barras(FICHAS.rifle);
    setInterval(() => { if (document.body.dataset.pantalla === 's-menu' && !document.hidden) { i = (i + 1) % orden.length; pintar(); } }, 4500);
    $('#vitrina').addEventListener('click', () => { AUDIO.iniciar(); AUDIO.toque(); mostrar('s-arsenal'); });
    // arsenal
    $('#arsenal').innerHTML = ['pistola', 'escopeta', 'subfusil', 'rifle', 'francotirador'].map(a => `
      <article class="carta">
        <img src="img/arma-${a}.webp" alt="${ARMAS[a].nombre}" loading="lazy">
        <div class="carta-cab"><b>${a === 'francotirador' ? 'Francotirador' : ARMAS[a].nombre}</b><span class="chips">${FICHAS[a].modos.map(m => `<span class="chip">${m}</span>`).join('')}</span></div>
        <p>${FICHAS[a].txt} Cargador de ${ARMAS[a].cargador}.</p>
        <p class="mejor">Mejor a: <b>${FICHAS[a].mejor}</b></p>
        <div class="stats">${barras(FICHAS[a])}</div>
      </article>`).join('');
  })();

  // ---------- 3/4. Crear o unirse ----------
  const leerFormato = v => (v === 'todos' ? 'todos' : +v || 1);
  const NOMBRE_FORMATO = f => (f === 'todos' ? 'Todos contra todos · 3 a 6' : f === 1 ? 'Duelo · 1 vs 1' : `Equipos · ${f} vs ${f}`);
  function pintarFormato() {
    $$('[data-formato]').forEach(b => b.classList.toggle('on', leerFormato(b.dataset.formato) === G.formato));
    $('#modo-elegido').textContent = NOMBRE_FORMATO(G.formato);
  }
  $$('[data-formato]').forEach(b => b.addEventListener('click', e => {
    e.stopPropagation(); AUDIO.iniciar(); AUDIO.toque();
    G.formato = leerFormato(b.dataset.formato); guardar(); pintarFormato(); mostrar('s-modo');
  }));
  $('.tipo.equipos').addEventListener('click', () => { AUDIO.iniciar(); AUDIO.toque(); G.formato = G.formato === 3 ? 3 : 2; guardar(); pintarFormato(); mostrar('s-modo'); });
  pintarFormato();
  $$('[data-modo]').forEach(b => b.addEventListener('click', async () => {
    AUDIO.toque();
    b.disabled = true;
    try {
      const code = await NET.nuevaSala();
      entrarSala(code, { crear: true, modo: b.dataset.modo, formato: G.formato });
    } catch (e) { toast('No se pudo crear la sala. Revisa tu internet.'); }
    b.disabled = false;
  }));
  function pintarCodigo() {
    const v = $('#codigo').value;
    $$('.digito').forEach((d, i) => { d.textContent = v[i] || ''; d.classList.toggle('lleno', !!v[i]); d.classList.toggle('cursor', i === Math.min(v.length, 3) && v.length < 4); });
  }
  $('#codigo').addEventListener('input', e => { e.target.value = e.target.value.replace(/\D/g, '').slice(0, 4); pintarCodigo(); });
  $('#codigo').addEventListener('keydown', e => { if (e.key === 'Enter') $('#unirse-ok').click(); });
  $('#unirse-ok').addEventListener('click', () => {
    const c = $('#codigo').value;
    if (!/^\d{4}$/.test(c)) { toast('El código tiene 4 números'); return; }
    entrarSala(c, {});
  });

  function entrarSala(code, o) {
    S.sala = code; S.listo = false; S.miPolo = S.miPolo || null;
    $('#sala-codigo').textContent = code;
    $('#sala-modo').textContent = '';
    $('#jugadores').innerHTML = '<li>Conectando…</li>';
    mostrar('s-sala');
    NET.conectar({ sala: code, pid: G.pid, nombre: nombre(), crear: !!o.crear, modo: o.modo, formato: o.formato });
    if (S.miPolo) NET.enviar({ t: 'polo', hist: S.miPolo.hist, colores: S.miPolo.colores });
    enviarRopa();
    pintarPolo();
    // el modelo de detección se baja mientras esperan
    VISION.cargar(G.cfg.precision).catch(() => {});
  }
  function salirSala() {
    if (typeof soltarHorizontal === 'function') soltarHorizontal();
    NET.cerrar(); VISION.parar(); GEO.parar(); soltarPantalla();
    S.sala = null; S.fase = 'menu'; S.listo = false;
    mostrar('s-menu');
  }
  let salirArmado = 0;
  $('#sala-salir').addEventListener('click', salirSala);
  $('#sala-compartir').addEventListener('click', async () => {
    const url = `${location.origin}${location.pathname}?sala=${S.sala}`;
    const txt = `¡Duelo Real! Entra a mi sala con el código ${S.sala}`;
    try {
      if (navigator.share) await navigator.share({ title: 'Duelo Real', text: txt, url });
      else { await navigator.clipboard.writeText(`${txt}: ${url}`); toast('Enlace copiado'); }
    } catch (e) { /* cancelado */ }
  });

  // ---------- Mensajes del servidor ----------
  NET.escuchar('error', m => { toast(m.msg, 4000); });
  NET.escuchar('cerrado', m => {
    if (S.fase === 'menu') return;
    if (m.code === 0) toast('Se perdió la conexión', 3500);
    else if (m.code === 4000) toast('Entraste a la sala desde otra pestaña', 3500);
    terminarJuegoLocal(); salirSala();
  });
  NET.escuchar('reconectando', () => { if (S.fase === 'juego') toast('Reconectando…', 1500); });
  NET.escuchar('aviso', m => toast(m.msg));
  const cacheRopa = {};
  const histRopa = c => (c ? (cacheRopa[c] = cacheRopa[c] || VISION.histDeRopa(c)) : null);
  const tieneRopa = j => !!(j && ((j.ropa && (j.ropa.arriba || j.ropa.abajo)) || j.polo));
  const nombreDe = id => { const j = S.jugadores.find(x => x.id === id); return j ? j.nombre : '—'; };
  NET.escuchar('sala', m => {
    S.faseSrv = m.fase;
    S.modo = m.modo; S.libre = !!m.libre; S.formato = m.formato || 1; S.max = m.max || S.formato * 2; S.host = m.host; S.jugadores = m.jugadores; S.ronda = m.ronda;
    S.yo = m.jugadores.find(j => j.id === G.pid) || null;
    S.miEquipo = S.yo ? S.yo.equipo : 'A';
    const enemigos = m.jugadores.filter(j => j.id !== G.pid && j.equipo !== S.miEquipo);
    S.el = enemigos[0] || null;
    S.rivalPolo = S.el && S.el.polo ? S.el.polo.hist : null;
    // lo que se sabe de la ropa de cada uno de los otros jugadores
    S.perfiles = m.jugadores.filter(j => j.id !== G.pid).map(j => ({
      id: j.id, equipo: j.equipo, nombre: j.nombre,
      polo: j.polo ? j.polo.hist : null, arriba: histRopa(j.ropa && j.ropa.arriba), abajo: histRopa(j.ropa && j.ropa.abajo),
    }));
    const p = m.puntos || { A: 0, B: 0 };
    S.puntosTodos = p;
    // en todos contra todos el marcador es tú contra el que va mejor
    S.puntos = S.libre ? [p[S.miEquipo] || 0, Math.max(0, ...m.jugadores.filter(j => j.equipo !== S.miEquipo).map(j => p[j.equipo] || 0))]
      : [p[S.miEquipo] || 0, p[otroEq(S.miEquipo)] || 0];
    if (S.yo) { S.cura = S.yo.cura; if (S.fase === 'juego' && S.faseSrv === 'juego') S.vivo = S.yo.vivo; }
    pintarSala(m);
    pintarMarcador();
    if (S.fase === 'juego') pintarRanuras();
  });
  const figura = (r, cls) => `<svg class="${cls || 'mini-figura'}" viewBox="0 0 40 64" style="--arriba:${r && r.arriba ? r.arriba : '#3a4152'};--abajo:${r && r.abajo ? r.abajo : '#2a3040'}" aria-hidden="true"><use href="#figura"/></svg>`;
  function filaJugador(j) {
    return `
        <li class="${j.id === G.pid ? 'yo' : ''}">
          ${j.ropa ? figura(j.ropa) : `<span class="swatch">${swatch(j.polo && j.polo.colores)}</span>`}
          <span class="j-txt"><b>${esc(j.nombre)}</b><span class="estado ${j.listo ? 'listo' : ''}">${!j.on ? 'Desconectado' : j.listo ? 'Listo' : tieneRopa(j) ? 'Con ropa' : 'Sin ropa'}</span></span>
          ${j.id === G.pid ? '<span class="rol">Tú</span>' : ''}
        </li>`;
  }
  function pintarSala(m) {
    if (S.libre) return pintarSalaLibre(m);
    $('#jugadores').classList.remove('libre');
    const f = S.formato;
    $('#sala-modo').textContent = `${f} contra ${f} · ` + (m.modo === 'abierto' ? 'Espacio abierto · Pistola, Rifle, Sniper' : 'Espacio cerrado · Pistola, Escopeta, Subfusil');
    const col = e => {
      const js = m.jugadores.filter(j => j.equipo === e);
      const filas = js.map(filaJugador);
      for (let i = js.length; i < f; i++) filas.push('<li class="vacio"><span class="swatch"></span><span>Libre</span></li>');
      const mio = e === S.miEquipo;
      return `<div class="equipo ${e === 'A' ? 'alfa' : 'bravo'} ${mio ? 'mio' : ''}"><h3>${f > 1 ? 'Equipo ' + EQ[e] : mio ? 'Tú' : 'Rival'}<small>${(m.puntos && m.puntos[e]) || 0}</small></h3><ul>${filas.join('')}</ul></div>`;
    };
    $('#jugadores').innerHTML = col(S.miEquipo) + '<span class="vs">VS</span>' + col(otroEq(S.miEquipo));
    $('#jugadores').classList.toggle('uno', f === 1);
    const yo = m.jugadores.find(j => j.id === G.pid);
    S.listo = !!(yo && yo.listo);
    $('#listo-btn').classList.toggle('on', S.listo);
    $('#listo-btn').textContent = S.listo ? 'Listo ✓ · tocar para cancelar' : '¡Listo!';
    $('#equipo-btn').hidden = f === 1;
    const faltan = f * 2 - m.jugadores.length;
    const sinRopa = m.jugadores.filter(j => j.id !== G.pid && !tieneRopa(j));
    const aA = m.jugadores.filter(j => j.equipo === 'A').length;
    $('#sala-nota').textContent = faltan > 0 ? (faltan === 1 ? 'Falta 1 jugador. Comparte el código.' : `Faltan ${faltan} jugadores. Comparte el código.`)
      : aA !== f ? 'Los equipos tienen que quedar parejos: alguien tiene que cambiar de equipo.'
      : sinRopa.length ? `${sinRopa.map(j => j.nombre).join(', ')} todavía no elige su ropa.` + (f === 1 ? ' Sin ropa, el juego cuenta a cualquier persona.' : '')
      : S.listo ? 'Esperando a que todos toquen Listo…' : 'Cuando todos estén listos empieza la cuenta.';
    if ((m.fase === 'cuenta' || m.fase === 'juego' || m.fase === 'pausa') && S.fase !== 'juego') empezarJuego();
  }
  // todos contra todos: una sola lista, de 3 a 6 jugadores
  function pintarSalaLibre(m) {
    const n = m.jugadores.length, max = S.max || 6;
    $('#sala-modo').textContent = `Todos contra todos · ${n}/${max} · ` + (m.modo === 'abierto' ? 'Espacio abierto · Pistola, Rifle, Sniper' : 'Espacio cerrado · Pistola, Escopeta, Subfusil');
    const filas = m.jugadores.map(filaJugador);
    for (let i = n; i < Math.max(3, Math.min(max, n + 1)); i++) filas.push('<li class="vacio"><span class="swatch"></span><span>Libre</span></li>');
    $('#jugadores').innerHTML = `<div class="equipo todos"><h3>Todos contra todos<small>${n}/${max}</small></h3><ul>${filas.join('')}</ul></div>`;
    $('#jugadores').classList.add('libre'); $('#jugadores').classList.remove('uno');
    const yo = m.jugadores.find(j => j.id === G.pid);
    S.listo = !!(yo && yo.listo);
    $('#listo-btn').classList.toggle('on', S.listo);
    $('#listo-btn').textContent = S.listo ? 'Listo ✓ · tocar para cancelar' : '¡Listo!';
    $('#equipo-btn').hidden = true;
    const sinRopa = m.jugadores.filter(j => j.id !== G.pid && !tieneRopa(j));
    $('#sala-nota').textContent = n < 3 ? (3 - n === 1 ? "Falta 1 jugador" : `Faltan ${3 - n} jugadores`) + ` para empezar (mínimo 3, máximo ${max}). Comparte el código.`
      : sinRopa.length ? `${sinRopa.map(j => j.nombre).join(', ')} todavía no elige su ropa.`
      : S.listo ? 'Esperando a que todos toquen Listo…' : 'Cuando todos toquen Listo empieza la cuenta.';
    if ((m.fase === 'cuenta' || m.fase === 'juego' || m.fase === 'pausa') && S.fase !== 'juego') empezarJuego();
  }
  function pintarPolo() {
    const p = S.miPolo, r = G.ropa, mu = $('#polo-mio');
    mu.innerHTML = p ? swatch(p.colores) : ''; mu.classList.toggle('ok', !!p);
    $('#foto-estado').textContent = p ? 'Foto del polo lista' : 'Foto del polo (opcional)';
    $('#polo-btn').textContent = p ? 'Repetir' : 'Foto del polo';
    const ok = r.arriba || r.abajo || p;
    $('#polo-estado').textContent = ok ? [r.arriba && nombreColor(r.arriba), r.abajo && nombreColor(r.abajo)].filter(Boolean).join(' + ') + (p ? (r.arriba || r.abajo ? ' · con foto' : 'Polo con foto') : '') : 'Elige tu ropa';
    $('#polo-sub').textContent = ok ? 'Así te reconocen los demás.' : 'Así cada tiro le cae a la persona correcta.';
    $('#ropa-mini').style.setProperty('--arriba', r.arriba || (p && p.colores[0]) || '#3a4152');
    $('#ropa-mini').style.setProperty('--abajo', r.abajo || '#2a3040');
    $('#ropa-btn').classList.toggle('primario', !ok);
  }

  // ---------- Mi ropa ----------
  function enviarRopa() { if (G.ropa.arriba || G.ropa.abajo) NET.enviar({ t: 'ropa', arriba: G.ropa.arriba, abajo: G.ropa.abajo }); }
  function pintarRopa() {
    for (const k of ['arriba', 'abajo']) {
      $(`#paleta-${k}`).querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.c === G.ropa[k]));
      $('#ropa-figura').style.setProperty('--' + k, G.ropa[k] || (k === 'arriba' ? '#3a4152' : '#2a3040'));
    }
    $('#ropa-nombre').textContent = G.ropa.arriba || G.ropa.abajo ? [G.ropa.arriba ? nombreColor(G.ropa.arriba) : '¿?', G.ropa.abajo ? nombreColor(G.ropa.abajo) : '¿?'].join(' · ') : 'Toca los colores de tu ropa';
    pintarPolo();
  }
  for (const k of ['arriba', 'abajo']) {
    $(`#paleta-${k}`).innerHTML = COLORES.map(([c, n]) => `<button style="--c:${c}" data-c="${c}" aria-label="${n}" title="${n}"></button>`).join('');
    $(`#paleta-${k}`).querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      G.ropa[k] = G.ropa[k] === b.dataset.c ? null : b.dataset.c; guardar(); pintarRopa(); AUDIO.toque();
    }));
  }
  $('#ropa-btn').addEventListener('click', () => { AUDIO.toque(); pintarRopa(); mostrar('s-ropa'); });
  $('#ropa-volver').addEventListener('click', () => mostrar('s-sala'));
  $('#ropa-ok').addEventListener('click', () => {
    if (!G.ropa.arriba && !S.miPolo) { toast('Elige al menos el color de arriba o saca la foto del polo'); return; }
    enviarRopa(); AUDIO.toque(); mostrar('s-sala'); toast('Ropa guardada');
  });
  $('#equipo-btn').addEventListener('click', () => { AUDIO.toque(); NET.enviar({ t: 'equipo' }); });
  pintarRopa();

  // ---------- Foto del polo ----------
  let caraPolo = 'user';
  async function abrirPolo() {
    mostrar('s-polo');
    $('#polo-ayuda').textContent = 'Pon tu polo dentro del recuadro, con buena luz. También puedes pedirle a alguien que te saque la foto.';
    try {
      await VISION.camara($('#polo-video'), caraPolo);
      $('#polo-video').classList.toggle('espejo', caraPolo === 'user');
    } catch (e) {
      toast('Necesito la cámara para la foto del polo. Revisa los permisos del navegador.', 4500);
      mostrar('s-ropa');
    }
  }
  $('#polo-btn').addEventListener('click', abrirPolo);
  $('#polo-girar').addEventListener('click', () => { caraPolo = caraPolo === 'user' ? 'environment' : 'user'; abrirPolo(); });
  $('#polo-cancelar').addEventListener('click', () => { VISION.parar(); mostrar('s-ropa'); });
  $('#polo-sacar').addEventListener('click', async () => {
    const b = $('#polo-sacar'); b.disabled = true; b.textContent = 'Mirando…';
    try { await Promise.race([VISION.cargar(G.cfg.precision), new Promise(r => setTimeout(r, 4000))]); } catch (e) { /* sin modelo: usa el recuadro */ }
    const f = await VISION.firmaPolo(8);
    b.disabled = false; b.textContent = 'Sacar foto';
    if (!f) { toast('No se vio bien. Prueba con más luz.'); return; }
    S.miPolo = f; VISION.parar(); AUDIO.cura(); vibrar(30);
    NET.enviar({ t: 'polo', hist: f.hist, colores: f.colores });
    pintarRopa(); mostrar('s-ropa');
    toast(f.conPersona ? '¡Listo! Se reconoció tu polo.' : 'Listo. Para que sea más exacto, que se vea tu cuerpo en la foto.');
  });

  // ---------- Listo: aquí se piden los permisos (tiene que ser con un toque) ----------
  $('#listo-btn').addEventListener('click', async () => {
    AUDIO.iniciar();
    if (S.listo) { NET.enviar({ t: 'listo', v: false }); return; }
    if ((S.formato > 1 || S.libre) && !G.ropa.arriba && !G.ropa.abajo && !S.miPolo) { toast(S.libre ? 'Con varios jugadores, primero elige tu ropa: así el juego sabe quién es quién.' : 'En equipos, primero elige tu ropa: así no le disparas a tu compañero.', 4000); pintarRopa(); mostrar('s-ropa'); return; }
    const b = $('#listo-btn'); b.disabled = true; b.textContent = 'Preparando cámara…';
    const ok = await prepararPermisos();
    b.disabled = false;
    if (!ok) { b.textContent = '¡Listo!'; return; }
    NET.enviar({ t: 'listo', v: true });
  });
  async function horizontal() {
    if (PRUEBA) return;
    try {
      const d = document.documentElement;
      if (!document.fullscreenElement && d.requestFullscreen) await d.requestFullscreen({ navigationUI: 'hide' });
      if (screen.orientation && screen.orientation.lock) await screen.orientation.lock('landscape');
    } catch (e) { /* iPhone no deja: se muestra el aviso de girar */ }
  }
  async function prepararPermisos() {
    horizontal();
    try { await VISION.camara($('#cam'), 'environment', S.modo === 'abierto'); }
    catch (e) {
      if (!PRUEBA) { toast('Sin cámara no se puede jugar. Permite la cámara en el navegador.', 5000); return false; }
    }
    if (S.modo === 'abierto') {
      await GEO.permisoBrujula(); GEO.escucharBrujula();
      const g = await GEO.permiso();
      if (!g && !PRUEBA) toast('Sin ubicación no habrá radar, pero igual puedes jugar.', 4000);
    }
    pedirPantalla();
    VISION.cargar(G.cfg.precision).catch(() => toast('No se pudo cargar el reconocimiento de personas. Revisa tu internet.', 5000));
    return true;
  }
  let wake = null;
  async function pedirPantalla() { try { if ('wakeLock' in navigator && !wake) { wake = await navigator.wakeLock.request('screen'); wake.addEventListener('release', () => { wake = null; }); } } catch (e) { /* no se pudo */ } }
  function soltarPantalla() { if (wake) wake.release().catch(() => {}); wake = null; }

  // ---------- Juego ----------
  function empezarJuego() {
    S.fase = 'juego';
    S.stats = { tiros: 0, aciertos: 0, cabeza: 0, dano: 0, fallos: 0, nadie: 0, otro: 0 };
    VISION.lejos = S.modo === 'abierto'; VISION.kRecorte = 2.5; if (VISION.olvidar) VISION.olvidar();
    if (VISION.lejos && VISION.crearLejos) VISION.crearLejos();
    S.armas = JUEGOS[S.modo] || JUEGOS.cerrado;
    S.slot = 0; recargarTodo();
    mostrar('s-juego');
    $('#s-juego').classList.toggle('abierto', S.modo === 'abierto');
    $('#fin').classList.add('oculto'); $('#eliminado').classList.add('oculto'); $('#feed').innerHTML = '';
    if (!ARMA3D.listo) ARMA3D.iniciar($('#arma')); else ARMA3D.ajustar();
    ARMA3D.activo(true); ARMA3D.precargar(S.armas);
    armarRanuras(); ponerArma(0, true);
    if (!VISION.stream && !PRUEBA) VISION.camara($('#cam'), 'environment', S.modo === 'abierto').catch(() => toast('No hay cámara', 4000));
    if (S.modo === 'abierto') GEO.iniciar(p => NET.enviar({ t: 'pos', lat: p.lat, lon: p.lon, acc: p.acc }));
    pintarEquipos();
    pedirPantalla();
    ajustarMarcas();
    if (!bucleActivo) { bucleActivo = true; requestAnimationFrame(bucle); }
  }
  function terminarJuegoLocal() {
    if (ARMA3D.listo) ARMA3D.activo(false);
    S.fase = 'menu'; S.gatillo = false; apuntar(false); GEO.parar();
    $('#fin').classList.add('oculto');
  }
  function recargarTodo() { for (const a of Object.keys(ARMAS)) S.balas[a] = ARMAS[a].cargador; S.recargando = null; }
  const armaActual = () => S.armas[S.slot];

  function armarRanuras() {
    const r = $('#ranuras');
    r.innerHTML = S.armas.map((a, i) => `<button class="ranura" data-slot="${i}" aria-label="${ARMAS[a].nombre}"><span class="tecla">${i + 1}</span><img src="img/arma-${a}.webp" alt=""><small></small></button>`).join('')
      + `<button class="ranura pocion" id="b-pocion" aria-label="Poción de curación"><span class="tecla">4</span><svg viewBox="0 0 44 26">${ICONOS.pocion}</svg><small>+50</small></button>`;
    r.querySelectorAll('[data-slot]').forEach(b => b.addEventListener('click', () => ponerArma(+b.dataset.slot)));
    $('#b-pocion').addEventListener('click', usarPocion);
    pintarRanuras();
  }
  function pintarRanuras() {
    $$('#ranuras [data-slot]').forEach(b => {
      const a = S.armas[+b.dataset.slot];
      b.classList.toggle('on', +b.dataset.slot === S.slot);
      const rec = S.recargando && S.recargando.arma === a;
      b.classList.toggle('recargando', !!rec);
      b.querySelector('small').textContent = rec ? 'Recargando' : `${S.balas[a]}/${ARMAS[a].cargador}`;
    });
    const a = armaActual();
    if (a) {
      const rec = S.recargando && S.recargando.arma === a, d = ARMAS[a];
      $('#mun-actual').textContent = rec ? '··' : S.balas[a]; $('#mun-total').textContent = '/ ' + d.cargador;
      $('#mun-arma').textContent = rec ? 'Recargando' : d.nombre;
      $('#municion').classList.toggle('poca', !rec && S.balas[a] <= Math.max(1, Math.floor(d.cargador / 4)));
      $('#s-juego').classList.toggle('recargando-ya', !!rec);
    }
    const p = $('#b-pocion'); if (p) { p.disabled = !S.cura || !S.vivo; p.querySelector('small').textContent = S.cura ? '+50' : 'Usada'; }
  }
  function ponerArma(i, forzar) {
    if (i === S.slot && !forzar) return;
    if (S.recargando) S.recargando = null; // cambiar cancela la recarga
    S.slot = i; S.ultimo = performance.now() - 150;
    const a = ARMAS[armaActual()];
    apuntar(false);
    ARMA3D.poner(armaActual());
    $('#mira').className = a.mira === 'cruz' || a.mira === 'tele' ? '' : a.mira;
    if (!forzar) { AUDIO.cambio(); vibrar(10); }
    pintarRanuras();
  }
  function recargar() {
    const a = armaActual(), d = ARMAS[a];
    if (S.recargando || S.balas[a] >= d.cargador || !S.vivo) return;
    S.recargando = { arma: a, fin: performance.now() + d.recarga * 1000 };
    apuntar(false);
    AUDIO.recarga(d.recarga); ARMA3D.recargar(d.recarga);
    pintarRanuras();
  }
  function usarPocion() {
    if (!S.cura || !S.vivo || S.fase !== 'juego' || S.hp >= 100) { if (S.hp >= 100 && S.cura) toast('Tienes la vida llena'); return; }
    NET.enviar({ t: 'cura' });
  }
  async function apuntar(v) {
    const a = ARMAS[armaActual()];
    if (v && (a.zoom <= 1 || S.recargando || !S.vivo)) return;
    if (S.apuntando === v) return;
    S.apuntando = v;
    $('#b-mira').classList.toggle('on', v);
    $('#s-juego').classList.toggle('apuntando', v && a.mira !== 'tele');
    const tele = v && a.mira === 'tele';
    $('#mira-tele').classList.toggle('on', tele);
    $('#mira').classList.toggle('tele', tele);
    $('#mira').classList.toggle('ads', v && !tele); // apuntando: se usa la mira del arma
    ARMA3D.apuntar(v);
    if (tele) setTimeout(() => { if (S.apuntando) ARMA3D.visible(false); }, 140); else ARMA3D.visible(true);
    // zoom real de la cámara si se puede; si no, zoom digital
    const hw = v ? await VISION.zoom(a.zoom) : await VISION.zoom(1);
    const css = v ? a.zoom / Math.max(1, hw) : 1;
    $('#vista').style.setProperty('--zoom', css > 1.01 ? css.toFixed(3) : 1);
    // el detector del centro hace el mismo zoom que ves (o más), para encontrar al que está lejos
    VISION.kRecorte = v ? Math.max(2.5, css * 1.15) : 2.5;
  }

  // ---------- Disparar ----------
  function disparar() {
    if (S.fase !== 'juego' || !S.vivo || faseServidor() !== 'juego') return;
    const a = armaActual(), d = ARMAS[a], now = performance.now();
    if (S.recargando) return;
    if (now - S.ultimo < d.cadencia * 1000) return;
    if (S.balas[a] <= 0) { AUDIO.vacio(); recargar(); return; }
    S.balas[a]--; S.ultimo = now; S.stats.tiros++;
    AUDIO.disparo(a); vibrar(d.fuerza > 1 ? 35 : 15); ARMA3D.retroceso(d.fuerza); golpe(d.fuerza);
    NET.enviar({ t: 'disparo', w: a });
    // detección fresca justo al disparar: lo más exacto posible
    if (performance.now() - VISION.detT > 45) { const ds = VISION.detectar(); if (ds) identificar(ds); }
    const res = calcularImpacto(a);
    if (res && res.d.rival) {
      S.stats.aciertos++; if (res.zona === 'cabeza') S.stats.cabeza++;
      NET.enviar({ t: 'impacto', obj: res.d.quien, w: a, zona: res.zona === 'cabeza' ? 'cabeza' : 'cuerpo', frac: res.frac, dist: Math.round(res.dist * 10) / 10 });
      mostrarAcierto(res.zona === 'cabeza');
      infoTiro(res.zona === 'cabeza' ? '¡A la cabeza!' : res.zona === 'extremidad' ? 'Le diste (brazo o pierna)' : '¡Le diste!', 'acierto');
    } else if (res) {
      // le diste a alguien que no es enemigo: el tiro no cuenta
      S.stats.otro++;
      infoTiro(res.d.quien ? '¡Es tu compañero! No cuenta' : res.d.duda ? 'No se sabe quién es · no cuenta' : 'No es un jugador · no cuenta', 'no');
    } else {
      // fallaste: te decimos por qué y hacia dónde corregir
      const ds = performance.now() - VISION.detT < 400 ? (VISION.dets || []) : [];
      const obj = ds.filter(d => d.rival).concat(ds.filter(d => !d.rival))[0];
      if (!obj) {
        S.stats.nadie++;
        infoTiro(!VISION.lm && !PRUEBA ? 'Reconocimiento sin cargar' : S.apuntando || a === 'escopeta' || a === 'subfusil' ? 'No veo a nadie en la mira' : 'No veo a nadie · usa la mira (◎)', 'nada');
      } else {
        S.stats.fallos++;
        const c = { x: obj.W / 2, y: obj.H / 2 }, b = obj.caja;
        const tx = (obj.tor ? (obj.tor.x0 + obj.tor.x1) / 2 : (b.x0 + b.x1) / 2) - c.x, ty = (obj.tor ? (obj.tor.y0 + obj.tor.y1) / 2 : (b.y0 + b.y1) / 2) - c.y;
        const dir = Math.abs(tx) > Math.abs(ty) ? (tx > 0 ? 'más a la derecha →' : '← más a la izquierda') : (ty > 0 ? 'más abajo ↓' : 'más arriba ↑');
        infoTiro(`Fallaste · ${dir}`, 'fallo');
      }
    }
    if (S.balas[a] === 0) setTimeout(recargar, 180); // recarga automática
    pintarRanuras();
  }
  let tInfo = null;
  function infoTiro(txt, cls) {
    const e = $('#tiro-info'); e.textContent = txt; e.className = 'on ' + cls;
    clearTimeout(tInfo); tInfo = setTimeout(() => { e.className = cls; }, 900);
  }
  let tGolpe = null;
  function golpe(f) {
    const m = $('#mira'), v = $('#vista');
    m.style.setProperty('--abre', (1.25 + f * 0.35).toFixed(2)); v.style.setProperty('--kick', (-3 - f * 5).toFixed(1) + 'px');
    clearTimeout(tGolpe); tGolpe = setTimeout(() => { m.style.setProperty('--abre', 1); v.style.setProperty('--kick', '0px'); }, 70);
  }
  // ¿A quién le cae el tiro? Se prueba contra TODAS las personas de la cámara; si se tapan, gana la
  // más cercana (la que está delante). Después se decide si cuenta: solo si es un enemigo seguro.
  function calcularImpacto(arma) {
    const ds = VISION.dets;
    if (!ds || !ds.length || performance.now() - VISION.detT > 400) return null;
    const W = ds[0].W, H = ds[0].H;
    const zoom = S.apuntando ? ARMAS[arma].zoom : 1;
    // el centro de la pantalla siempre cae en el centro del video (la imagen se recorta parejo)
    const c = { x: W / 2, y: H / 2 };
    const escala = Math.max(innerWidth / W, innerHeight / H) * zoom; // px de pantalla por px de video
    const tol = 9 / escala; // pequeña ayuda de puntería: ~9 px de pantalla
    const d = ARMAS[arma];
    const delante = (p, q) => (p.d.dist || 99) - (q.d.dist || 99);
    if (d.perdigones) {
      const R = Math.min(W, H) * 0.075, golpes = new Map();
      for (let i = 0; i < d.perdigones; i++) {
        const ang = i / d.perdigones * Math.PI * 2, rr = i === 0 ? 0 : R * (i % 2 ? 0.5 : 1);
        const pto = { x: c.x + Math.cos(ang) * rr, y: c.y + Math.sin(ang) * rr };
        const hit = ds.map(x => ({ d: x, z: VISION.zona(x, pto, tol) })).filter(h => h.z).sort(delante)[0];
        if (!hit) continue;
        const g = golpes.get(hit.d) || { n: 0, cab: false }; g.n++; if (i === 0 && hit.z === 'cabeza') g.cab = true; golpes.set(hit.d, g);
      }
      if (!golpes.size) return null;
      // si hay varios, cuenta el enemigo con más perdigones (o la persona con más, para avisar)
      const lista = [...golpes].map(([x, g]) => ({ d: x, ...g })).sort((p, q) => (q.d.rival - p.d.rival) || (q.n - p.n));
      const o = lista[0];
      return { d: o.d, zona: o.cab ? 'cabeza' : 'cuerpo', frac: o.n / d.perdigones, dist: o.d.dist };
    }
    const tolD = x => (x.dist > 15 ? tol * 1.6 : tol); // ayuda un poco más con los que están lejos (se ven chiquitos)
    const hit = ds.map(x => ({ d: x, z: VISION.zona(x, c, tolD(x)) })).filter(h => h.z).sort(delante)[0];
    if (!hit) return null;
    return { d: hit.d, zona: hit.z, frac: hit.z === 'extremidad' ? 0.75 : 1, dist: hit.d.dist };
  }
  function identificar(ds) { return VISION.identificar(ds, S.perfiles, S.miEquipo); }
  function mostrarAcierto(cabeza) {
    const e = $('#acierto'); e.className = ''; void e.offsetWidth; e.className = 'on' + (cabeza ? ' cabeza' : '');
    AUDIO.acierto(cabeza); vibrar(cabeza ? [10, 30, 10] : 10);
  }
  function numeroDano(n, cabeza) {
    const s = document.createElement('span'); s.textContent = n; if (cabeza) s.className = 'cabeza';
    s.style.left = (Math.random() * 40 - 20) + 'px';
    $('#danos').appendChild(s); setTimeout(() => s.remove(), 850);
  }
  const faseServidor = () => S.faseSrv || 'sala';

  // controles: mantener para disparar (las automáticas siguen disparando)
  function gatillo(btn) {
    const on = e => { e.preventDefault(); AUDIO.iniciar(); S.gatillo = true; btn.classList.add('on'); disparar(); };
    const off = e => { e && e.preventDefault(); S.gatillo = false; btn.classList.remove('on'); };
    btn.addEventListener('pointerdown', on);
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => btn.addEventListener(t, off));
  }
  gatillo($('#b-fuego'));
  $('#b-recargar').addEventListener('click', recargar);
  (function () {
    const b = $('#b-mira'); let t0 = 0, entro = false;
    b.addEventListener('pointerdown', e => {
      e.preventDefault(); AUDIO.iniciar(); t0 = performance.now();
      entro = !S.apuntando; if (entro) { apuntar(true); vibrar(8); }
    });
    const suelta = e => {
      if (!t0) return; e.preventDefault();
      const largo = performance.now() - t0 > 320; t0 = 0;
      if (G.cfg.mira === 'mantener' || !entro || largo) apuntar(false);
    };
    b.addEventListener('pointerup', suelta); b.addEventListener('pointercancel', suelta);
  })();
  $('#j-salir').addEventListener('click', () => {
    if (Date.now() - salirArmado < 2500) { terminarJuegoLocal(); salirSala(); return; }
    salirArmado = Date.now(); toast('Toca otra vez ✕ para salir');
  });
  // teclado (para probar en compu)
  addEventListener('keydown', e => {
    if (S.fase !== 'juego') return;
    if (e.code === 'Space') { S.gatillo = true; disparar(); e.preventDefault(); }
    else if (e.key === 'r' || e.key === 'R') recargar();
    else if (e.key >= '1' && e.key <= '3') ponerArma(+e.key - 1);
    else if (e.key === '4') usarPocion();
    else if (e.key === 'z' || e.key === 'Z') apuntar(!S.apuntando);
  });
  addEventListener('keyup', e => { if (e.code === 'Space') S.gatillo = false; });

  // ---------- Rondas (lo manda el servidor) ----------
  let tAviso = null;
  function aviso(t, s, ms) {
    const a = $('#aviso'); $('#aviso-t').textContent = t; $('#aviso-s').textContent = s || '';
    a.classList.remove('oculto', 'pop'); void a.offsetWidth; a.classList.add('pop');
    clearTimeout(tAviso); if (ms) tAviso = setTimeout(() => a.classList.add('oculto'), ms);
  }
  NET.escuchar('cuenta', m => {
    if (S.fase !== 'juego') empezarJuego();
    S.hp = 100; S.vivo = true; recargarTodo(); pintarVida(); pintarRanuras();
    for (const j of S.jugadores) { j.hp = 100; j.vivo = true; }
    pintarEquipos();
    $('#fin').classList.add('oculto'); $('#eliminado').classList.add('oculto');
    let n = m.s;
    const tic = () => {
      if (S.faseSrv !== 'cuenta') return;
      aviso(String(n), n === m.s ? `Ronda ${m.ronda} · ¡Sepárense!` : '¡Escóndete!'); AUDIO.bip(false);
      n--; if (n > 0) setTimeout(tic, 1000);
    };
    tic();
  });
  NET.escuchar('ya', () => { aviso('¡YA!', '', 900); AUDIO.bip(true); vibrar(60); });
  NET.escuchar('vida', m => {
    const j = S.jugadores.find(x => x.id === m.id); if (j) j.hp = m.hp;
    if (m.id === G.pid) {
      const antes = S.hp; S.hp = m.hp; pintarVida();
      if (m.cura) { S.cura = false; AUDIO.cura(); toast('+50 de vida'); }
      else if (m.hp < antes) {
        AUDIO.dolor(); vibrar(m.cabeza ? [80, 40, 80] : 70); const d = $('#dolor'); d.classList.add('on'); setTimeout(() => d.classList.remove('on'), 60);
        const g = $('#golpe-dir'); g.classList.remove('on'); void g.offsetWidth; g.classList.add('on');
        if (m.por) infoTiro(`${nombreDe(m.por)} te dio · −${m.dmg}${m.cabeza ? ' (cabeza)' : ''}`, 'fallo');
      }
    } else if (m.por === G.pid && m.dmg) { numeroDano(m.dmg, m.cabeza); S.stats.dano += m.dmg; }
    pintarEquipos(); pintarRanuras();
  });
  const NOMBRE_ARMA = { pistola: 'Pistola', escopeta: 'Escopeta', subfusil: 'Subfusil', rifle: 'Rifle', francotirador: 'Sniper' };
  function alFeed(m) {
    const li = document.createElement('li');
    const cls = id => (id === G.pid ? 'yo' : (S.jugadores.find(x => x.id === id) || {}).equipo === S.miEquipo ? 'amigo' : 'enemigo');
    li.innerHTML = m.por ? `<b class="${cls(m.por)}">${esc(nombreDe(m.por))}</b><span class="arma">${NOMBRE_ARMA[m.w] || ''}${m.cabeza ? ' ✛' : ''}</span><b class="${cls(m.id)}">${esc(nombreDe(m.id))}</b>`
      : `<b class="${cls(m.id)}">${esc(nombreDe(m.id))}</b><span class="arma">${m.desconecto ? 'se desconectó' : 'cayó'}</span>`;
    const f = $('#feed'); f.prepend(li); while (f.children.length > 4) f.lastChild.remove();
    setTimeout(() => li.classList.add('sale'), 5000); setTimeout(() => li.remove(), 5600);
  }
  NET.escuchar('baja', m => {
    const j = S.jugadores.find(x => x.id === m.id); if (j) { j.vivo = false; j.hp = 0; }
    alFeed(m);
    const yoLo = m.por === G.pid;
    if (m.id === G.pid) { S.vivo = false; S.gatillo = false; apuntar(false); }
    pintarRanuras(); pintarEquipos();
    if (!m.ronda) { // la ronda sigue: todavía queda gente en pie
      const quedan = m.quedan ? ` · Quedan ${m.quedan} en pie` : '';
      if (m.id === G.pid) { $('#eliminado-s').textContent = S.libre ? 'Espera la siguiente ronda' : 'Tu equipo sigue peleando · espera la siguiente ronda'; $('#eliminado').classList.remove('oculto'); $('#eliminado-q').textContent = m.quedan ? `Quedan ${m.quedan} en pie` : ''; aviso('Te eliminaron', (m.cabeza ? 'Tiro a la cabeza' : '') + (S.libre ? quedan : ''), 1600); AUDIO.pierde(); }
      else if (yoLo) { aviso('¡Eliminado!', `${nombreDe(m.id)}${m.cabeza ? ' · a la cabeza' : ''}${S.libre ? quedan : ''}`, 1300); AUDIO.gana(); }
      else if (S.libre && S.vivo) aviso(`Quedan ${m.quedan} en pie`, '', 1100);
      return;
    }
    const gano = m.gana === S.miEquipo, equipos = S.formato > 1 && !S.libre;
    if (S.libre && m.gana) { S.puntosTodos = Object.assign({}, S.puntosTodos); S.puntosTodos[m.gana] = (S.puntosTodos[m.gana] || 0) + 1; }
    S.gatillo = false; apuntar(false);
    $('#eliminado').classList.add('oculto');
    if (m.fin) {
      setTimeout(() => finPartida(gano), 1300);
      aviso(gano ? '¡Bien!' : m.id === G.pid ? 'Te dieron' : 'Perdieron', m.cabeza ? 'Tiro a la cabeza' : '', 1300);
    } else {
      const ganaNombre = (S.jugadores.find(j => j.equipo === m.gana) || {}).nombre || 'Nadie';
      const t = gano ? (equipos ? '¡Ronda de tu equipo!' : '¡Ronda tuya!') : S.libre ? `Ronda para ${ganaNombre}` : (m.id === G.pid ? 'Te dieron' : equipos ? 'Ronda perdida' : 'Te dieron');
      aviso(t, (m.cabeza ? '¡A la cabeza! · ' : '') + 'Siguiente ronda en 4 s', 3500);
      if (gano) AUDIO.gana(); else AUDIO.pierde();
    }
  });
  NET.escuchar('disparo', m => { if (S.fase === 'juego') AUDIO.disparo(m.w, true); });
  NET.escuchar('pos', m => {
    const j = S.jugadores.find(x => x.id === m.id);
    GEO.otros[m.id] = { lat: m.lat, lon: m.lon, acc: m.acc, t: Date.now(), amigo: !!j && j.equipo === S.miEquipo };
  });
  function finPartida(gane) {
    G.partidas++; if (gane) G.victorias++; guardar();
    if (gane) AUDIO.gana(); else AUDIO.pierde();
    const h = $('#fin-t'); h.textContent = gane ? '¡Ganaste!' : 'Perdiste'; h.className = gane ? 'gana' : 'pierde';
    $('#fin-tag').textContent = (gane ? 'Victoria' : 'Derrota') + (S.libre ? ' · Todos contra todos' : S.formato > 1 ? ` · Equipo ${EQ[S.miEquipo]}` : ''); pintarPerfil();
    const rivales = S.jugadores.filter(j => j.equipo !== S.miEquipo).map(j => j.nombre);
    $('#fin-s').textContent = S.libre ? `Ganaste ${S.puntos[0]} ${S.puntos[0] === 1 ? 'ronda' : 'rondas'} contra ${rivales.length} rivales` : `${S.puntos[0]} – ${S.puntos[1]} contra ${rivales.length ? rivales.join(' y ') : 'tu rival'}`;
    pintarPodio();
    const prec = S.stats.tiros ? Math.round(S.stats.aciertos / S.stats.tiros * 100) : 0;
    const bajas = S.yo ? S.yo.bajas || 0 : 0;
    $('#fin-stats').innerHTML = `<li><b>${bajas}</b>Bajas</li><li><b>${S.stats.dano}</b>Daño hecho</li><li><b>${prec}%</b>Puntería</li><li><b>${S.stats.cabeza}</b>A la cabeza</li><li><b>${G.victorias}/${G.partidas}</b>Victorias</li>`;
    const st = S.stats;
    $('#fin-tiros').textContent = `${st.tiros} tiros · ${st.aciertos} acertados · ${st.fallos} fallados cerca · ${st.nadie} sin nadie en la mira` + (st.otro ? ` · ${st.otro} a otra persona` : '');
    $('#fin').classList.remove('oculto'); $('#aviso').classList.add('oculto'); $('#eliminado').classList.add('oculto');
    $('#fin-revancha').textContent = 'Revancha';
  }
  // podio: 1.º al centro, 2.º a la izquierda, 3.º a la derecha
  function pintarPodio() {
    const p = S.puntosTodos || {};
    let filas;
    if (S.libre) filas = S.jugadores.map(j => ({ nombre: j.nombre, ropa: j.ropa, pts: p[j.equipo] || 0, bajas: j.bajas || 0, yo: j.id === G.pid }));
    else filas = ['A', 'B'].map(e => {
      const js = S.jugadores.filter(j => j.equipo === e);
      return { nombre: S.formato > 1 ? 'Equipo ' + EQ[e] : (js[0] || {}).nombre || '—', ropa: (js[0] || {}).ropa, pts: p[e] || 0, bajas: js.reduce((a, j) => a + (j.bajas || 0), 0), yo: e === S.miEquipo };
    });
    filas.sort((a, b) => b.pts - a.pts || b.bajas - a.bajas);
    const top = filas.slice(0, 3), orden = [1, 0, 2].filter(i => top[i]);
    $('#podio').innerHTML = orden.map(i => `<div class="puesto p${i + 1}${top[i].yo ? ' yo' : ''}">
      ${figura(top[i].ropa, 'podio-figura')}<b>${esc(top[i].nombre)}</b><small>${top[i].pts} ${top[i].pts === 1 ? 'ronda' : 'rondas'} · ${top[i].bajas} bajas</small>
      <span class="peana">${i + 1}</span></div>`).join('')
      + (filas.length > 3 ? `<ol class="resto" start="4">${filas.slice(3).map(f => `<li class="${f.yo ? 'yo' : ''}">${esc(f.nombre)} · ${f.pts}</li>`).join('')}</ol>` : '');
  }
  $('#fin-revancha').addEventListener('click', () => { NET.enviar({ t: 'listo', v: true }); $('#fin-revancha').textContent = S.formato > 1 || S.libre ? 'Esperando a los demás…' : 'Esperando al rival…'; });
  $('#fin-salir').addEventListener('click', () => { terminarJuegoLocal(); salirSala(); });
  function soltarHorizontal() { try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { /* nada */ } }

  function pintarVida() {
    $('#mv-barra').style.width = S.hp + '%'; $('#mv-num').textContent = S.hp;
    $('#mv-barra').style.background = S.hp > 50 ? '' : S.hp > 25 ? 'linear-gradient(90deg,#f59e0b,#fcd34d)' : 'linear-gradient(90deg,#dc2626,#f87171)';
  }
  function pintarMarcador() {
    $('#m-yo').textContent = S.puntos[0]; $('#m-el').textContent = S.puntos[1];
    $('#m-ronda').textContent = `Ronda ${Math.max(1, S.ronda)}`;
    pintarEquipos();
  }
  // barras de vida: enemigos arriba a la derecha, compañeros chiquitos bajo tu vida
  function pintarEquipos() {
    const fila = (j, cls) => `<div class="${cls}${j.vivo === false || j.hp <= 0 ? ' caido' : ''}"><small>${esc(j.nombre)}</small><div class="barra"><i style="width:${Math.max(0, j.hp)}%"></i></div></div>`;
    $('#enemigos').innerHTML = S.jugadores.filter(j => j.equipo !== S.miEquipo).map(j => fila(j, 'rival-vida')).join('');
    $('#amigos').innerHTML = S.jugadores.filter(j => j.equipo === S.miEquipo && j.id !== G.pid).map(j => fila(j, 'amigo-vida')).join('');
  }

  // ---------- Bucle: detección, marcas y radar ----------
  let bucleActivo = false, tDet = 0, tRadar = 0;
  const marcas = $('#marcas'), mctx = marcas.getContext('2d');
  function ajustarMarcas() {
    const r = Math.min(devicePixelRatio || 1, 2);
    marcas.width = Math.round(innerWidth * r); marcas.height = Math.round(innerHeight * r);
  }
  addEventListener('resize', ajustarMarcas);
  function bucle(now) {
    if (S.fase !== 'juego') { bucleActivo = false; mctx.clearRect(0, 0, marcas.width, marcas.height); return; }
    requestAnimationFrame(bucle);
    if (document.hidden) return;
    // fin de recarga
    if (S.recargando) { const d = ARMAS[S.recargando.arma]; $('#b-recargar').style.setProperty('--p', Math.min(1, 1 - (S.recargando.fin - now) / (d.recarga * 1000)).toFixed(3)); }
    if (S.recargando && now >= S.recargando.fin) { S.balas[S.recargando.arma] = ARMAS[S.recargando.arma].cargador; S.recargando = null; pintarRanuras(); }
    // automáticas
    if (S.gatillo && ARMAS[armaActual()].auto) disparar();
    // detección: ~12 por segundo en Normal, ~20 en Máxima (o nada si la ronda no está en juego)
    const intervalo = G.cfg.precision === 'maxima' ? 50 : 80;
    const activa = S.faseSrv === 'juego' || S.faseSrv === 'cuenta';
    if (activa && now - tDet > (S.faseSrv === 'juego' ? intervalo : 250)) {
      tDet = now;
      const ds = VISION.detectar();
      if (ds) { identificar(ds); dibujarMarcas(ds); etiqueta(ds); }
      pintarEstado(ds);
      if (VISION.luz != null) ARMA3D.luz(VISION.luz / 0.42);
    }
    if (S.modo === 'abierto' && now - tRadar > 500) {
      tRadar = now; const r = GEO.dibujar($('#radar'));
      $('#radar-txt').textContent = r.txt + (r.acc ? ` · GPS ±${r.acc} m` : '');
    }
  }
  let estadoAnt = '';
  function pintarEstado(ds) {
    let cls, txt;
    if (VISION.estado === 'sin-modelo' && !PRUEBA) { cls = 'error'; txt = VISION.cargando ? 'Cargando reconocimiento…' : 'Sin reconocimiento · revisa internet'; }
    else if (VISION.estado === 'sin-camara' && !PRUEBA) { cls = 'error'; txt = 'Sin cámara'; }
    else if (ds && ds.some(d => d.rival)) { const r = ds.filter(d => d.rival).sort((p, q) => p.dist - q.dist)[0]; cls = 'rival'; txt = `${nombreDe(r.quien)} a la vista · ${Math.round(r.dist)} m`; }
    else if (ds && ds.length) { cls = 'persona'; txt = ds.some(d => d.duda) ? 'Persona · no se sabe quién es' : ds.some(d => d.quien) ? 'Solo tu equipo a la vista' : 'Persona que no es rival'; }
    else { cls = 'buscando'; txt = S.modo === 'abierto' ? 'Buscando rival · de lejos usa la mira' : 'Buscando rival…'; }
    const k = cls + txt; if (k === estadoAnt) return; estadoAnt = k;
    const e = $('#estado-vision'); e.className = cls; e.querySelector('span').textContent = txt;
  }
  // lo que está en la mira: nombre, distancia y si estás a buena distancia para tu arma
  function etiqueta(ds) {
    const e = $('#etiqueta'), m = $('#mira');
    if (!ds.length) { e.textContent = ''; e.className = ''; m.classList.remove('rival', 'amigo'); return; }
    const c = { x: ds[0].W / 2, y: ds[0].H / 2 };
    const enMira = ds.filter(d => VISION.zona(d, c, 0)).sort((p, q) => p.dist - q.dist)[0];
    const r = enMira || ds.filter(d => d.rival).sort((p, q) => Math.abs(p.caja.x0 + p.caja.x1 - 2 * c.x) - Math.abs(q.caja.x0 + q.caja.x1 - 2 * c.x))[0];
    let cls = '';
    if (r && r.quien) {
      const dist = Math.round(r.dist), k = multRango(armaActual(), r.dist);
      const rango = k >= 1 ? 'bueno' : k >= 0.7 ? 'medio' : 'malo';
      e.innerHTML = `${esc(nombreDe(r.quien))} · ${dist} m` + (r.rival ? `<i class="rango ${rango}">${rango === 'bueno' ? 'Buena distancia' : rango === 'medio' ? 'Distancia regular' : k < 1 && dist < 10 ? 'Muy cerca para esta arma' : 'Muy lejos para esta arma'}</i>` : ' · compañero');
      cls = r.rival ? 'rival' : 'amigo';
    } else if (enMira && enMira.duda) { e.textContent = 'No se sabe quién es'; cls = 'duda'; }
    else e.textContent = '';
    e.className = cls;
    m.classList.toggle('rival', !!enMira && enMira.rival);
    m.classList.toggle('amigo', !!enMira && !!enMira.quien && !enMira.rival);
  }
  function dibujarMarcas(ds) {
    const c = mctx, w = marcas.width, h = marcas.height;
    c.clearRect(0, 0, w, h);
    if (!ds.length) return;
    const W = ds[0].W, H = ds[0].H, k = Math.max(w / W, h / H), ox = (w - W * k) / 2, oy = (h - H * k) / 2;
    const X = x => ox + x * k, Y = y => oy + y * k, px = devicePixelRatio > 1 ? 1.6 : 1;
    const conRopa = S.perfiles.some(p => p.polo || p.arriba || p.abajo);
    for (const d of ds) {
      const b = d.caja, x0 = X(b.x0) - 8, y0 = Y(b.y0) - 8, x1 = X(b.x1) + 8, y1 = Y(b.y1) + 8;
      const L = Math.min(28, (x1 - x0) / 3);
      const amigo = d.quien && !d.rival;
      const color = d.rival ? '#ff3b30' : amigo ? '#22d3ee' : d.duda ? '#fcd34d' : 'rgba(255,255,255,.55)';
      c.lineWidth = d.quien ? 4 : 2.5; c.strokeStyle = color;
      c.beginPath();
      c.moveTo(x0, y0 + L); c.lineTo(x0, y0); c.lineTo(x0 + L, y0);
      c.moveTo(x1 - L, y0); c.lineTo(x1, y0); c.lineTo(x1, y0 + L);
      c.moveTo(x1, y1 - L); c.lineTo(x1, y1); c.lineTo(x1 - L, y1);
      c.moveTo(x0 + L, y1); c.lineTo(x0, y1); c.lineTo(x0, y1 - L);
      c.stroke();
      // nombre arriba de cada jugador reconocido
      let txt = null;
      if (d.quien) txt = nombreDe(d.quien) + (amigo ? ' ✓' : '');
      else if (d.duda) txt = 'No seguro';
      else if (conRopa) txt = 'No es jugador';
      if (txt) {
        c.font = `700 ${13 * px}px "Chakra Petch", Rubik, sans-serif`;
        const tw = c.measureText(txt).width + 12 * px, ty = d.quien ? Math.max(70 * px, y0 - 26 * px) : Math.min(h - 26 * px, y1 + 4);
        c.fillStyle = d.quien ? color : 'rgba(0,0,0,.55)'; c.fillRect(x0, ty, tw, 22 * px);
        c.fillStyle = d.quien && !amigo ? '#fff' : d.quien ? '#04222a' : '#fff'; c.fillText(txt, x0 + 6 * px, ty + 16 * px);
      }
    }
  }

  // ahorro de batería: si la app se va al fondo, se pausa la cámara
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { S.gatillo = false; if (VISION.stream) VISION.stream.getVideoTracks().forEach(t => { t.enabled = false; }); }
    else {
      if (VISION.stream) VISION.stream.getVideoTracks().forEach(t => { t.enabled = true; });
      if (S.fase === 'juego') pedirPantalla();
    }
  });

  // ---------- Pruebas automáticas ----------
  DR.ponerPolo = function (r, g, b) {
    const h = VISION.histDeColor(r, g, b);
    S.miPolo = { hist: h, colores: VISION.colores(h), conPersona: true };
    NET.enviar({ t: 'polo', hist: S.miPolo.hist, colores: S.miPolo.colores }); pintarPolo();
  };
  // personas falsas delante de la cámara: [{dx, dy, alto, color:[r,g,b]}] en fracción de la imagen
  DR.personas = function (lista) {
    const [W, H] = innerWidth > innerHeight ? [640, 480] : [480, 640];
    const hc = c => (!c ? null : typeof c === 'string' ? VISION.histDeRopa(c) : VISION.histDeColor(...c));
    VISION.falsas = lista ? () => lista.map(p => VISION.personaSintetica(W, H, W / 2 + (p.dx || 0) * W, H / 2 + (p.dy || 0) * H, (p.alto || 0.6) * H, hc(p.color), hc(p.abajo))) : null;
  };
  DR.ponerRopa = function (arriba, abajo) { G.ropa = { arriba, abajo }; guardar(); enviarRopa(); pintarRopa(); };
})();
