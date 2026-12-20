// Duelo Real: servidor. Cada sala (código de 4 números) es un Durable Object que conecta a los dos
// celulares por WebSocket, lleva la vida, las rondas y el marcador, y decide el daño (así nadie
// puede inventarse tiros). La ubicación solo se reenvía al rival de la sala y nunca se guarda.

// Daño por arma, como en Fortnite: cada una pega más en su distancia ideal. `rango` son puntos
// [metros, multiplicador] (entre puntos se interpola): la escopeta y el subfusil ("la cuadradita")
// mandan de cerca, la pistola a media distancia, el rifle de media a lejos y la sniper de lejos.
// `min` es el tiempo mínimo entre tiros (frena trampas).
const ARMAS = {
  pistola: { dmg: 24, cabeza: 1.8, min: 0.22, modos: ['cerrado', 'abierto'], rango: [[0, 0.9], [5, 1], [10, 1.2], [20, 1.2], [30, 0.9], [45, 0.55], [70, 0.3]] },
  escopeta: { dmg: 75, cabeza: 1.25, min: 0.75, modos: ['cerrado'], rango: [[0, 1.2], [3, 1], [6, 0.75], [10, 0.45], [16, 0.2], [25, 0.1]] },
  subfusil: { dmg: 14, cabeza: 1.6, min: 0.07, modos: ['cerrado'], rango: [[0, 1.35], [4, 1.3], [8, 1], [15, 0.7], [25, 0.4], [40, 0.25]] },
  rifle: { dmg: 19, cabeza: 1.7, min: 0.11, modos: ['abierto'], rango: [[0, 0.9], [8, 1], [25, 1.1], [45, 1], [70, 0.7], [100, 0.45]] },
  francotirador: { dmg: 80, cabeza: 2.0, min: 1.2, modos: ['abierto'], rango: [[0, 0.75], [10, 0.85], [25, 1], [50, 1.2], [100, 1.3], [200, 1.1]] },
};
function multRango(w, d) {
  const r = w.rango;
  if (d <= r[0][0]) return r[0][1];
  for (let i = 1; i < r.length; i++) if (d <= r[i][0]) { const [d0, m0] = r[i - 1], [d1, m1] = r[i]; return m0 + (m1 - m0) * (d - d0) / (d1 - d0); }
  return r[r.length - 1][1];
}
const META = 3;          // gana quien llega primero a 3 rondas
const CURA = 50;         // la poción cura 50 (una por partida)
const COLOR = /^#[0-9a-f]{6}$/i;
const otro = e => (e === 'A' ? 'B' : 'A');
const MAX_LIBRE = 6; // todos contra todos: de 3 a 6 jugadores

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/api/nueva') {
      // código libre de 4 números
      for (let k = 0; k < 8; k++) {
        const code = String(1000 + Math.floor(Math.random() * 9000));
        const stub = env.SALAS.get(env.SALAS.idFromName(code));
        const r = await stub.fetch('https://sala/estado');
        const s = await r.json();
        if (!s.ocupada) return json({ code });
      }
      return json({ error: 'No hay salas libres, prueba otra vez' }, 503);
    }
    if (url.pathname === '/ws') {
      const code = url.searchParams.get('sala') || '';
      if (!/^\d{4}$/.test(code)) return new Response('Código de sala inválido', { status: 400 });
      if (req.headers.get('Upgrade') !== 'websocket') return new Response('Se espera WebSocket', { status: 426 });
      return env.SALAS.get(env.SALAS.idFromName(code)).fetch(req);
    }
    if (url.pathname.startsWith('/api/')) return json({ error: 'No existe' }, 404);
    if (env.ASSETS) return env.ASSETS.fetch(req);
    return archivoKV(env, url.pathname);
  },
};

