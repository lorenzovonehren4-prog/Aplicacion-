// Ubicación y brújula para el radar del modo "Espacio abierto". La ubicación solo se manda a tu
// los demás jugadores de la sala mientras dura la partida.
(function () {
  'use strict';
  const G = window.GEO = { yo: null, otros: {}, rumbo: null, watch: null, tEnvio: 0 };
  G.permiso = function () {
    return new Promise(res => {
      if (!navigator.geolocation) return res(false);
      navigator.geolocation.getCurrentPosition(p => { G.yo = pos(p); res(true); }, () => res(false), { enableHighAccuracy: true, timeout: 12000, maximumAge: 5000 });
    });
  };
  const pos = p => ({ lat: p.coords.latitude, lon: p.coords.longitude, acc: p.coords.accuracy, t: Date.now() });
  G.iniciar = function (enviar) {
    G.parar();
    if (!navigator.geolocation) return;
    G.watch = navigator.geolocation.watchPosition(p => {
      G.yo = pos(p);
      if (Date.now() - G.tEnvio > 1800) { G.tEnvio = Date.now(); enviar(G.yo); }
    }, () => {}, { enableHighAccuracy: true, maximumAge: 1000, timeout: 15000 });
    // el GPS solo avisa cuando te mueves: si estás quieto igual mandamos la última posición
    G.tic = setInterval(() => { if (G.yo && Date.now() - G.tEnvio > 1800) { G.tEnvio = Date.now(); enviar(G.yo); } }, 2000);
  };
  G.parar = function () { if (G.watch != null) navigator.geolocation.clearWatch(G.watch); G.watch = null; clearInterval(G.tic); G.otros = {}; };
  // brújula
  async function permisoBrujula() {
    const D = window.DeviceOrientationEvent;
    if (D && typeof D.requestPermission === 'function') { try { return (await D.requestPermission()) === 'granted'; } catch (e) { return false; } }
    return !!D;
  }
  G.permisoBrujula = permisoBrujula;
  function orient(e) {
    let r = null;
    if (typeof e.webkitCompassHeading === 'number') r = e.webkitCompassHeading;
    else if (e.absolute && typeof e.alpha === 'number') r = 360 - e.alpha;
    if (r == null) return;
    const giro = (screen.orientation && screen.orientation.angle) || window.orientation || 0;
    G.rumbo = (r + giro + 360) % 360;
  }
  G.escucharBrujula = function () {
    window.removeEventListener('deviceorientationabsolute', orient);
    window.removeEventListener('deviceorientation', orient);
    if ('ondeviceorientationabsolute' in window) window.addEventListener('deviceorientationabsolute', orient);
    window.addEventListener('deviceorientation', orient);
  };
  // distancia (m) y dirección (grados desde el norte) entre dos puntos
  G.medir = function (a, b) {
    const R = 6371000, rad = Math.PI / 180;
    const dLat = (b.lat - a.lat) * rad, dLon = (b.lon - a.lon) * rad;
    const la1 = a.lat * rad, la2 = b.lat * rad;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(la1) * Math.cos(la2) * Math.sin(dLon / 2) ** 2;
    const dist = 2 * R * Math.asin(Math.sqrt(h));
    const y = Math.sin(dLon) * Math.cos(la2), x = Math.cos(la1) * Math.sin(la2) - Math.sin(la1) * Math.cos(la2) * Math.cos(dLon);
    return { dist, rumbo: (Math.atan2(y, x) / rad + 360) % 360 };
  };
  G.dibujar = function (cv) {
    const c = cv.getContext('2d'), w = cv.width, r = w / 2 - 4;
    c.clearRect(0, 0, w, w);
    c.save(); c.translate(w / 2, w / 2);
    c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill();
    c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 1.5;
    for (const k of [0.33, 0.66, 1]) { c.beginPath(); c.arc(0, 0, r * k, 0, 7); c.stroke(); }
    const giro = G.rumbo == null ? 0 : -G.rumbo * Math.PI / 180;
    c.rotate(giro);
    c.fillStyle = '#ff5a4e'; c.font = `bold ${Math.round(w * 0.11)}px Rubik, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText('N', 0, -r + w * 0.08);
    let txt = 'Buscando GPS…';
    const vivos = G.yo ? Object.values(G.otros).filter(o => Date.now() - o.t < 12000).map(o => ({ o, m: G.medir(G.yo, o) })) : [];
    if (vivos.length) {
      // la escala del radar se ajusta al jugador más lejano; rojo = enemigo, celeste = compañero
      const lejos = Math.max(...vivos.map(v => v.m.dist));
      const esc = lejos < 25 ? 25 : lejos < 60 ? 60 : lejos < 150 ? 150 : 400;
      for (const { o, m } of vivos) {
        const a = m.rumbo * Math.PI / 180, k = Math.min(1, m.dist / esc) * (r - 8);
        c.fillStyle = o.amigo ? '#22d3ee' : '#ff3b30'; c.beginPath(); c.arc(Math.sin(a) * k, -Math.cos(a) * k, w * (o.amigo ? 0.04 : 0.05), 0, 7); c.fill();
      }
      const cerca = vivos.filter(v => !v.o.amigo).sort((p, q) => p.m.dist - q.m.dist)[0];
      txt = cerca ? `Rival a ${Math.round(cerca.m.dist)} m` : 'Rivales sin señal';
    } else if (G.yo) txt = 'Esperando al rival';
    c.restore();
    c.fillStyle = '#fff'; c.beginPath(); c.moveTo(w / 2, w / 2 - 7); c.lineTo(w / 2 + 5, w / 2 + 5); c.lineTo(w / 2 - 5, w / 2 + 5); c.fill();
    return { txt, acc: G.yo ? Math.round(G.yo.acc) : null };
  };
})();
