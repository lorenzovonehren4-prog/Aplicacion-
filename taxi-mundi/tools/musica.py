# Música de la radio: composiciones propias tocadas con instrumentos muestreados (FluidR3_GM, licencia MIT).
#   python musica.py <carpeta> [emisora,...]      necesita fluidsynth, fluid-soundfont-gm, mido y numpy
# Cada pista se toca dos veces y se guarda la segunda vuelta: así la cola de la reverberación ya está dentro y el lazo no se nota.
import sys, os, subprocess, tempfile, random, numpy as np, mido
SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; SR = 44100
NOM = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
def nota(s):
    k = NOM[s[0]]; i = 1
    while s[i] in '#b': k += 1 if s[i] == '#' else -1; i += 1
    return k + 12 * (int(s[i:]) + 1)
def mel(txt, u=.5, v=90):
    """'a4 . c5:2 -' → notas de u tiempos; ':k' alarga, '.' silencio, '!' acento"""
    t = 0; R = []
    for p in txt.replace('|', ' ').split():
        ac = p.endswith('!'); p = p.rstrip('!'); a, _, d = p.partition(':'); d = float(d or 1) * u
        if a != '.': R += [(t, d, nota(x), v + (16 if ac else 0)) for x in a.split('+')]
        t += d
    return R
AC = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'm7': [0, 3, 7, 10], 'M7': [0, 4, 7, 11], 'm9': [0, 3, 7, 10, 14], 'M9': [0, 4, 7, 11, 14], '13': [0, 4, 10, 14, 21], '5': [0, 7, 12], 'o': [0, 3, 6, 9]}
def ac(s, o=3):
    r = s[:2] if len(s) > 1 and s[1] in '#b' else s[:1]; b = nota(r.lower() + str(o)); return [b + x for x in AC[s[len(r):]]]
class Cancion:
    def __init__(s, bpm, tiempos, sem=1): s.bpm = bpm; s.T = tiempos; s.p = []; s.az = random.Random(sem)
    def pista(s, prog, notas, banco=0, vol=1., pan=0., hum=.012, sw=0., rev=.3, bat=False, cho=.0, f=None, lega=.95): s.p.append(dict(prog=prog, notas=notas, banco=banco, vol=vol, pan=pan, hum=hum, sw=sw, rev=rev, bat=bat, cho=cho, f=f, lega=lega)); return s
    def toca(s, q):
        M = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); M.tracks.append(tr); ch = 9 if q['bat'] else 0; tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(s.bpm)))
        if not q['bat']: tr.append(mido.Message('control_change', channel=ch, control=0, value=q['banco'])); 
        tr += [mido.Message('program_change', channel=ch, program=q['prog']), mido.Message('control_change', channel=ch, control=91, value=int(q['rev'] * 127)), mido.Message('control_change', channel=ch, control=93, value=int(q['cho'] * 127))]
        E = []; hu = q['hum'] * s.bpm / 60; base = []
        for t, d, k, v in q['notas']:
            if q['sw'] and abs(t % .5 - .25) < .01: t += q['sw'] * .25 * .5
            elif q['sw'] < 0 and abs(t % 1 - .5) < .01: t += -q['sw'] * .5 * .33
            base.append((max(0, t + s.az.gauss(0, hu * .5)), d * q['lega'], k, max(1, min(127, int(v + s.az.gauss(0, 5))))))
        for w in range(2):
            for t, d, k, v in base: E += [((t + w * s.T) * 480, 1, k, v), ((t + d + w * s.T) * 480 - 2, 0, k, 0)]
        E.sort(key=lambda e: (e[0], e[1])); u = 0
        for t, on, k, v in E: t = max(0, int(t)); tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=k, velocity=v, time=max(0, t - u))); u = max(u, t)
        tr.append(mido.MetaMessage('end_of_track', time=960))
        with tempfile.TemporaryDirectory() as D:
            M.save(D + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.5', '-r', str(SR), '-o', 'synth.midi-bank-select=gs', '-o', 'synth.reverb.room-size=0.55', '-o', 'synth.reverb.level=0.7', '-T', 'raw', '-O', 'float', '-F', D + '/a.raw', SF, D + '/a.mid'], check=True, capture_output=True)
            x = np.fromfile(D + '/a.raw', np.float32).reshape(-1, 2)
        L = round(s.T * 60 / s.bpm * SR); x = np.pad(x, ((0, max(0, 2 * L - len(x))), (0, 0)))[L:2 * L]
        if q['f']: x = q['f'](x)
        x = x * q['vol']; p = q['pan']; x[:, 0] *= min(1, 1 - p); x[:, 1] *= min(1, 1 + p); return x
    def mezcla(s, final=None):
        from concurrent.futures import ThreadPoolExecutor
        x = sum(ThreadPoolExecutor(4).map(s.toca, s.p)); return final(x) if final else x
def filtro(x, lo=None, hi=None, q=2):
    F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)[:, None]
    if hi: F *= 1 / np.sqrt(1 + (f / hi) ** (2 * q))
    if lo: F *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** (2 * q))
    return np.fft.irfft(F, len(x), axis=0).astype(np.float32)
