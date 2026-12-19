'use strict';
// Duelo en la Chacra: sonido sintetizado con Web Audio (sin archivos). Disparos distintos por arma
// con eco de campo, recargas, bombeo, cerrojo, impactos, pasos según el suelo, explosión,
// latido con poca vida y ambiente de atardecer (viento, pájaros y grillos).

const SFX = {
  ctx: null, master: null, vol: 0.8, on: true, last: {},
  init() {
    if (this.ctx) { if (this.ctx.state === 'suspended') this.ctx.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    const c = this.ctx = new AC();
    this.master = c.createGain();
    const comp = c.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 6; comp.attack.value = 0.002;
    this.master.connect(comp); comp.connect(c.destination);
    const len = c.sampleRate * 2, buf = c.createBuffer(1, len, c.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
    this.noise = buf;
    // eco de campo abierto (rebote en las casas y los cerros)
    const il = c.sampleRate * 2.2, ir = c.createBuffer(2, il, c.sampleRate);
    for (let ch = 0; ch < 2; ch++) { const x = ir.getChannelData(ch); for (let i = 0; i < il; i++) { const t = i / il; x[i] = (Math.random() * 2 - 1) * Math.pow(1 - t, 4) * (t < 0.02 ? 0.2 : 1) * ((i > c.sampleRate * 0.18 && i < c.sampleRate * 0.21) ? 3 : 1); } }
    this.verb = c.createConvolver(); this.verb.buffer = ir;
    this.verbIn = c.createGain(); this.verbIn.gain.value = 0.35;
    this.verbIn.connect(this.verb); this.verb.connect(this.master);
    this.wind = this.loop(0.35, 'lowpass', 380, 0.6);
    this.crick = this.loop(1, 'bandpass', 4600, 25);
    this.setVol();
  },
  setVol() { if (this.master) this.master.gain.value = this.on ? this.vol : 0; },
  loop(rate, type, freq, q) {
    const c = this.ctx, src = c.createBufferSource(); src.buffer = this.noise; src.loop = true; src.playbackRate.value = rate;
    const f = c.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = q;
    const g = c.createGain(); g.gain.value = 0;
    src.connect(f); f.connect(g); g.connect(this.master); src.start(0, Math.random());
    return { g, f };
  },
  ambience(on) {
    if (!this.ctx) return;
    const t = this.ctx.currentTime;
    this.wind.g.gain.setTargetAtTime(on ? 0.05 : 0, t, 0.8);
    this.crick.g.gain.setTargetAtTime(on ? 0.004 : 0, t, 0.8);
  },
  burst(dur, type, freq, q, vol, when = 0, dest, rate = 1, sweepTo, attack = 0.003) {
    const c = this.ctx, t = c.currentTime + when;
    const s = c.createBufferSource(); s.buffer = this.noise; s.playbackRate.value = rate;
    const f = c.createBiquadFilter(); f.type = type; f.frequency.setValueAtTime(freq, t); f.Q.value = q;
    if (sweepTo) f.frequency.exponentialRampToValueAtTime(sweepTo, t + dur);
    const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + attack); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f); f.connect(g); g.connect(dest || this.master); s.start(t, Math.random()); s.stop(t + dur + 0.05);
    return g;
  },
  tone(freq, dur, type = 'sine', vol = 0.2, when = 0, to, dest) {
    const c = this.ctx, t = c.currentTime + when;
    const o = c.createOscillator(); o.type = type; o.frequency.setValueAtTime(freq, t);
    if (to) o.frequency.exponentialRampToValueAtTime(to, t + dur);
    const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.006); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(dest || this.master); o.start(t); o.stop(t + dur + 0.05);
  },
  // volumen según la distancia al jugador
  dist(p) { if (!p || typeof P === 'undefined') return 1; const d = Math.hypot(p.x - P.pos.x, p.y - P.pos.y - 1.6, p.z - P.pos.z); return clamp(1.4 / (1 + d * 0.12), 0.05, 1); },
  click(when = 0, f = 2500, v = 0.25, dur = 0.03) { this.burst(dur, 'bandpass', f, 3, v, when); },
  play(name, arg, pos) {
    if (!this.ctx || !this.on) return;
    const now = performance.now();
    if (name === 'impact' || name === 'ping' || name === 'step') { if (now - (this.last[name] || 0) < 30) return; this.last[name] = now; }
    const v = this.dist(pos);
    const s = this, wet = this.verbIn;
    switch (name) {
      case 'shot': {
        const k = { pistola: [0.22, 1800, 0.9, 160], rifle: [0.2, 2200, 0.85, 130], escopeta: [0.45, 900, 1, 90], francotirador: [0.6, 1400, 1, 70] }[arg];
        s.burst(k[0], 'lowpass', k[1] * 3, 0.7, k[2] * 0.9, 0, null, 1, k[1] * 0.4, 0.001);
        s.burst(k[0] * 0.5, 'highpass', 2600, 0.8, k[2] * 0.5, 0, null, 1.5, null, 0.001);
        s.tone(k[3], k[0] * 1.2, 'sine', k[2] * 0.9, 0, 35);
        s.burst(k[0] * 2.5, 'lowpass', k[1], 0.6, k[2] * 0.6, 0.002, wet);
        if (arg === 'francotirador') s.burst(1.6, 'lowpass', 500, 0.5, 0.4, 0.12, wet);
        break;
      }
      case 'dry': s.click(0, 3200, 0.3); s.click(0.04, 1800, 0.15); break;
      case 'magOut': s.click(0.05, 1600, 0.3); s.burst(0.08, 'bandpass', 900, 2, 0.2, 0.08); break;
      case 'magIn': s.burst(0.06, 'bandpass', 1200, 2, 0.35); s.click(0.05, 2600, 0.35); if (arg !== 'escopeta') { s.click(0.25, 2000, 0.4); s.burst(0.05, 'highpass', 3000, 1, 0.25, 0.27); } break;
      case 'shellIn0': s.click(0, 1400, 0.2); break;
      case 'shellIn': s.burst(0.05, 'bandpass', 1500, 3, 0.3); s.click(0.03, 2400, 0.2); break;
      case 'pump': s.burst(0.08, 'bandpass', 1100, 3, 0.4); s.burst(0.07, 'bandpass', 1600, 3, 0.45, 0.13); break;
      case 'bolt': s.click(0, 2000, 0.35); s.burst(0.09, 'bandpass', 1300, 3, 0.35, 0.08); s.burst(0.08, 'bandpass', 1700, 3, 0.35, 0.22); s.click(0.32, 2600, 0.35); break;
      case 'switch': s.burst(0.1, 'bandpass', 800, 1.5, 0.15); s.click(0.12, 2200, 0.2); break;
      case 'impact': {
        const f = { madera: 900, yeso: 1400, metal: 3000, paja: 600, piedra: 1800, teja: 1600 }[arg] || 700;
        s.burst(0.07, 'bandpass', f, 1.4, 0.3 * v); break;
      }
      case 'ping': s.tone(2600 + Math.random() * 1600, 0.25, 'triangle', 0.08 * v, 0, 1800); s.burst(0.05, 'highpass', 3000, 1, 0.2 * v); break;
      case 'hitTarget': s.burst(0.06, 'bandpass', 700, 2, 0.35); s.tone(1300, 0.06, 'square', 0.04, 0.01); break;
      case 'headshot': s.tone(1800, 0.12, 'triangle', 0.18); s.tone(2700, 0.15, 'triangle', 0.1, 0.03); s.burst(0.06, 'bandpass', 700, 2, 0.3); break;
      case 'targetDown': s.burst(0.25, 'lowpass', 400, 1, 0.5, 0.05); s.burst(0.12, 'bandpass', 900, 2, 0.3, 0.2); break;
      case 'targetUp': s.burst(0.15, 'bandpass', 600, 2, 0.25 * v); break;
      case 'explosion': {
        const vv = Math.max(0.25, v);
        s.burst(1.4, 'lowpass', 900, 0.6, 1 * vv, 0, null, 0.6, 80, 0.002); s.tone(70, 0.9, 'sine', 0.9 * vv, 0, 25);
        s.burst(0.3, 'highpass', 1500, 0.7, 0.5 * vv); s.burst(2.6, 'lowpass', 400, 0.5, 0.7 * vv, 0.02, wet);
        for (let i = 0; i < 6; i++) s.burst(0.05, 'bandpass', 1500 + Math.random() * 2000, 2, 0.12 * vv, 0.3 + Math.random() * 0.8);
        break;
      }
      case 'step': {
        const k = { madera: [500, 0.18, 4], tierra: [900, 0.12, 1.2], surco: [700, 0.12, 1], pasto: [2200, 0.07, 0.8], metal: [1500, 0.16, 6], paja: [1800, 0.1, 0.7] }[arg] || [900, 0.12, 1.2];
        s.burst(0.07, 'bandpass', k[0] * (0.85 + Math.random() * 0.3), k[2], k[1]); break;
      }
      case 'land': s.burst(0.12, 'lowpass', 500, 1, 0.35); break;
      case 'jump': s.burst(0.06, 'bandpass', 900, 1, 0.08); break;
      case 'hurt': s.burst(0.15, 'lowpass', 600, 1, 0.4); s.tone(180, 0.2, 'sawtooth', 0.06, 0, 120); break;
      case 'heal': s.tone(520, 0.15, 'sine', 0.12); s.tone(780, 0.2, 'sine', 0.1, 0.1); break;
      case 'bandage': s.burst(0.5, 'bandpass', 2500, 2, 0.08); s.burst(0.5, 'bandpass', 2100, 2, 0.06, 0.5); break;
      case 'pickupGun': s.burst(0.08, 'bandpass', 1000, 2, 0.3); s.click(0.1, 2400, 0.4); s.click(0.18, 1800, 0.3); break;
      case 'pickupAmmo': s.burst(0.1, 'bandpass', 1400, 3, 0.3); s.burst(0.08, 'bandpass', 1800, 4, 0.25, 0.07); break;
      case 'pickupMed': s.burst(0.15, 'bandpass', 2000, 1.5, 0.15); s.tone(660, 0.12, 'sine', 0.08, 0.05); break;
      case 'heart': s.tone(60, 0.12, 'sine', 0.35); s.tone(55, 0.12, 'sine', 0.28, 0.16); break;
      case 'ui': s.click(0, 1800, 0.15, 0.02); break;
      case 'bird': { const f = 2400 + Math.random() * 1800; for (let i = 0; i < 3; i++) s.tone(f + i * 120, 0.08, 'sine', 0.025, i * 0.11, f * 1.3); break; }
    }
  },
};
