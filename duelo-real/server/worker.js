// Duelo Real: servidor. Cada sala (código de 4 números) es un Durable Object que conecta a los dos
// celulares por WebSocket, lleva la vida, las rondas y el marcador, y decide el daño (así nadie
// puede inventarse tiros). La ubicación solo se reenvía al rival de la sala y nunca se guarda.

// Daño por arma: base, multiplicador a la cabeza, distancia hasta donde pega completo y donde ya
// casi no hace daño, y el tiempo mínimo entre tiros (para frenar trampas).
const ARMAS = {
  pistola: { dmg: 24, cabeza: 1.8, cerca: 12, lejos: 35, min: 0.22, modos: ['cerrado', 'abierto'] },
  escopeta: { dmg: 75, cabeza: 1.25, cerca: 4, lejos: 16, min: 0.75, modos: ['cerrado'] },
  subfusil: { dmg: 11, cabeza: 1.6, cerca: 8, lejos: 25, min: 0.07, modos: ['cerrado'] },
  rifle: { dmg: 19, cabeza: 1.7, cerca: 25, lejos: 70, min: 0.11, modos: ['abierto'] },
  francotirador: { dmg: 80, cabeza: 2.0, cerca: 60, lejos: 200, min: 1.2, modos: ['abierto'] },
};
const META = 3;          // gana quien llega primero a 3 rondas
const CURA = 50;         // la poción cura 50 (una por partida)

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
    this.modo = null; this.host = null; this.fase = 'sala'; this.ronda = 0; this.timer = null; this.creada = 0;
  }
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
    let j = this.jug.get(pid);
    if (j) { try { j.ws.close(4000, 'Te conectaste desde otro lado'); } catch (e) { /* ya cerrado */ } j.ws = srv; j.on = true; j.nombre = nombre; }
    else {
      if (!crear && this.jug.size === 0) { srv.send(JSON.stringify({ t: 'error', msg: 'Esa sala no existe. Revisa el código.' })); srv.close(4004, 'no existe'); return new Response(null, { status: 101, webSocket: cli }); }
      if (crear && this.jug.size > 0) { srv.send(JSON.stringify({ t: 'error', msg: 'Ese código ya está en uso.' })); srv.close(4009, 'ocupada'); return new Response(null, { status: 101, webSocket: cli }); }
      if (this.jug.size >= 2) { srv.send(JSON.stringify({ t: 'error', msg: 'La sala ya está llena (son 2 jugadores).' })); srv.close(4003, 'llena'); return new Response(null, { status: 101, webSocket: cli }); }
      if (crear) { this.modo = modo === 'abierto' ? 'abierto' : 'cerrado'; this.host = pid; this.creada = Date.now(); this.fase = 'sala'; this.ronda = 0; }
      j = { id: pid, ws: srv, on: true, nombre, listo: false, polo: null, hp: 100, vivo: true, cura: true, ultimo: {}, puntos: 0, pos: null };
      this.jug.set(pid, j);
    }
    srv.addEventListener('message', ev => { try { this.mensaje(j, JSON.parse(ev.data)); } catch (e) { /* mensaje dañado */ } });
    const fuera = () => { if (j.ws !== srv) return; j.on = false; this.salio(j); };
    srv.addEventListener('close', fuera); srv.addEventListener('error', fuera);
    srv.send(JSON.stringify({ t: 'hola', tu: pid }));
    this.enviarSala();
    return new Response(null, { status: 101, webSocket: cli });
  }
  rival(j) { for (const o of this.jug.values()) if (o !== j) return o; return null; }
  a(j, o) { if (j && j.on) try { j.ws.send(JSON.stringify(o)); } catch (e) { /* desconectado */ } }
  todos(o) { for (const j of this.jug.values()) this.a(j, o); }
  enviarSala() {
    this.todos({ t: 'sala', modo: this.modo, host: this.host, fase: this.fase, ronda: this.ronda, meta: META,
      jugadores: [...this.jug.values()].map(j => ({ id: j.id, nombre: j.nombre, listo: j.listo, on: j.on, polo: j.polo, hp: j.hp, vivo: j.vivo, cura: j.cura, puntos: j.puntos })) });
  }
  salio(j) {
    if (this.fase === 'sala' || this.fase === 'fin') {
      this.jug.delete(j.id);
      if (this.host === j.id) { const o = this.rival(j); this.host = o ? o.id : null; }
    }
    if (![...this.jug.values()].some(x => x.on)) { clearTimeout(this.timer); this.jug.clear(); this.fase = 'sala'; this.modo = null; return; }
    this.todos({ t: 'aviso', msg: j.nombre + ' se desconectó' });
    this.enviarSala();
  }
  mensaje(j, m) {
    const r = this.rival(j);
    switch (m.t) {
      case 'polo':
        if (Array.isArray(m.hist) && m.hist.length <= 40) { j.polo = { hist: m.hist.map(v => Math.max(0, Math.min(1, +v || 0))), colores: (Array.isArray(m.colores) ? m.colores : []).slice(0, 3).map(c => String(c)).filter(c => /^(#[0-9a-f]{3,8}|hsl\(\d{1,3} \d{1,3}% \d{1,3}%\))$/i.test(c)) }; this.enviarSala(); }
        break;
      case 'listo':
        if (this.fase !== 'sala' && this.fase !== 'fin') return;
        j.listo = !!m.v; this.enviarSala();
        if (this.jug.size === 2 && [...this.jug.values()].every(x => x.listo && x.on)) this.empezarPartida();
        break;
      case 'disparo':
        if (this.fase === 'juego' && r) this.a(r, { t: 'disparo', w: ARMAS[m.w] ? m.w : 'pistola' });
        break;
      case 'impacto': this.impacto(j, r, m); break;
      case 'cura':
        if (this.fase !== 'juego' || !j.vivo || !j.cura) return;
        j.cura = false; j.hp = Math.min(100, j.hp + CURA);
        this.todos({ t: 'vida', id: j.id, hp: j.hp, cura: true }); this.enviarSala();
        break;
      case 'pos':
        if (this.modo !== 'abierto' || this.fase !== 'juego' || !r) return;
        if (Math.abs(m.lat) <= 90 && Math.abs(m.lon) <= 180) this.a(r, { t: 'pos', lat: +m.lat, lon: +m.lon, acc: Math.min(999, +m.acc || 50) });
        break;
      case 'ping': this.a(j, { t: 'pong', c: m.c }); break;
    }
  }
  empezarPartida() {
    for (const x of this.jug.values()) { x.puntos = 0; x.cura = true; x.listo = false; }
    this.ronda = 0; this.empezarRonda();
  }
  empezarRonda() {
    this.ronda++;
    for (const x of this.jug.values()) { x.hp = 100; x.vivo = true; x.ultimo = {}; }
    this.fase = 'cuenta'; this.enviarSala();
    this.todos({ t: 'cuenta', ronda: this.ronda, s: 5 });
    clearTimeout(this.timer);
    this.timer = setTimeout(() => { this.fase = 'juego'; this.inicio = Date.now(); this.enviarSala(); this.todos({ t: 'ya', ronda: this.ronda }); }, 5000);
  }
  impacto(j, r, m) {
    if (this.fase !== 'juego' || !r || !j.vivo || !r.vivo) return;
    const w = ARMAS[m.w]; if (!w || !w.modos.includes(this.modo)) return;
    const now = Date.now();
    if (now - (j.ultimo[m.w] || 0) < w.min * 1000 * 0.8) return;
    j.ultimo[m.w] = now;
    const d = Math.max(0.5, Math.min(300, +m.dist || 10));
    const caida = d <= w.cerca ? 1 : d >= w.lejos ? 0.15 : 1 - 0.85 * (d - w.cerca) / (w.lejos - w.cerca);
    const frac = Math.max(0.1, Math.min(1, m.frac == null ? 1 : +m.frac));
    const cabeza = m.zona === 'cabeza';
    const dmg = Math.round(w.dmg * caida * frac * (cabeza ? w.cabeza : 1));
    r.hp = Math.max(0, r.hp - dmg);
    this.todos({ t: 'vida', id: r.id, hp: r.hp, por: j.id, dmg, cabeza, w: m.w });
    if (r.hp <= 0) {
      r.vivo = false; j.puntos++;
      const fin = j.puntos >= META;
      this.fase = fin ? 'fin' : 'pausa';
      this.todos({ t: 'baja', id: r.id, por: j.id, w: m.w, cabeza, fin });
      this.enviarSala();
      clearTimeout(this.timer);
      if (!fin) this.timer = setTimeout(() => this.empezarRonda(), 4000);
    }
  }
}