def eco(seg, g=.35, k=4):
    def f(x):
        y = x.copy(); d = int(seg * SR)
        for i in range(1, k + 1): z = np.roll(x, d * i, 0) * g ** i; y += z[:, ::-1] if i % 2 else z
        return y
    return f
def bombeo(bpm, h=.55, d=.28):
    def f(x): t = np.arange(len(x)) / SR * bpm / 60 % 1 * 60 / bpm; return x * (1 - h * np.exp(-t / d * 3.2))[:, None]
    return f
def satura(k): return lambda x: np.tanh(x * k) / np.tanh(k) * .8
def junta(*F):
    def f(x):
        for g in F: x = g(x)
        return x
    return f
# batería GM
BO, CA, PA, HC, HA, RI, CR, AR, PL = 36, 38, 39, 42, 46, 51, 49, 37, 54
def bat(pat, comp, tcomp=4, paso=.25):
    R = []
    for b in comp:
        for k, s, v in pat: R += [(b * tcomp + i * paso, .2, k, v + (12 if c == 'X' else 0) - (28 if c == 'o' else 0)) for i, c in enumerate(s.replace(' ', '')) if c in 'xXo']
    return R
def arp(acs, pat, tcomp=4, paso=.25, o=4, v=80, d=None):
    R = []
    for b, a in enumerate(acs):
        N = ac(a, o); N = N[:3] + [x + 12 for x in N[:3]]; m = round(tcomp / paso)
        for i in range(m): k = pat[i % len(pat)]; R += [] if k is None else [(b * tcomp + i * paso, d or paso * .9, N[k], v + (10 if i % 4 == 0 else 0))]
    return R
def coros(acs, tcomp=4, o=3, v=70, golpes=((0, None),), inv=None):
    R = []
    for b, a in enumerate(acs):
        N = ac(a, o)
        if inv: N = sorted(((x - inv) % 12) + inv for x in N)
        for t, d in golpes: R += [(b * tcomp + t, d or tcomp, x, v) for x in N]
    return R
def raiz(acs, pat, tcomp=4, o=2, v=95):
    R = []
    for b, a in enumerate(acs):
        r = ac(a, o)[0]
        for t, d, k in pat: R.append((b * tcomp + t, d, r + k, v))
    return R
def mueve(N, t): return [(a + t, d, k, v) for a, d, k, v in N]

