// Sonidos hechos con Web Audio (no hay archivos de audio que bajar).
(function () {
  'use strict';
  let ctx = null, master = null, ruido = null;
  const A = window.AUDIO = { activo: true };
  A.iniciar = function () {
    if (ctx) { if (ctx.state === 'suspended') ctx.resume(); return; }
    const C = window.AudioContext || window.webkitAudioContext;
    if (!C) return;
    ctx = new C(); master = ctx.createGain(); master.gain.value = 0.7; master.connect(ctx.destination);
    ruido = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
    const d = ruido.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  };
  function listo() { return A.activo && ctx && ctx.state === 'running'; }
  function golpe(dur, f0, f1, q, vol, tipo, retardo) {
    const t = ctx.currentTime + (retardo || 0);
    const s = ctx.createBufferSource(); s.buffer = ruido;
    const fl = ctx.createBiquadFilter(); fl.type = tipo || 'lowpass'; fl.Q.value = q || 1;
    fl.frequency.setValueAtTime(f0, t); fl.frequency.exponentialRampToValueAtTime(Math.max(40, f1), t + dur);
    const g = ctx.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
    s.connect(fl); fl.connect(g); g.connect(master); s.start(t, Math.random() * 0.5); s.stop(t + dur + 0.02);
  }
  function tono(f, dur, vol, tipo, retardo, f2) {
    const t = ctx.currentTime + (retardo || 0);
    const o = ctx.createOscillator(); o.type = tipo || 'sine'; o.frequency.setValueAtTime(f, t);
    if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
    const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(master); o.start(t); o.stop(t + dur + 0.02);
  }
  const DISPAROS = {
    pistola: () => { golpe(0.18, 3500, 300, 0.8, 0.9); tono(160, 0.1, 0.5, 'triangle', 0, 60); },
    escopeta: () => { golpe(0.45, 2500, 120, 0.7, 1.2); tono(90, 0.25, 0.7, 'triangle', 0, 40); golpe(0.12, 900, 400, 2, 0.4, 'bandpass', 0.38); golpe(0.1, 1400, 600, 2, 0.4, 'bandpass', 0.5); },
    subfusil: () => { golpe(0.09, 4200, 600, 0.9, 0.6); tono(200, 0.06, 0.3, 'square', 0, 90); },
    rifle: () => { golpe(0.16, 5000, 400, 0.9, 0.8); tono(140, 0.1, 0.45, 'triangle', 0, 55); },
    francotirador: () => { golpe(0.7, 4500, 90, 0.6, 1.3); tono(70, 0.4, 0.8, 'triangle', 0, 30); golpe(0.5, 600, 100, 0.5, 0.3, 'lowpass', 0.15); },
  };
  A.disparo = function (arma, lejos) {
    if (!listo()) return;
    const prev = master.gain.value;
    if (lejos) master.gain.value = prev * 0.35;
    (DISPAROS[arma] || DISPAROS.pistola)();
    if (lejos) master.gain.value = prev;
  };
  A.vacio = () => { if (listo()) tono(1800, 0.04, 0.2, 'square'); };
  A.recarga = (dur) => { if (!listo()) return; golpe(0.06, 2000, 1500, 3, 0.4, 'bandpass'); golpe(0.07, 2600, 1800, 3, 0.5, 'bandpass', dur * 0.75); tono(900, 0.05, 0.15, 'square', dur * 0.78); };
  A.cambio = () => { if (listo()) golpe(0.08, 3000, 1600, 4, 0.35, 'bandpass'); };
  A.acierto = (cabeza) => { if (!listo()) return; tono(cabeza ? 1700 : 1150, 0.08, 0.35, 'square'); if (cabeza) tono(2300, 0.12, 0.3, 'sine', 0.05); };
  A.dolor = () => { if (listo()) { tono(220, 0.18, 0.4, 'sawtooth', 0, 90); golpe(0.15, 800, 200, 1, 0.5); } };
  A.cura = () => { if (listo()) [523, 659, 784, 1046].forEach((f, i) => tono(f, 0.18, 0.25, 'sine', i * 0.08)); };
  A.bip = (alto) => { if (listo()) tono(alto ? 1320 : 660, alto ? 0.35 : 0.12, 0.35, 'square'); };
  A.gana = () => { if (listo()) [523, 659, 784, 1046, 1318].forEach((f, i) => tono(f, 0.25, 0.3, 'triangle', i * 0.11)); };
  A.pierde = () => { if (listo()) [392, 330, 262, 196].forEach((f, i) => tono(f, 0.3, 0.3, 'triangle', i * 0.15)); };
  A.toque = () => { if (listo()) tono(880, 0.04, 0.12, 'sine'); };
})();
