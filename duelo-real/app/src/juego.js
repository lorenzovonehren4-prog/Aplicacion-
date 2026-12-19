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
    pistola: { dano: 45, cadencia: 50, alcance: 45, modos: ['Cerrado', 'Abierto'], txt: 'Confiable y rápida de sacar. Está en los dos terrenos.' },
    escopeta: { dano: 95, cadencia: 18, alcance: 20, modos: ['Cerrado'], txt: 'Devastadora de cerca: 9 perdigones por tiro.' },
    subfusil: { dano: 30, cadencia: 95, alcance: 35, modos: ['Cerrado'], txt: 'Automático y ligero. Ideal para pasillos y cuartos.' },
    rifle: { dano: 50, cadencia: 80, alcance: 75, modos: ['Abierto'], txt: 'Automático con mira de punto rojo. El todoterreno.' },
    francotirador: { dano: 100, cadencia: 10, alcance: 100, modos: ['Abierto'], txt: 'Mira telescópica de 4×. Un tiro a la cabeza basta.' },
  };
  const MODO_ARMA = { pistola: 'Los dos terrenos', escopeta: 'Espacio cerrado', subfusil: 'Espacio cerrado', rifle: 'Espacio abierto', francotirador: 'Espacio abierto' };
  const barras = f => `<div class="stat">Daño<i style="--v:${f.dano}%"></i></div><div class="stat">Cadencia<i style="--v:${f.cadencia}%"></i></div><div class="stat">Alcance<i style="--v:${f.alcance}%"></i></div>`;
  const JUEGOS = { cerrado: ['pistola', 'escopeta', 'subfusil'], abierto: ['pistola', 'rifle', 'francotirador'] };
  const ICONOS = {
    pocion: '<path d="M17 2h10v5l6 7v8a3 3 0 0 1-3 3H14a3 3 0 0 1-3-3v-8l6-7z" fill="#34d399"/><path d="M20 12h4v3h3v4h-3v3h-4v-3h-3v-4h3z" fill="#fff"/>',
  };

  // ---------- Guardado ----------
  const CLAVE = 'duelo_real_v1';
  const G = Object.assign({ nombre: '', pid: '', cfg: { precision: 'normal', sonido: 'si', vibrar: 'si', mano: 'der' }, victorias: 0, partidas: 0 }, leer());
  G.cfg = Object.assign({ precision: 'normal', sonido: 'si', vibrar: 'si', mano: 'der', mira: 'toque' }, G.cfg);
  if (!G.pid) G.pid = Math.random().toString(36).slice(2, 12);
  function leer() { try { return JSON.parse(localStorage.getItem(CLAVE)) || {}; } catch (e) { return {}; } }
  function guardar() { try { localStorage.setItem(CLAVE, JSON.stringify(G)); } catch (e) { /* sin espacio */ } }
  guardar();

  // ---------- Estado de la partida ----------
  const S = {
    sala: null, modo: null, host: null, fase: 'menu', jugadores: [], yo: null, el: null, miPolo: null,
    armas: [], slot: 0, balas: {}, recargando: null, ultimo: 0, gatillo: false, apuntando: false,
    hp: 100, vivo: true, cura: true, puntos: [0, 0], ronda: 0, listo: false,
    stats: { tiros: 0, aciertos: 0, cabeza: 0, dano: 0 }, rival: null, rivalPolo: null,
  };
  window.DR = { S, G, ARMAS, NET, VISION, disparar: () => disparar() }; // para pruebas

  // ---------- Utilidades ----------
  let tToast = null;
  function toast(msg, ms) {
    const t = $('#toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(tToast); tToast = setTimeout(() => t.classList.remove('on'), ms || 2600);
  }
  function vibrar(p) { if (G.cfg.vibrar === 'si' && navigator.vibrate) try { navigator.vibrate(p); } catch (e) { /* no */ } }
  function mostrar(id) {
    $$('.pantalla').forEach(p => p.classList.toggle('activa', p.id === id));
    document.body.dataset.pantalla = id;
  }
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
  $('#nombre').addEventListener('input', e => { G.nombre = e.target.value.trim().slice(0, 16); guardar(); });
  $$('[data-ir]').forEach(b => b.addEventListener('click', () => { AUDIO.iniciar(); AUDIO.toque(); mostrar(b.dataset.ir); }));
  function pintarAjustes() {
    $$('[data-ajuste]').forEach(s => s.querySelectorAll('button').forEach(b => b.classList.toggle('on', G.cfg[s.dataset.ajuste] === b.dataset.v)));
    AUDIO.activo = G.cfg.sonido === 'si';
    document.body.classList.toggle('zurdo', G.cfg.mano === 'izq');
  }
  $$('[data-ajuste] button').forEach(b => b.addEventListener('click', () => {
    G.cfg[b.parentElement.dataset.ajuste] = b.dataset.v; guardar(); pintarAjustes(); AUDIO.toque();
    if (b.parentElement.dataset.ajuste === 'precision' && VISION.lm) VISION.cargar(G.cfg.precision).catch(() => {});
  }));
  pintarAjustes();
  const nombre = () => G.nombre || 'Jugador';
  function pintarPerfil() { $('#p-victorias').textContent = G.victorias; $('#p-partidas').textContent = G.partidas; }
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
        <div class="stats">${barras(FICHAS[a])}</div>
      </article>`).join('');
  })();

  // ---------- 3/4. Crear o unirse ----------
  $$('[data-modo]').forEach(b => b.addEventListener('click', async () => {
    AUDIO.toque();
    b.disabled = true;
    try {
      const code = await NET.nuevaSala();
      entrarSala(code, { crear: true, modo: b.dataset.modo });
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
    NET.conectar({ sala: code, pid: G.pid, nombre: nombre(), crear: !!o.crear, modo: o.modo });
    if (S.miPolo) NET.enviar({ t: 'polo', hist: S.miPolo.hist, colores: S.miPolo.colores });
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
  NET.escuchar('sala', m => {
    S.faseSrv = m.fase;
    S.modo = m.modo; S.host = m.host; S.jugadores = m.jugadores; S.ronda = m.ronda;
    S.yo = m.jugadores.find(j => j.id === G.pid) || null;
    S.el = m.jugadores.find(j => j.id !== G.pid) || null;
    S.rivalPolo = S.el && S.el.polo ? S.el.polo.hist : null;
    if (S.yo) { S.cura = S.yo.cura; S.puntos[0] = S.yo.puntos; }
    if (S.el) S.puntos[1] = S.el.puntos;
    pintarSala(m);
    pintarMarcador();
    if (S.fase === 'juego') pintarRanuras();
  });
  function pintarSala(m) {
    $('#sala-modo').textContent = m.modo === 'abierto' ? 'Espacio abierto · Pistola, Rifle, Sniper' : 'Espacio cerrado · Pistola, Escopeta, Subfusil';
    $('#jugadores').innerHTML = m.jugadores.map(j => `
      <li class="${j.id === G.pid ? 'yo' : ''}">
        <span class="swatch">${swatch(j.polo && j.polo.colores)}</span>
        <b>${esc(j.nombre)}</b><span class="rol">${j.id === G.pid ? 'Tú' : 'Rival'}</span>
        <span class="estado ${j.listo ? 'listo' : ''}">${!j.on ? 'Desconectado' : j.listo ? 'Listo' : j.polo ? 'Con polo' : 'Sin foto'}</span>
      </li>`).join('') + (m.jugadores.length < 2 ? '<li class="vacio"><span class="swatch"></span><span>Esperando rival…</span></li>' : '');
    const yo = m.jugadores.find(j => j.id === G.pid);
    S.listo = !!(yo && yo.listo);
    $('#listo-btn').classList.toggle('on', S.listo);
    $('#listo-btn').textContent = S.listo ? 'Listo ✓ · tocar para cancelar' : '¡Listo!';
    const el = m.jugadores.find(j => j.id !== G.pid);
    $('#sala-nota').textContent = !el ? 'Comparte el código con tu rival.'
      : !el.polo ? `${el.nombre} todavía no saca la foto de su polo: sin foto, el juego cuenta a cualquier persona.`
      : S.listo && !el.listo ? `Esperando a que ${el.nombre} toque Listo…` : 'Cuando los dos estén listos empieza la cuenta.';
    if ((m.fase === 'cuenta' || m.fase === 'juego' || m.fase === 'pausa') && S.fase !== 'juego') empezarJuego();
  }
  function pintarPolo() {
    const p = S.miPolo, mu = $('#polo-mio');
    mu.innerHTML = p ? swatch(p.colores) : ''; mu.classList.toggle('ok', !!p);
    $('#polo-estado').textContent = p ? 'Polo listo' : 'Falta la foto de tu polo';
    $('#polo-btn').textContent = p ? 'Repetir' : 'Foto del polo';
  }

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
      mostrar('s-sala');
    }
  }
  $('#polo-btn').addEventListener('click', abrirPolo);
  $('#polo-girar').addEventListener('click', () => { caraPolo = caraPolo === 'user' ? 'environment' : 'user'; abrirPolo(); });
  $('#polo-cancelar').addEventListener('click', () => { VISION.parar(); mostrar('s-sala'); });
  $('#polo-sacar').addEventListener('click', async () => {
    const b = $('#polo-sacar'); b.disabled = true; b.textContent = 'Mirando…';
    try { await Promise.race([VISION.cargar(G.cfg.precision), new Promise(r => setTimeout(r, 4000))]); } catch (e) { /* sin modelo: usa el recuadro */ }
    const f = await VISION.firmaPolo(8);
    b.disabled = false; b.textContent = 'Sacar foto';
    if (!f) { toast('No se vio bien. Prueba con más luz.'); return; }
    S.miPolo = f; VISION.parar(); AUDIO.cura(); vibrar(30);
    NET.enviar({ t: 'polo', hist: f.hist, colores: f.colores });
    pintarPolo(); mostrar('s-sala');
    toast(f.conPersona ? '¡Listo! Se reconoció tu polo.' : 'Listo. Para que sea más exacto, que se vea tu cuerpo en la foto.');
  });

  // ---------- Listo: aquí se piden los permisos (tiene que ser con un toque) ----------
  $('#listo-btn').addEventListener('click', async () => {
    AUDIO.iniciar();
    if (S.listo) { NET.enviar({ t: 'listo', v: false }); return; }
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
    try { await VISION.camara($('#cam'), 'environment'); }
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
    S.stats = { tiros: 0, aciertos: 0, cabeza: 0, dano: 0 };
    S.armas = JUEGOS[S.modo] || JUEGOS.cerrado;
    S.slot = 0; recargarTodo();
    mostrar('s-juego');
    $('#s-juego').classList.toggle('abierto', S.modo === 'abierto');
    $('#fin').classList.add('oculto');
    if (!ARMA3D.listo) ARMA3D.iniciar($('#arma')); else ARMA3D.ajustar();
    ARMA3D.activo(true); ARMA3D.precargar(S.armas);
    armarRanuras(); ponerArma(0, true);
    if (!VISION.stream && !PRUEBA) VISION.camara($('#cam'), 'environment').catch(() => toast('No hay cámara', 4000));
    if (S.modo === 'abierto') GEO.iniciar(p => NET.enviar({ t: 'pos', lat: p.lat, lon: p.lon, acc: p.acc }));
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
    $('#mira').className = a.mira === 'cruz' ? '' : a.mira;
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
    if (performance.now() - VISION.detT > 45) { const ds = VISION.detectar(); if (ds) VISION.marcarRival(ds, S.rivalPolo); }
    const res = calcularImpacto(a);
    if (res) {
      S.stats.aciertos++; if (res.zona === 'cabeza') S.stats.cabeza++;
      NET.enviar({ t: 'impacto', w: a, zona: res.zona === 'cabeza' ? 'cabeza' : 'cuerpo', frac: res.frac, dist: Math.round(res.dist * 10) / 10 });
      mostrarAcierto(res.zona === 'cabeza');
    }
    if (S.balas[a] === 0) setTimeout(recargar, 180); // recarga automática
    pintarRanuras();
  }
  let tGolpe = null;
  function golpe(f) {
    const m = $('#mira'), v = $('#vista');
    m.style.setProperty('--abre', (1.25 + f * 0.35).toFixed(2)); v.style.setProperty('--kick', (-3 - f * 5).toFixed(1) + 'px');
    clearTimeout(tGolpe); tGolpe = setTimeout(() => { m.style.setProperty('--abre', 1); v.style.setProperty('--kick', '0px'); }, 70);
  }
  function calcularImpacto(arma) {
    const ds = VISION.dets;
    if (!ds || !ds.length || performance.now() - VISION.detT > 400) return null;
    const objetivo = ds.find(x => x.rival);
    if (!objetivo) return null;
    const v = VISION.video, W = objetivo.W, H = objetivo.H;
    const zoom = S.apuntando ? ARMAS[arma].zoom : 1;
    // el centro de la pantalla siempre cae en el centro del video (la imagen se recorta parejo)
    const c = { x: W / 2, y: H / 2 };
    const escala = Math.max(innerWidth / W, innerHeight / H) * zoom; // px de pantalla por px de video
    const tol = 9 / escala; // pequeña ayuda de puntería: ~9 px de pantalla
    const d = ARMAS[arma];
    if (d.perdigones) {
      const R = Math.min(W, H) * 0.075; let n = 0, cab = false;
      for (let i = 0; i < d.perdigones; i++) {
        const ang = i / d.perdigones * Math.PI * 2, rr = i === 0 ? 0 : R * (i % 2 ? 0.5 : 1);
        const z = VISION.zona(objetivo, { x: c.x + Math.cos(ang) * rr, y: c.y + Math.sin(ang) * rr }, tol);
        if (z) { n++; if (i === 0 && z === 'cabeza') cab = true; }
      }
      if (!n) return null;
      return { zona: cab ? 'cabeza' : 'cuerpo', frac: n / d.perdigones, dist: objetivo.dist };
    }
    const z = VISION.zona(objetivo, c, tol);
    if (!z) return null;
    return { zona: z, frac: z === 'extremidad' ? 0.75 : 1, dist: objetivo.dist };
  }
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
    $('#fin').classList.add('oculto');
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
    if (m.id === G.pid) {
      const antes = S.hp; S.hp = m.hp; pintarVida();
      if (m.cura) { S.cura = false; AUDIO.cura(); toast('+50 de vida'); }
      else if (m.hp < antes) { AUDIO.dolor(); vibrar(m.cabeza ? [80, 40, 80] : 70); const d = $('#dolor'); d.classList.add('on'); setTimeout(() => d.classList.remove('on'), 60); }
    } else {
      if (m.por === G.pid && m.dmg) { numeroDano(m.dmg, m.cabeza); S.stats.dano += m.dmg; }
      $('#rv-barra').style.width = m.hp + '%';
    }
    pintarRanuras();
  });
  NET.escuchar('baja', m => {
    const yoGane = m.por === G.pid;
    if (m.id === G.pid) S.vivo = false;
    S.gatillo = false; apuntar(false);
    pintarRanuras();
    if (m.fin) {
      setTimeout(() => finPartida(yoGane), 1300);
      aviso(yoGane ? '¡Bien!' : 'Te dieron', m.cabeza ? 'Tiro a la cabeza' : '', 1300);
    } else {
      aviso(yoGane ? '¡Ronda tuya!' : 'Te dieron', (m.cabeza ? '¡A la cabeza! · ' : '') + 'Siguiente ronda en 4 s', 3500);
      if (yoGane) AUDIO.gana(); else AUDIO.pierde();
    }
  });
  NET.escuchar('disparo', m => { if (S.fase === 'juego') AUDIO.disparo(m.w, true); });
  NET.escuchar('pos', m => { GEO.rival = { lat: m.lat, lon: m.lon, acc: m.acc, t: Date.now() }; });
  function finPartida(gane) {
    G.partidas++; if (gane) G.victorias++; guardar();
    if (gane) AUDIO.gana(); else AUDIO.pierde();
    const h = $('#fin-t'); h.textContent = gane ? '¡Ganaste!' : 'Perdiste'; h.className = gane ? 'gana' : 'pierde';
    $('#fin-tag').textContent = gane ? 'Victoria' : 'Derrota'; pintarPerfil();
    $('#fin-s').textContent = `${S.puntos[0]} – ${S.puntos[1]} contra ${S.el ? S.el.nombre : 'tu rival'}`;
    const prec = S.stats.tiros ? Math.round(S.stats.aciertos / S.stats.tiros * 100) : 0;
    $('#fin-stats').innerHTML = `<li><b>${S.stats.dano}</b>Daño hecho</li><li><b>${prec}%</b>Puntería</li><li><b>${S.stats.cabeza}</b>A la cabeza</li><li><b>${G.victorias}/${G.partidas}</b>Victorias</li>`;
    $('#fin').classList.remove('oculto'); $('#aviso').classList.add('oculto');
    $('#fin-revancha').textContent = 'Revancha';
  }
  $('#fin-revancha').addEventListener('click', () => { NET.enviar({ t: 'listo', v: true }); $('#fin-revancha').textContent = 'Esperando al rival…'; });
  $('#fin-salir').addEventListener('click', () => { terminarJuegoLocal(); salirSala(); });
  function soltarHorizontal() { try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { /* nada */ } }

  function pintarVida() {
    $('#mv-barra').style.width = S.hp + '%'; $('#mv-num').textContent = S.hp;
    $('#mv-barra').style.background = S.hp > 50 ? '' : S.hp > 25 ? 'linear-gradient(90deg,#f59e0b,#fcd34d)' : 'linear-gradient(90deg,#dc2626,#f87171)';
  }
  function pintarMarcador() {
    $('#m-yo').textContent = S.puntos[0]; $('#m-el').textContent = S.puntos[1];
    $('#m-ronda').textContent = `Ronda ${Math.max(1, S.ronda)}`;
    $('#rv-nombre').textContent = S.el ? S.el.nombre : 'Rival';
    if (S.el) $('#rv-barra').style.width = S.el.hp + '%';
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
      if (ds) { const r = VISION.marcarRival(ds, S.rivalPolo); dibujarMarcas(ds); etiqueta(r); }
      if (VISION.luz != null) ARMA3D.luz(VISION.luz / 0.42);
    }
    if (S.modo === 'abierto' && now - tRadar > 500) {
      tRadar = now; const r = GEO.dibujar($('#radar'));
      $('#radar-txt').textContent = r.txt + (r.acc ? ` · GPS ±${r.acc} m` : '');
    }
  }
  function etiqueta(r) {
    const e = $('#etiqueta'), m = $('#mira');
    let enMira = false;
    if (r) {
      const z = VISION.zona(r, { x: r.W / 2, y: r.H / 2 }, 0);
      enMira = !!z;
      e.textContent = `${S.el ? S.el.nombre : 'Rival'} · ${Math.round(r.dist)} m`;
    } else e.textContent = '';
    e.classList.toggle('rival', !!r);
    m.classList.toggle('rival', enMira);
  }
  function dibujarMarcas(ds) {
    const c = mctx, w = marcas.width, h = marcas.height;
    c.clearRect(0, 0, w, h);
    if (!ds.length) return;
    const W = ds[0].W, H = ds[0].H, k = Math.max(w / W, h / H), ox = (w - W * k) / 2, oy = (h - H * k) / 2;
    const X = x => ox + x * k, Y = y => oy + y * k;
    for (const d of ds) {
      const b = d.caja, x0 = X(b.x0) - 8, y0 = Y(b.y0) - 8, x1 = X(b.x1) + 8, y1 = Y(b.y1) + 8;
      const L = Math.min(28, (x1 - x0) / 3);
      c.lineWidth = d.rival ? 4 : 2.5; c.strokeStyle = d.rival ? '#ff3b30' : 'rgba(255,255,255,.55)';
      c.beginPath();
      c.moveTo(x0, y0 + L); c.lineTo(x0, y0); c.lineTo(x0 + L, y0);
      c.moveTo(x1 - L, y0); c.lineTo(x1, y0); c.lineTo(x1, y0 + L);
      c.moveTo(x1, y1 - L); c.lineTo(x1, y1); c.lineTo(x1 - L, y1);
      c.moveTo(x0 + L, y1); c.lineTo(x0, y1); c.lineTo(x0, y1 - L);
      c.stroke();
      if (!d.rival && S.rivalPolo) {
        c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(x0, y1 + 4, 118, 22);
        c.fillStyle = '#fff'; c.font = `600 ${13 * (devicePixelRatio > 1 ? 1.6 : 1)}px Rubik, sans-serif`; c.fillText('No es tu rival', x0 + 6, y1 + 20);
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
    VISION.falsas = lista ? () => lista.map(p => VISION.personaSintetica(W, H, W / 2 + (p.dx || 0) * W, H / 2 + (p.dy || 0) * H, (p.alto || 0.6) * H, p.color ? VISION.histDeColor(...p.color) : null)) : null;
  };
})();