def miami():
    A = ['Am', 'F', 'C', 'G'] ; B = ['F', 'G', 'Am', 'C', 'F', 'G', 'Am', 'Am']; P = A * 4 + B; C = Cancion(106, 96, 3); bb = bombeo(106, .6)
    C.pista(0, bat([(BO, 'X...x...x...x...'.replace('x', 'X'), 112)], range(24)), bat=True, vol=.9, rev=.05)
    C.pista(24, bat([(CA, '....X.......X...', 112), (PA, '....x.......x...', 84)], range(4, 24)) + bat([(CA, '............XxxX', 95)], [7, 15, 23]), bat=True, vol=.85, rev=.75)
    C.pista(25, bat([(HC, '..x...x...x...x.', 86), (HC, 'o.o.o.o.o.o.o.o.', 72)], range(8, 24)) + bat([(HA, '..x...x...x...x.', 66)], range(16, 24)) + bat([(CR, 'x...............', 88)], [8, 16]), bat=True, vol=.5, rev=.2, pan=.12)
    C.pista(38, raiz(P, [(i * .5, .42, 12 if i % 2 else 0) for i in range(8)], o=1, v=104), vol=1.05, rev=.02, f=bb)
    C.pista(89, coros(P, o=3, v=78, inv=55), vol=.75, rev=.6, cho=.6, f=bb)
    C.pista(50, coros(P[8:], o=4, v=62, inv=60), vol=.5, rev=.6, cho=.5, f=junta(lambda x: np.roll(x, 0, 0), bb)) if False else C.pista(50, mueve(coros(P[8:], o=4, v=62, inv=60), 32), vol=.5, rev=.6, cho=.5, f=bb)
    C.pista(90, arp(P, [0, 2, 3, 4, 2, 3, 5, 3], v=74, o=4), vol=.42, rev=.35, cho=.5, pan=-.25, f=junta(eco(60 / 106 * .75, .4), bb))
    L1 = mel('e5:3 d5:3 c5:2 | a4:6 . . | g4:3 a4:3 c5:2 | d5:6 b4:2 | e5:3 d5:3 c5:2 | c5:2 a4:4 a4:2 | g5:3 e5:3 c5:2 | d5:8', .5, 98)
    L2 = mel('a5:3 g5:3 f5:2 | g5:3 f5:3 d5:2 | e5:4 c5:2 d5:2 | e5:6 g5:2 | a5:3 c6:3 a5:2 | b5:3 g5:3 d5:2 | c5:2 d5:2 e5:4 | a4:6 . .', .5, 102)
    C.pista(81, mueve(L1, 32) + mueve(L2, 64), vol=.5, rev=.5, cho=.4, lega=1, f=junta(lambda x: filtro(x, 200, 5200), eco(60 / 106 * .75, .38)))
    C.pista(80, mueve(mel('. . e4:2 a4:2 b4:2 | c5:4 a4:4 | . . e4:2 g4:2 a4:2 | b4:4 d5:4', .5, 74), 16), vol=.3, rev=.6, f=eco(60 / 106 * .75, .5))
    return C.mezcla(lambda x: np.tanh(x * 1.5))

def paris():
    A = 'Am Am E7 E7 E7 E7 Am Am Dm Dm Am Am B7 B7 E7 E7'.split(); A2 = 'Am Am E7 E7 E7 E7 Am Am Dm Dm Am Am E7 E7 Am Am'.split(); B = 'C C G7 G7 G7 G7 C C F F C A7 Dm G7 C E7'.split(); P = A + A2 + B; C = Cancion(176, 144, 5)
    m1 = mel('e5 a5 g#5 a5 b5 a5 | c6:3 b5 a5:2 | b5 e5 d#5 e5 g#5 b5 | d6:3 c6 b5:2 | g#5 b5 a5 g#5 f5 e5 | d5 e5 f5 g#5 b5 d6 | c6 b5 a5 g#5 a5 b5 | c6:2 e5:2 a5:2 | f5 a5 d6 c#6 d6 e6 | f6:3 e6 d6:2 | e6 d6 c6 b5 c6 a5 | e5:4 a5:2 | d#6 b5 a5 f#5 a5 b5 | d#6:3 c6 b5:2 | e5 f#5 g#5 a5 b5 c6 | d6 c6 b5 a5 g#5 f5', .5, 92)
    m2 = mel('e5 a5 g#5 a5 b5 a5 | c6:3 b5 a5:2 | b5 e5 d#5 e5 g#5 b5 | d6:3 c6 b5:2 | g#5 b5 a5 g#5 f5 e5 | d5 e5 f5 g#5 b5 d6 | c6 b5 a5 g#5 a5 b5 | c6:2 e5:2 a5:2 | f5 a5 d6 c#6 d6 e6 | f6:3 e6 d6:2 | e6 d6 c6 b5 c6 d6 | e6:4 c6:2 | b5 d6 c6 b5 a5 g#5 | e5 f5 g#5 b5 d6 c6 | a5 e5 c5 e5 a5 b5 | a5:4 g5:2', .5, 94)
    m3 = mel('g5:4 e5:2 | c6:5 b5 | a5 b5 a5 g5 f5 d5 | b4:4 d5:2 | f5:4 d5:2 | b5:5 a5 | g5 a5 g5 f5 e5 d5 | e5:4 g5:2 | a5:4 c6:2 | f6:5 e6 | e6 d6 c6 b5 c6 e6 | c#6:4 a5:2 | d6 e6 d6 c6 b5 a5 | g5 a5 b5 c6 d6 e6 | c6:4 g5:2 | b5 g#5 e5 d5 c5 b4', .5, 90)
    M = m1 + mueve(m2, 48) + mueve(m3, 96)
    C.pista(21, M, vol=.72, rev=.35, cho=.25, lega=.93, pan=.06); C.pista(21, [(t, d, k - 12, v - 22) for t, d, k, v in M if t >= 96], vol=.4, rev=.35, pan=-.1, banco=8)
    C.pista(23, coros(P, 3, 3, 52, ((1, .45), (2, .4)), inv=57), vol=.55, rev=.3, pan=-.3)
    C.pista(26, coros(P, 3, 3, 70, ((1, .3), (2, .28)), inv=52), vol=.5, rev=.2, pan=.35)
    C.pista(32, [x for b, a in enumerate(P) for x in [(b * 3, .9, ac(a, 2)[0 if b % 2 == 0 else 2] - (12 if ac(a, 2)[0] > 45 or b % 2 else 0), 96)]], vol=1.1, rev=.12)
    C.pista(40, bat([(CA, '..x.x.', 50), (BO, 'x.....', 62)], range(48), 3, .5), bat=True, vol=.5, rev=.2)
    return C.mezcla(lambda x: np.tanh(x * 1.35))

