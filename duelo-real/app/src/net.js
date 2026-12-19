// Conexión con la sala en línea (WebSocket al servidor de Cloudflare). Se reconecta sola si se corta.
(function () {
  'use strict';
  const N = window.NET = { ws: null, abierta: false, cola: [], ping: 0, on: {} };
  let datos = null, intentos = 0, cerradoAMano = false, tPing = null;
  N.conectar = function (d) { datos = d; cerradoAMano = false; intentos = 0; abrir(); };
  function abrir() {
    const proto = location.protocol === 'https:' ? 'wss' : 'ws';
    const q = new URLSearchParams({ sala: datos.sala, pid: datos.pid, nombre: datos.nombre });
    if (datos.crear) { q.set('crear', '1'); q.set('modo', datos.modo); q.set('formato', String(datos.formato || 1)); }
    const ws = new WebSocket(`${proto}://${location.host}/ws?${q}`);
    N.ws = ws;
    ws.onopen = () => {
      N.abierta = true; intentos = 0; datos.crear = false; // al reconectar ya no se crea de nuevo
      while (N.cola.length) ws.send(N.cola.shift());
      clearInterval(tPing);
      tPing = setInterval(() => N.enviar({ t: 'ping', c: performance.now() }), 4000);
      N.emitir('conectado');
    };
    ws.onmessage = ev => {
      let m; try { m = JSON.parse(ev.data); } catch (e) { return; }
      if (m.t === 'pong') { N.ping = Math.round(performance.now() - m.c); return; }
      N.emitir(m.t, m);
    };
    ws.onclose = ev => {
      if (N.ws !== ws) return;
      N.abierta = false; clearInterval(tPing);
      if (cerradoAMano || (ev.code >= 4000 && ev.code < 4100)) { N.emitir('cerrado', { code: ev.code }); return; }
      intentos++;
      N.emitir('reconectando', { intentos });
      if (intentos > 12) { N.emitir('cerrado', { code: 0 }); return; }
      setTimeout(() => { if (!cerradoAMano) abrir(); }, Math.min(5000, 400 * intentos));
    };
  }
  N.enviar = function (o) {
    const s = JSON.stringify(o);
    if (N.abierta && N.ws.readyState === 1) N.ws.send(s);
    else if (o.t !== 'pos' && o.t !== 'ping' && o.t !== 'disparo') N.cola.push(s);
  };
  N.cerrar = function () { cerradoAMano = true; N.cola = []; clearInterval(tPing); if (N.ws) try { N.ws.close(1000); } catch (e) { /* nada */ } N.ws = null; N.abierta = false; };
  N.emitir = function (t, m) { (N.on[t] || []).forEach(f => f(m || {})); };
  N.escuchar = function (t, f) { (N.on[t] = N.on[t] || []).push(f); };
  N.nuevaSala = async function () {
    const r = await fetch('/api/nueva', { method: 'POST' });
    const j = await r.json();
    if (!r.ok || !j.code) throw new Error(j.error || 'No se pudo crear la sala');
    return j.code;
  };
})();