// En la nube los archivos de app/ pueden vivir en Workers KV (los sube scripts/subir-kv.mjs);
// en la compu, wrangler dev usa [assets]. La clave es la ruta ("index.html", "src/juego.js"...).
const TIPOS = {
  html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', mjs: 'text/javascript; charset=utf-8',
  css: 'text/css; charset=utf-8', json: 'application/json', webmanifest: 'application/manifest+json',
  svg: 'image/svg+xml', woff2: 'font/woff2', webp: 'image/webp', png: 'image/png', wasm: 'application/wasm', task: 'application/octet-stream',
};
async function archivoKV(env, ruta) {
  let clave = decodeURIComponent(ruta).replace(/^\/+/, '');
  if (clave === '' || clave.endsWith('/')) clave += 'index.html';
  if (clave.includes('..')) return new Response('No existe', { status: 404 });
  const datos = await env.ARCHIVOS.get(clave, 'arrayBuffer');
  if (!datos) return new Response('No existe', { status: 404 });
  const ext = clave.split('.').pop().toLowerCase();
  const larga = /^(models|vendor|modelos)\//.test(clave);
  return new Response(datos, { headers: {
    'content-type': TIPOS[ext] || 'application/octet-stream',
    'cache-control': larga ? 'public, max-age=604800' : 'public, max-age=60',
  } });
}
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const limpio = (s, n) => String(s || '').replace(/[<>&"'`]/g, '').trim().slice(0, n);

export class Sala {
  constructor(state, env) {
    this.state = state;
    this.jug = new Map();      // id → jugador
    this.modo = null; this.formato = 1; this.libre = false; this.host = null; this.fase = 'sala'; this.ronda = 0; this.timer = null; this.creada = 0;
    this.puntos = { A: 0, B: 0 };
  }
  get max() { return this.libre ? MAX_LIBRE : this.formato * 2; }
  async fetch(req) {
    const url = new URL(req.url);
    if (url.pathname === '/estado') return json({ ocupada: this.jug.size > 0 });
    const pair = new WebSocketPair();
    const [cli, srv] = Object.values(pair);
    srv.accept();
    const pid = limpio(url.searchParams.get('pid'), 24) || crypto.randomUUID().slice(0, 12);
    const nombre = limpio(url.searchParams.get('nombre'), 16) || 'Jugador';
    const modo = url.searchParams.get('modo');
    const crear = url.searchParams.get('crear') === '1';
    const cerrar = (msg, code) => { srv.send(JSON.stringify({ t: 'error', msg })); srv.close(code, 'no'); return new Response(null, { status: 101, webSocket: cli }); };
    let j = this.jug.get(pid);
    if (j) { try { j.ws.close(4000, 'Te conectaste desde otro lado'); } catch (e) { /* ya cerrado */ } j.ws = srv; j.on = true; j.nombre = nombre; }
    else {
      if (!crear && this.jug.size === 0) return cerrar('Esa sala no existe. Revisa el código.', 4004);
      if (crear && this.jug.size > 0) return cerrar('Ese código ya está en uso.', 4009);
      if (crear) {
        this.modo = modo === 'abierto' ? 'abierto' : 'cerrado';
        this.libre = url.searchParams.get('formato') === 'todos';
        this.formato = this.libre ? 1 : Math.max(1, Math.min(3, parseInt(url.searchParams.get('formato'), 10) || 1));
        this.host = pid; this.creada = Date.now(); this.fase = 'sala'; this.ronda = 0; this.puntos = {};
      }
      if (this.jug.size >= this.max) return cerrar(this.libre ? `La sala ya está llena (${MAX_LIBRE} jugadores).` : `La sala ya está llena (${this.formato} contra ${this.formato}).`, 4003);
      if (this.fase !== 'sala' && this.fase !== 'fin') return cerrar('La partida ya empezó. Espera a que termine.', 4005);
      const enA = this.equipo('A').length, enB = this.equipo('B').length;
      // todos contra todos: cada uno es su propio "equipo" (J1…J6)
      const libre = () => { for (let n = 1; n <= MAX_LIBRE; n++) if (!this.equipo('J' + n).length) return 'J' + n; return 'J' + (this.jug.size + 1); };
      j = { id: pid, ws: srv, on: true, nombre, equipo: this.libre ? libre() : enA <= enB ? 'A' : 'B', listo: false, polo: null, ropa: null, hp: 100, vivo: true, cura: true, ultimo: {}, bajas: 0 };
      this.jug.set(pid, j);
    }
    srv.addEventListener('message', ev => { try { this.mensaje(j, JSON.parse(ev.data)); } catch (e) { /* mensaje dañado */ } });
    const fuera = () => { if (j.ws !== srv) return; j.on = false; this.salio(j); };
    srv.addEventListener('close', fuera); srv.addEventListener('error', fuera);
    srv.send(JSON.stringify({ t: 'hola', tu: pid }));
    this.enviarSala();
    return new Response(null, { status: 101, webSocket: cli });
  }
  equipo(e) { return [...this.jug.values()].filter(x => x.equipo === e); }
  a(j, o) { if (j && j.on) try { j.ws.send(JSON.stringify(o)); } catch (e) { /* desconectado */ } }
  todos(o, menos) { for (const j of this.jug.values()) if (j !== menos) this.a(j, o); }
  enviarSala() {
    this.todos({ t: 'sala', modo: this.modo, formato: this.formato, libre: this.libre, max: this.max, host: this.host, fase: this.fase, ronda: this.ronda, meta: META, puntos: this.puntos,
      jugadores: [...this.jug.values()].map(j => ({ id: j.id, nombre: j.nombre, equipo: j.equipo, listo: j.listo, on: j.on, polo: j.polo, ropa: j.ropa, hp: j.hp, vivo: j.vivo, cura: j.cura, bajas: j.bajas })) });
  }
  salio(j) {
    if (this.fase === 'sala' || this.fase === 'fin') {
      this.jug.delete(j.id);
      if (this.host === j.id) { const o = [...this.jug.values()][0]; this.host = o ? o.id : null; }
    }
    if (![...this.jug.values()].some(x => x.on)) { clearTimeout(this.timer); this.jug.clear(); this.fase = 'sala'; this.modo = null; return; }
    this.todos({ t: 'aviso', msg: j.nombre + ' se desconectó' });
    // en plena ronda, el que se va cuenta como fuera de combate
    if (this.fase === 'juego' && j.vivo) { j.vivo = false; j.hp = 0; this.todos({ t: 'baja', id: j.id, por: null, desconecto: true, ...this.revisarRonda() }); }
    this.enviarSala();
  }
  mensaje(j, m) {
    switch (m.t) {
      case 'polo':
        if (Array.isArray(m.hist) && m.hist.length <= 40) { j.polo = { hist: m.hist.map(v => Math.max(0, Math.min(1, +v || 0))), colores: (Array.isArray(m.colores) ? m.colores : []).slice(0, 3).map(c => String(c)).filter(c => /^(#[0-9a-f]{3,8}|hsl\(\d{1,3} \d{1,3}% \d{1,3}%\))$/i.test(c)) }; this.enviarSala(); }
        break;
      case 'ropa': {
        const ok = c => (COLOR.test(String(c || '')) ? String(c).toLowerCase() : null);
        const r = { arriba: ok(m.arriba), abajo: ok(m.abajo) };
        j.ropa = r.arriba || r.abajo ? r : null; this.enviarSala();
        break;
      }
      case 'equipo':
        if (this.fase !== 'sala' && this.fase !== 'fin') return;
        if (this.libre) return;
        if (this.equipo(otro(j.equipo)).length >= this.formato) { this.a(j, { t: 'aviso', msg: 'El otro equipo está lleno' }); return; }
        j.equipo = otro(j.equipo); j.listo = false; this.enviarSala();
        break;
      case 'listo':
        if (this.fase !== 'sala' && this.fase !== 'fin') return;
        j.listo = !!m.v; this.enviarSala();
        const todosListos = [...this.jug.values()].every(x => x.listo && x.on);
        if (this.libre ? this.jug.size >= 3 && todosListos : this.jug.size === this.max && this.equipo('A').length === this.formato && todosListos) this.empezarPartida();
        break;
      case 'disparo':
        if (this.fase === 'juego') this.todos({ t: 'disparo', id: j.id, w: ARMAS[m.w] ? m.w : 'pistola' }, j);
        break;
      case 'impacto': this.impacto(j, m); break;
      case 'cura':
        if (this.fase !== 'juego' || !j.vivo || !j.cura) return;
        j.cura = false; j.hp = Math.min(100, j.hp + CURA);
        this.todos({ t: 'vida', id: j.id, hp: j.hp, cura: true }); this.enviarSala();
        break;
      case 'pos':
        if (this.modo !== 'abierto' || this.fase !== 'juego') return;
        if (Math.abs(m.lat) <= 90 && Math.abs(m.lon) <= 180) this.todos({ t: 'pos', id: j.id, lat: +m.lat, lon: +m.lon, acc: Math.min(999, +m.acc || 50) }, j);
        break;
      case 'ping': this.a(j, { t: 'pong', c: m.c }); break;
    }
  }
  empezarPartida() {
    for (const x of this.jug.values()) { x.cura = true; x.listo = false; x.bajas = 0; }
    this.puntos = {};
    for (const x of this.jug.values()) this.puntos[x.equipo] = 0;
    this.ronda = 0; this.empezarRonda();
  }
  empezarRonda() {
    this.ronda++;
    for (const x of this.jug.values()) { x.hp = 100; x.vivo = x.on; x.ultimo = {}; }
    this.fase = 'cuenta'; this.enviarSala();
    this.todos({ t: 'cuenta', ronda: this.ronda, s: 5 });
    clearTimeout(this.timer);
    this.timer = setTimeout(() => { this.fase = 'juego'; this.inicio = Date.now(); this.enviarSala(); this.todos({ t: 'ya', ronda: this.ronda }); }, 5000);
  }
  // ¿Queda un solo equipo (o jugador, en todos contra todos) en pie? Entonces la ronda es suya.
  revisarRonda() {
    const enPie = [...new Set([...this.jug.values()].filter(x => x.vivo).map(x => x.equipo))];
    if (enPie.length > 1) return { ronda: false, quedan: [...this.jug.values()].filter(x => x.vivo).length };
    const ganador = enPie[0];
    if (!ganador) { // nadie en pie (todos desconectados): se repite la ronda
      this.fase = 'pausa'; clearTimeout(this.timer); this.timer = setTimeout(() => this.empezarRonda(), 4000);
      return { ronda: true, gana: null, fin: false };
    }
    this.puntos[ganador] = (this.puntos[ganador] || 0) + 1;
    const fin = this.puntos[ganador] >= META;
    this.fase = fin ? 'fin' : 'pausa';
    clearTimeout(this.timer);
    if (!fin) this.timer = setTimeout(() => this.empezarRonda(), 4000);
    return { ronda: true, gana: ganador, fin };
  }
  impacto(j, m) {
    if (this.fase !== 'juego' || !j.vivo) return;
    const r = this.jug.get(String(m.obj || ''));
    if (!r || !r.vivo || r.equipo === j.equipo) return;      // sin fuego amigo
    const w = ARMAS[m.w]; if (!w || !w.modos.includes(this.modo)) return;
    const now = Date.now();
    if (now - (j.ultimo[m.w] || 0) < w.min * 1000 * 0.8) return;
    j.ultimo[m.w] = now;
    const d = Math.max(0.5, Math.min(300, +m.dist || 10));
    const frac = Math.max(0.1, Math.min(1, m.frac == null ? 1 : +m.frac));
    const cabeza = m.zona === 'cabeza';
    const dmg = Math.max(1, Math.round(w.dmg * multRango(w, d) * frac * (cabeza ? w.cabeza : 1)));
    r.hp = Math.max(0, r.hp - dmg);
    this.todos({ t: 'vida', id: r.id, hp: r.hp, por: j.id, dmg, cabeza, w: m.w, dist: Math.round(d) });
    if (r.hp <= 0) {
      r.vivo = false; j.bajas++;
      this.todos({ t: 'baja', id: r.id, por: j.id, w: m.w, cabeza, ...this.revisarRonda() });
      this.enviarSala();
    }
  }
}