def roma():
    # serenata de mandolina: melodía en trémolo, guitarra, contrabajo y acordeón suave
    A = 'Am Am Dm Dm E7 E7 Am Am'.split(); B = 'C C G7 G7 Dm Am E7 Am'.split(); P = A + B + A[:6] + ['Am', 'E7']; P = P + A + B; C = Cancion(126, len(P) * 3, 7)
    a = mel('e5:2 a5:2 b5:2 | c6:4 b5 a5 | a5:3 f5 d5:2 | f5:6 | e5:2 g#5:2 b5:2 | d6:3 c6 b5:2 | c6:2 b5:1 a5:1 e5:2 | a5:6', .5, 98)
    b = mel('g5:2 c6:2 e6:2 | e6:3 d6 c6:2 | b5:2 d6:2 f6:2 | f6:3 e6 d6:2 | f6:2 e6:2 d6:2 | e6:2 c6:2 a5:2 | b5 c6 b5 a5 g#5 b5 | a5:6', .5, 100)
    M = a + mueve(b, 24) + mueve(a, 48) + mueve(a, 72) + mueve(b, 96)
    def trem(N, p=.125, q=12):
        R = []
        for t, d, k, v in N:
            if d > .6:
                m = int(round(d / p))
                for i in range(m): u = i / m; R.append((t + i * p, p * 1.3, k, v - q * (i % 2) - 14 + 16 * np.sin(np.pi * min(1, u * 1.15))))
            else: R.append((t, d * 1.3, k, v))
        return R
    C.pista(25, trem(M), banco=16, vol=1.15, rev=.5, pan=.1, hum=.007, f=lambda x: filtro(x, 160, 7500)); C.pista(25, trem([(t, d, k - (3 if k % 12 in (0, 7) else 4), v - 14) for t, d, k, v in M if t >= 24]), banco=16, vol=.6, rev=.5, pan=-.4, hum=.01, f=lambda x: filtro(x, 160, 7000))
    C.pista(24, arp(P, [0, 1, 2, 3, 2, 1], 3, .5, 3, 78, 1.1), vol=.95, rev=.35, pan=-.2, hum=.01); C.pista(24, coros(P, 3, 3, 58, ((1, .8), (2, .8)), inv=55), vol=.5, rev=.35, pan=.35, hum=.012)
    C.pista(32, [(i * 3, 2.5, ac(q, 2)[0] - (12 if ac(q, 2)[0] > 47 else 0), 88) for i, q in enumerate(P)], vol=1., rev=.2)
    C.pista(21, coros(P, 3, 4, 46, ((0, 2.9),), inv=57), banco=8, vol=.3, rev=.5, pan=.3); C.pista(21, [(t, d, k - 12, v - 24) for t, d, k, v in M if 72 <= t], banco=8, vol=.4, rev=.5, pan=.25, lega=1)
    C.pista(48, coros(P, 3, 3, 44, ((0, 3),), inv=52), vol=.3, rev=.6)
    return C.mezcla(lambda x: np.tanh(x * 1.2))

def andes():
    P = 'Am Am C C G G Am Am C C G G Em Em Am Am'.split() * 2 + 'F F C C G G Am Am F F C C Em Em Am Am'.split(); C = Cancion(84, 96, 9)
    a = mel('e5:1.5 g5:.5 a5:1 g5:1 | a5:2 c6:2 | c6:1.5 a5:.5 g5:1 a5:1 | g5:1 e5:3 | d5:1.5 e5:.5 g5:1 e5:1 | d5:2 b4:2 | c5:1 d5:1 e5:1 d5:1 | a4:4', .5, 100)
    b = mel('g5:1.5 a5:.5 c6:1 d6:1 | e6:2 c6:2 | d6:1.5 c6:.5 a5:1 g5:1 | d6:1 b5:3 | b5:1.5 a5:.5 g5:1 e5:1 | g5:2 e5:2 | a5:1 g5:1 e5:1 g5:1 | a5:4', .5, 102)
    c = mel('a5:3 c6:1 | c6:1 a5:1 f5:2 | g5:3 a5:1 | g5:1 e5:3 | d5:1 e5:1 g5:1 b5:1 | d6:2 b5:2 | c6:1 b5:1 a5:1 g5:1 | a5:4 | c6:3 d6:1 | c6:1 a5:3 | g5:3 e5:1 | c5:1 d5:1 e5:2 | g5:1.5 e5:.5 d5:1 b4:1 | d5:2 e5:2 | c5:1 b4:1 a4:1 g4:1 | a4:4', .5, 100)
    def dur(N): return N
    M = a + mueve(b, 16) + mueve(a, 32) + mueve(b, 48) + mueve(c, 64)
    soplo = np.random.default_rng(3)
    def aire(x):
        e = np.abs(x).mean(1); k = int(.012 * SR); e = np.convolve(e, np.ones(k) / k, 'same')[:, None]; r = filtro(soplo.standard_normal(x.shape).astype(np.float32), 1800, 6500); return eco(.36, .24, 3)(filtro(x, 180, 5200) + r * e * .5)
    C.pista(75, M, vol=.85, rev=.7, lega=1.0, hum=.02, f=aire); C.pista(75, [(t, d, k - 5 if k % 12 in (0, 7, 2) else k - 4, v - 20) for t, d, k, v in M if t >= 48], vol=.4, rev=.6, pan=-.35)
    C.pista(77, [(t, d, k - 12, v - 14) for t, d, k, v in M if 32 <= t < 96], vol=.3, rev=.6, pan=.35)
    ch = []
    for i, q in enumerate(P):
        N = sorted(((x - 64) % 12) + 64 for x in ac(q, 4))
        N = N + [N[0] + 12]
        for t, v, arr in ((0, 88, 0), (.5, 62, 0), (.75, 74, 1), (1, 86, 0), (1.5, 62, 0), (1.75, 74, 1)): ch += [(i * 2 + t + (j if not arr else 3 - j) * .018, .22, x, v) for j, x in enumerate(N)]
    C.pista(24, ch, banco=8, vol=.5, rev=.45, pan=.22, hum=.008, f=lambda x: filtro(x, 200, 6500)); C.pista(24, arp(P, [0, 2, 3, 4, 3, 2, 3, 1], 2, .25, 3, 74, .6), vol=.7, rev=.4, pan=-.3, hum=.01); C.pista(25, [(t, d, k - 12, v - 18) for t, d, k, v in ch if (t % 1) < .1], vol=.25, rev=.3, pan=-.3, hum=.006)
    C.pista(32, raiz(P, [(0, .9, 0), (1, .45, 7), (1.5, .45, 0)], 2, 2, 92), vol=.95, rev=.15)
    C.pista(116, [x for i in range(48) for x in [(i * 2, .6, 45, 100), (i * 2 + 1, .4, 45, 72), (i * 2 + 1.5, .3, 50, 60)]], vol=.6, rev=.4); C.pista(0, bat([(70, 'x.xxx.xx', 52)], range(48), 2, .25), bat=True, vol=.5, rev=.3, pan=-.25)
    return C.mezcla(lambda x: np.tanh(x * 1.35))

def pista():
    A = ['E5', 'E5', 'C5', 'D5']; B = ['C5', 'D5', 'E5', 'G5', 'C5', 'D5', 'E5', 'E5']; P = A * 4 + B + A * 2; C = Cancion(146, 128, 11); R = []
    for i, q in enumerate(P):
        N = ac(q, 2)
        for j, (t, d, v) in enumerate([(0, .45, 112), (.5, .2, 88), (.75, .2, 84), (1, .2, 92), (1.5, .2, 86), (1.75, .2, 84), (2, .45, 108), (2.5, .2, 86), (2.75, .2, 84), (3, .45, 104), (3.5, .42, 104)]) if not 16 <= i < 24 else enumerate([(0, 1.9, 112), (2, 1.4, 108), (3.5, .45, 104)]): R += [(i * 4 + t, d, x, v) for x in N]
    g = lambda x: filtro(np.tanh(filtro(x, 90) * 3.2) * .5, 80, 5600)
    C.pista(30, R, vol=.55, rev=.12, pan=-.75, f=g, hum=.006); C.pista(29, R, vol=.6, rev=.12, pan=.75, f=g, hum=.012)
    C.pista(34, raiz(P, [(i * .5, .45, 0) for i in range(8)], o=1, v=108), vol=1.1, rev=.02, f=satura(1.6))
    v = [i for i in range(32) if not 16 <= i < 24]; D = bat([(BO, 'X..xX.x.X..xX.x.', 114), (CA, '....X.......X...', 116), (HC, 'x.x.x.x.x.x.x.x.', 84)], v) + bat([(BO, 'X.....x.X.x.....', 114), (CA, '....X.......X...', 116), (RI, 'x.x.x.x.x.x.x.x.', 84)], range(16, 24)) + bat([(CR, 'X...............', 112)], [0, 8, 16, 20, 24]) + bat([(CA, '..........xxXXXX', 100), (45, '............x.x.', 100)], [15, 23, 31])
    C.pista(16, D, bat=True, vol=1., rev=.22, hum=.005)
    C.pista(81, arp(['Em', 'Em', 'C', 'D'] * 2, [0, 3, 2, 3, 4, 3, 2, 3], v=82, o=4), vol=.22, rev=.3, pan=.2) ; C.p[-1]['notas'] = mueve(C.p[-1]['notas'], 32) + mueve(C.p[-1]['notas'], 96)
    C.pista(87, mueve(mel('e5:3 g5:3 a5:2 | a5:2 f#5:2 d5:4 | b5:3 a5:3 g5:2 | d5:6 e5:2 | g5:3 a5:3 b5:2 | a5:2 f#5:2 a5:4 | b5:4 d6:4 | e6:8', .5, 104), 64), vol=.5, rev=.4, f=junta(satura(1.8), eco(60 / 146 * .75, .32)))
    return C.mezcla(lambda x: np.tanh(x * 1.5))

def casa():
    P = ['Dm9', 'G13', 'CM9', 'Am9', 'Dm9', 'G13', 'CM9', 'CM9', 'FM9', 'Em7', 'Dm9', 'CM9', 'FM9', 'Em7', 'Dm9', 'G13']; C = Cancion(80, 64, 13); az = random.Random(2)
    C.pista(4, coros(P, 4, 3, 64, ((0, 1.6), (2.5, 1.2)), inv=53), vol=.85, rev=.35, cho=.5, hum=.018, f=lambda x: filtro(x, 120, 3800))
    C.pista(35, [x for i, q in enumerate(P) for x in [(i * 4, 1.7, ac(q, 2)[0] - (12 if ac(q, 2)[0] > 45 else 0), 92), (i * 4 + 2.5, .9, ac(q, 2)[2] - 12, 76), (i * 4 + 3.5, .45, ac(q, 2)[0] - 2 if False else ac(q, 2)[2] - 12, 62)]], vol=1.1, rev=.06)
    C.pista(8, bat([(BO, 'X......xx.......', 96), (AR, '....x.......x...', 84), (HC, 'x.o.x.o.x.o.x.oo', 60)], range(16)), bat=True, vol=.75, rev=.25, sw=.32, f=lambda x: filtro(x, 40, 6500))
    M = mel('. . a4:1 c5:1 e5:3 d5:1 | b4:5 . a4:1 b4:1 | e5:3 d5:1 b4:2 g4:2 | c5:6 . . | . . f5:1 e5:1 d5:2 c5:2 | b4:3 a4:1 e5:4 | d5:2 b4:2 g4:4 | . :1 . . . . . . .'.replace('. :1', '.'), .5, 76) + mueve(mel('a5:3 g5:1 e5:2 c5:2 | b4:2 d5:2 g5:4 | f5:3 e5:1 c5:2 a4:2 | b4:6 . . | a5:2 c6:2 g5:2 e5:2 | d5:3 b4:1 g4:4 | a4:2 c5:2 f5:2 e5:2 | d5:6 . .', .5, 76), 32)
    C.pista(11, M, vol=.55, rev=.55, pan=.15, hum=.02, f=eco(60 / 80 * .75, .3, 3)); C.pista(26, [(t, d, k - 12, v - 12) for t, d, k, v in M if t >= 32], vol=.45, rev=.4, pan=-.25, hum=.02)
    def fin(x):
        r = np.random.default_rng(4); z = filtro(r.standard_normal((len(x), 1)).astype(np.float32), 900, 5000) * .0035; c = np.zeros((len(x), 1), np.float32); c[r.integers(0, len(x), 260)] = r.uniform(-.25, .25, (260, 1)); return np.tanh(filtro(x, 35, 9000) * 1.3) + z + filtro(c, 1500, 7000)
    return C.mezcla(fin)

def tokio():
    """city pop: piano eléctrico, bajo con slap, guitarra funk, cuerdas y saxo"""
    A = ['FM9', 'E7', 'Am9', 'C7']; B = ['FM7', 'G7', 'Em7', 'Am7', 'Dm7', 'G7', 'CM7', 'E7']; P = A * 4 + B; C = Cancion(112, 96, 21); E8 = 60 / 112 * .75
    C.pista(0, bat([(BO, 'X.....x.X.x.....', 108), (CA, '....X.......X...', 108), (PA, '....x.......x...', 74), (HC, 'x.oxx.oxx.oxx.ox', 74)], range(24)) + bat([(HA, '..............x.', 78)], range(1, 24, 2)) + bat([(CR, 'x...............', 92)], [0, 8, 16]) + bat([(CA, '..........x.xXXX', 92), (47, '........x.x.....', 92)], [7, 15, 23]), bat=True, vol=.95, rev=.25, hum=.006)
    C.pista(0, bat([(PL, '..x...x...x...x.', 62), (70, 'xoxoxoxoxoxoxoxo', 44)], range(4, 24)), bat=True, vol=.55, rev=.3, pan=.3, hum=.008)
    b = []
    for i, q in enumerate(P):
        r = ac(q, 1)[0]; r += 12 if r < 28 else 0
        for t, d, k, v in ((0, .7, 0, 112), (.75, .2, 12, 96), (1.5, .4, 0, 98), (2, .2, 12, 106), (2.25, .2, 0, 82), (2.75, .2, 10 if q.endswith('7') and 'M' not in q else 7, 92), (3, .4, 12, 104), (3.5, .4, 7, 92)): b.append((i * 4 + t, d, r + k, v))
    C.pista(36, b, vol=1.05, rev=.04, hum=.006, f=satura(1.3))
    C.pista(4, coros(P, 4, 3, 72, ((0, .9), (1.5, .45), (2.75, 1.1)), inv=55), vol=.8, rev=.35, cho=.7, pan=-.12, hum=.01)
    g = [(i * 4 + j * .25, .12 if j % 4 != 2 else .2, x + 12, 64 + 22 * (j % 4 == 2)) for i, q in enumerate(P) for j in (0, 2, 3, 6, 7, 10, 11, 14) for x in ac(q, 3)[1:4]]; C.pista(27, g, vol=.42, rev=.2, cho=.4, pan=.5, hum=.008, f=lambda x: filtro(x, 260, 6000))
    C.pista(48, mueve(coros(P[4:], 4, 4, 58, ((0, 3.9),), inv=62), 16), vol=.5, rev=.6, pan=.15)
    C.pista(61, [(w * 32 + t, d, x, v) for w in (0, 1, 2) for t, d, v in ((28, .25, 96), (28.75, .25, 92), (29.5, .6, 104)) for x in ac('C7' if w < 2 else 'E7', 4)[:3]], vol=.5, rev=.45, pan=-.35)
    M1 = mel('a4:1 c5:1 e5:3 d5:1 c5:2 | b4:3 g#4:1 b4:4 | c5:1 e5:1 g5:3 e5:1 c5:2 | bb4:2 c5:1 g4:5 | a4:1 c5:1 e5:2 g5:1 e5:1 d5:2 | e5:3 d5:1 b4:4 | c5:2 b4:1 a4:3 c5:2 | e5:2 d5:1 c5:5', .5, 92)
    M2 = mel('a5:3 g5:1 e5:2 c5:2 | b4:2 d5:2 g5:4 | g5:3 e5:1 d5:2 b4:2 | c5:6 a4:2 | f5:3 e5:1 d5:2 a4:2 | b4:2 d5:2 f5:2 g5:2 | e5:6 c5:2 | g#4:2 b4:2 e5:4', .5, 98)
    C.pista(65, mueve(M1, 32) + mueve(M2, 64), vol=.62, rev=.5, lega=.98, hum=.014, f=junta(lambda x: filtro(x, 180, 6500), eco(E8, .3)))
    C.pista(11, mueve([(t, d, k + 12, v - 18) for t, d, k, v in M1], 0) + mueve([(t, d, k, v - 26) for t, d, k, v in M2], 64), vol=.5, rev=.6, pan=.25, hum=.012, f=eco(E8, .34, 3))
    C.pista(88, arp(P, [0, 2, 4, 2, 3, 2, 5, 3], v=54, o=5), vol=.2, rev=.5, pan=-.45, f=eco(E8, .35))
    return C.mezcla(lambda x: np.tanh(x * 1.35))

def jingles():
    """avisos cortos: ganar, podio, subir de nivel, paso cumplido"""
    def corta(C, s): x = C.mezcla(); x = x[:int(s * SR)]; x[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))[:, None]; return x
    o = {}
    C = Cancion(150, 12, 1); M = mel('g4+c5+e5:1! g4+c5+e5:1 g4+c5+e5:1 c5+e5+g5:3! a4+d5+f5:2 | c5+e5+g5:2 b4+d5+g5:1 c5+e5+c6:5!', .333333 * 1, 112); C.pista(61, M, vol=.9, rev=.5).pista(56, [(t, d, k, v) for t, d, k, v in M if k >= 76], vol=.6, rev=.5).pista(0, [(0, .3, CR, 108), (1, .2, CA, 90), (1.33, .2, CA, 96), (1.66, .2, CA, 100), (3.67, .3, CR, 116), (3.67, .3, BO, 110)], bat=True, vol=.8, rev=.4).pista(47, [(0, .5, 43, 100), (3.67, 1, 48, 112)], vol=.8, rev=.4); o['gana'] = corta(C, 3.6)
    C = Cancion(132, 10, 1); C.pista(61, mel('g4+b4:1 a4+c5:1 b4+d5:1 c5+e5:5', .5, 96), vol=.8, rev=.5).pista(0, [(1.5, .3, CR, 84)], bat=True, vol=.6, rev=.4); o['podio'] = corta(C, 2.8)
    C = Cancion(120, 10, 1); C.pista(11, mel('c5 e5 g5 c6 e6 g6:4', .25, 96), vol=1.1, rev=.6).pista(8, mel('c6 e6 g6 c7 e7 g7:4', .25, 84), vol=.7, rev=.6).pista(48, [(0, 3.4, k, 74) for k in (60, 64, 67, 72)], vol=.7, rev=.6); o['nivel'] = corta(C, 2.6)
    C = Cancion(120, 10, 1); C.pista(11, mel('g5 c6 e6:4', .18, 92), vol=1.1, rev=.5).pista(9, mel('g6 c7 e7:4', .18, 62), vol=.5, rev=.5); o['bien'] = corta(C, 1.3)
    C = Cancion(120, 10, 1); C.pista(11, [(0, 2, 72, 100)], vol=1, rev=.35, hum=0); o['vibra'] = corta(C, 1.3)
    return o
TODAS = dict(miami=miami, paris=paris, roma=roma, andes=andes, pista=pista, tokio=tokio, casa=casa)
if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); L = sys.argv[2].split(',') if len(sys.argv) > 2 else [*TODAS, 'jingles']
    for k in L:
        if k == 'jingles':
            for a, x in jingles().items(): x = x / np.abs(x).max() * .9; x.astype(np.float32).tofile(f'{D}/{a}.raw'); print(a, round(len(x) / SR, 2))
            continue
        x = TODAS[k](); z = filtro(x, 60, None); r = np.sqrt((z ** 2).mean()); x = x * (.13 / r); p = np.abs(x).max(); x = np.where(np.abs(x) > .7, np.sign(x) * (.7 + .28 * np.tanh((np.abs(x) - .7) / .28)), x); x.astype(np.float32).tofile(f'{D}/{k}.raw'); print(k, 's', round(len(x) / SR, 3), 'rms .13 pico', round(float(p), 2), 'final', round(float(np.abs(x).max()), 2), flush=True)
