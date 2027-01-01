# Música acústica tocada con instrumentos grabados (MuseScore General, licencia MIT) y escrita nota a nota para cada vídeo.
#   orquesta.toca(total, cortes, giro, estilo, semilla) -> (N,2) a 44,1 kHz
# Cada cambio de escena cae en un tiempo fuerte; la música cambia con la historia: arranque con ganas, explicación ligera, misterio antes del giro,
# silencio de medio segundo y todos juntos en la revelación. Estilos elegidos tras escuchar las referencias del dueño (guitarra, acordeón, marimba, pizzicato).
import subprocess, tempfile, os, random, json as _json, numpy as np, mido, soundfile as sf
from scipy import signal
SF = '/usr/share/sounds/sf3/MuseScore_General_Full.sf3'
# Orquesta de estudio nota a nota (VSCO-2-CE, CC0): motor/banco/<inst>/<nota>_<rr>.ogg. Estos papeles la usan; el resto (guitarra, acordeón, laúd…) va con MuseScore.
BAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'banco')
BANCO = dict(pizz=('pizz', .9, -.15), bajo=('bajo', 1.0, 0), contra=('bajo', 1.0, 0), marimba=('marimba', .8, .3), xilo=('xilo', .5, .35), glock=('glock', .35, .4), celesta=('glock', .4, .35), arpa=('arpa', .75, -.35), clarinete=('clarinete', .62, -.2), fagot=('fagot', .62, .2), flauta=('flauta', .5, .25), flautin=('flauta', .5, .25),
             oboe=('clarinete', .5, .25), violin=('violin', .5, -.25), cello=('spic_vc', .8, .15), cuerdas=('sus', .3, 0), tremolo=('trem', .42, 0), trombon=('trombon', .55, .25), tuba=('tuba', .6, .1), trompa=('trompa', .6, -.25), piano=('piano', .7, -.1), vibra=('glock', .35, .3))
LARGOS = {'violin', 'sus', 'trem'}; _C = {}
def _muestra(k, n, vez):
    if k in ('pizz', 'sus', 'trem'): k = {'pizz': 'pizz_vl' if n >= 62 else 'pizz_va' if n >= 50 else 'pizz_vc', 'sus': 'sus_vl' if n >= 57 else 'sus_vc', 'trem': 'trem_vl' if n >= 57 else 'trem_vc'}[k]
    if 'notas' not in _C: _C['notas'] = _json.load(open(BAN + '/notas.json'))
    L = _C['notas'][k]; d = min(abs(a - n) for a, _ in L); c = [x for x in L if abs(x[0] - n) < d + .3]; a, f = c[vez % len(c)]
    if (k, f) not in _C: _C[k, f] = sf.read(f'{BAN}/{k}/{f}.ogg')
    y, r = _C[k, f]; q = 2 ** ((n - a) / 12) * r / 44100; i = np.arange(0, len(y) - 1, q); return np.stack([np.interp(i, np.arange(len(y)), c) for c in y.T], 1)
def sala(x, seg=1.1, semilla=3):
    """La misma sala para todos: primeras reflexiones y cola corta."""
    r = np.random.default_rng(semilla); n = int(seg * 44100); t = np.arange(n) / 44100; h = r.normal(size=(n, 2)) * np.exp(-t * 6.9 / seg)[:, None]; h = signal.sosfilt(signal.butter(2, [250, 5200], 'bandpass', fs=44100, output='sos'), h, axis=0); h[:int(.012 * 44100)] = 0
    for k, (a, g) in enumerate(((.013, .5), (.021, .4), (.034, .3), (.047, .22))): h[int(a * 44100), k % 2] += g * 3
    h /= np.sqrt((h ** 2).sum(0)); return np.stack([signal.fftconvolve(x[:, c], h[:, c])[:len(x)] for c in (0, 1)], 1)
# instrumento: (programa GM, volumen, panorama)
I = dict(guitarra=(24, 84, 46), acero=(25, 80, 46), acordeon=(21, 60, 82), marimba=(12, 92, 78), xilo=(13, 78, 84), glock=(9, 60, 88), pizz=(45, 100, 52), bajo=(32, 96, 64), contra=(43, 84, 64), fagot=(70, 84, 72), clarinete=(71, 78, 54),
         flauta=(73, 74, 80), pan=(75, 92, 76), violin=(40, 74, 50), cello=(42, 88, 74), cuerdas=(48, 64, 60), tremolo=(44, 62, 60), celesta=(8, 78, 84), arpa=(46, 86, 40), laud=(24, 88, 44), flautin=(74, 84, 78), koto=(107, 92, 46), shaku=(77, 84, 78),
         sitar=(104, 76, 44), oboe=(68, 74, 78), trompa=(60, 74, 50), trombon=(57, 72, 76), tuba=(58, 84, 64), timbal=(47, 100, 64), banjo=(105, 78, 44), silbido=(78, 66, 80), taiko=(116, 104, 64), piano=(0, 76, 56), shami=(106, 88, 46), vibra=(11, 74, 80))
MAY, MEN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]; DOR, FRI, PEN = [0, 2, 3, 5, 7, 9, 10], [0, 1, 4, 5, 7, 8, 10], [0, 3, 5, 7, 10]
# estilo: tono, escala, tempo, acordes (grados), quién hace cada papel, percusión
E = {
 'comico':   dict(t=55, e=MAY, bpm=116, ac=[0, 3, 4, 0, 5, 3, 4, 4], ritmo='guitarra', baj='bajo', mel='clarinete', mel2='acordeon', punto='marimba', mist='pizz', bat='escobillas'),
 'intriga':  dict(t=50, e=MEN, bpm=112, ac=[0, 0, 3, 4, 0, 5, 3, 4], ritmo='pizz', baj='bajo', mel='fagot', mel2='clarinete', punto='xilo', mist='celesta', bat='dedos'),
 'andino':   dict(t=52, e=MEN, bpm=104, ac=[0, 2, 6, 0, 5, 2, 6, 0], ritmo='laud', baj='bajo', mel='pan', mel2='flauta', punto='arpa', mist='arpa', bat='bombo'),
 'epico':    dict(t=50, e=MEN, bpm=108, ac=[0, 5, 2, 6, 0, 3, 4, 4], ritmo='pizz', baj='contra', mel='trompa', mel2='violin', punto='arpa', mist='tremolo', bat='timbales'),
 'medieval': dict(t=50, e=DOR, bpm=110, ac=[0, 6, 0, 3, 0, 6, 4, 0], ritmo='laud', baj='cello', mel='flautin', mel2='oboe', punto='arpa', mist='arpa', bat='pandero'),
 'oriental': dict(t=50, e=PEN, bpm=96, ac=[0, 0, 2, 3, 0, 2, 4, 0], ritmo='koto', baj='contra', mel='shaku', mel2='shami', punto='koto', mist='celesta', bat='taiko'),
 'desierto': dict(t=50, e=FRI, bpm=104, ac=[0, 1, 0, 1, 3, 1, 0, 0], ritmo='laud', baj='contra', mel='oboe', mel2='violin', punto='sitar', mist='tremolo', bat='darbuka'),
 'emotivo':  dict(t=50, e=MEN, bpm=92, ac=[0, 5, 2, 6, 0, 5, 3, 4], ritmo='arpa', baj='cello', mel='violin', mel2='oboe', punto='piano', mist='tremolo', bat='nada'),
 'marino':   dict(t=50, e=DOR, bpm=120, ac=[0, 6, 0, 4, 0, 6, 4, 0], ritmo='acero', baj='bajo', mel='acordeon', mel2='violin', punto='marimba', mist='pizz', bat='pandero'),
 'swing':    dict(t=53, e=MAY, bpm=124, ac=[0, 5, 1, 4, 0, 5, 1, 4], ritmo='banjo', baj='bajo', mel='clarinete', mel2='trombon', punto='xilo', mist='vibra', bat='escobillas'),
}
import re as _re
REGLA = [('andino', r'\bperú|\bincas?\b|andes|andin|cusco|\blima\b|titicaca|huaico|potos|qeswachaka|nazca|bolivia'), ('oriental', r'jap(ó|o)n|samur|\bchina\b|\bchino|emperador qin|kamikaze|mongol|hanói|corea'), ('desierto', r'egipt|fara(ó|o)n|persia|desierto|árab|bagdad|jerjes|arabia|\bcamello'), ('marino', r'\bbarcos?\b.*\bmar\b|naufrag|náufrag|pirata|contraband|capit(á|a)n|navío|marinero|almirante'), ('epico', r'\bguerra\b|batalla|ejércit|soldados|\btropas|bombard|invad')]
def elige(d, g):
    """Estilo según la historia; se puede forzar con «musica» en pista.json."""
    n = os.path.basename(os.path.normpath(d)); m = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../herramientas/musica.json')
    if os.path.exists(m) and n.split('-')[0] in (J := _json.load(open(m))): return J[n.split('-')[0]]
    t = ' '.join(s['t'] for s in g).lower(); C = {}
    for e, r in REGLA: C[e] = len(_re.findall(r, t, _re.S)) * (1.6 if e not in ('epico', 'marino') else 1)
    try: era = _json.loads(open(f'{d}/ep.js').read().split('=', 1)[1].rstrip().rstrip(';')).get('era', '')
    except Exception: era = ''
    e = max(C, key=C.get); k = sum(map(ord, n))
    if C[e] >= 2: return e
    if era == 'japon': return 'oriental'
    if era == 'medieval': return 'medieval'
    if era == 'antigua': return ['medieval', 'epico', 'comico'][k % 3]
    if era in ('xx', 'xix'): return ['comico', 'swing', 'intriga'][k % 3]
    return ['comico', 'intriga'][k % 2]
def rejilla(total, bpm, cortes):
    b = 60 / bpm / 2; P = [0]
    for c in sorted(cortes):
        if c - P[-1] >= 3 * b and c < total - .4: P.append(c)
    out = []
    for s, (a, z) in enumerate(zip(P, P[1:] + [total])):
        m = max(2, round((z - a) / b)); m += m % 2; out += [(a + j * (z - a) / m, (z - a) / m, j, m, s) for j in range(m)]
    return out, P
def toca(total, cortes, giro, estilo='comico', semilla=1):
    R = random.Random(semilla); S = E[estilo]; G, P = rejilla(total, S['bpm'], cortes); N = []  # (inst, t, dur, nota, fuerza)
    ns = len(P); sg = min(range(ns), key=lambda i: abs(P[i] - giro)); esc = S['e']; L = len(esc)
    nota = lambda g, o=0: S['t'] + 12 * (g // L + o) + esc[g % L]
    ton = lambda g: [nota(g), nota(g + 2), nota(g + 4)]
    pon = lambda i, t, d, n, v: N.append((i, max(0, t + R.uniform(-.006, .008)), d, n, max(8, min(127, int(v + R.uniform(-7, 7))))))
    # un tema de ocho notas que vuelve: así la pieza se recuerda
    dib = [R.choice([0, 2, 4]), R.choice([2, 4, 5]), R.choice([4, 5, 7]), R.choice([2, 4]), R.choice([4, 7]), R.choice([5, 4]), R.choice([2, 1]), 0]; rit = R.choice([[1, 1, 0, 1, 1, 0, 1, 0], [1, 0, 1, 1, 1, 0, 1, 1], [1, 0, 0, 1, 1, 1, 0, 1]])
    def papel(s):
        if s == 0: return 'gancho'
        if sg - 2 <= s < sg: return 'misterio'
        if s in (sg, sg + 1): return 'todos'
        if s == ns - 1: return 'final'
        return ['ligero', 'paseo', 'ligero2', 'paseo'][(s - 1) % 4]
    comp = -1
    for (t, d, j, m, s) in G:
        p = papel(s)
        if j % 8 == 0: comp += 1
        g = S['ac'][comp % len(S['ac'])]; T = ton(g); f = j % 8; par = j % 2 == 0
        if s == sg - 1 and t > P[sg] - .5: continue  # silencio antes de la revelación
        if p == 'misterio':
            if f in (0, 3, 6): pon(S['mist'], t, d * (4 if S['mist'] == 'tremolo' else 1.2), T[(j // 3) % 3] + (0 if S['mist'] in ('tremolo', 'pizz') else 12), 62)
            if f == 0: pon(S['baj'], t, d * 3, T[0] - 24 if T[0] - 24 > 27 else T[0] - 12, 70)
            if f == 4: pon('pizz', t, d, T[0] - 12, 58)
            if s == sg - 1 and j == 0: pon('tremolo', t, max(.3, P[sg] - .5 - t), T[0], 52); pon('tremolo', t, max(.3, P[sg] - .5 - t), T[2], 48)
            continue
        fu = {'gancho': 92, 'todos': 98, 'final': 90}.get(p, 74)
        if f in (0, 4): pon(S['baj'], t, d * 1.7, (T[0] if f == 0 else T[2] - 12) - 12, fu)
        elif p in ('todos', 'paseo') and f == 7: pon(S['baj'], t, d * .8, T[1] - 24, fu - 14)
        if f in (2, 6) or p in ('gancho', 'todos', 'final') and f in (3, 7):
            for q, n in enumerate(T): pon(S['ritmo'], t + q * .011, d * .8, n, fu - 16 - (12 if f in (3, 7) else 0))
        if p in ('gancho', 'todos', 'final') and rit[f]:
            n = nota(g + dib[f], 1); pon(S['mel'], t, d * (.9 if rit[(f + 1) % 8] else 1.8), n, fu)
            if p == 'todos': pon(S['mel2'], t, d * .9, nota(g + dib[f] + 2, 1), fu - 22); pon(S['punto'], t, d * .6, n + 12 if n < 76 else n, fu - 20)
        if p == 'paseo' and f in (0, 3, 4, 6) and comp % 2: pon(S['mel2'], t, d * 1.3, nota(g + dib[f], 1), 62)
        if p == 'ligero' and f in (1, 3, 5, 6): pon(S['punto'], t, d * .7, T[(j * 2 + comp) % 3] + 12, 64)
        if p == 'ligero2' and f in (0, 2, 3, 5): pon('pizz', t, d * .6, T[(j + comp) % 3] + (12 if f == 3 else 0), 74)
        if p == 'todos' and j == 0:
            for n in T: pon('cuerdas', t, d * min(8, m), n, 62)
        # percusión (canal 10)
        B = S['bat']; fl = p in ('ligero', 'ligero2')
        K = dict(nada=[(70, 4, 24)], escobillas=[(36, 0, 74), (38, 4, 46), (42, 2, 46), (42, 6, 50), (70, 1, 34), (70, 3, 30), (70, 5, 34), (70, 7, 36)], dedos=[(36, 0, 70), (39, 4, 40), (75, 3, 48), (75, 6, 44), (70, 2, 36), (70, 6, 36)], bombo=[(41, 0, 92), (41, 3, 60), (41, 4, 78), (70, 2, 50), (70, 6, 50), (82, 1, 40), (82, 5, 40)],
                 timbales=[(36, 0, 70), (41, 4, 60), (54, 2, 34), (54, 6, 34)], pandero=[(41, 0, 76), (54, 2, 52), (54, 4, 60), (54, 6, 52), (54, 7, 40)], taiko=[(41, 0, 90), (43, 3, 56), (41, 4, 72), (75, 6, 48)], darbuka=[(64, 0, 92), (62, 2, 66), (62, 3, 60), (64, 4, 84), (62, 6, 70), (54, 2, 36), (54, 6, 36)])[B]
        for k, w, v in K:
            if f == w and not (fl and w % 2): N.append(('bat', t, .1, k, int(v * (.72 if fl else 1))))
        if B == 'timbales' and p in ('gancho', 'todos') and f in (0, 6, 7): pon('timbal', t, d, S['t'] - 12 + (0 if f == 0 else 7), 84)
    F = total - .9  # cadencia final: dos notas y se acaba
    N = [x for x in N if x[1] < F - .05]
    for k, (dt, g) in enumerate(((0, 4), (.3, 0))):
        for n in ton(g): N.append((S['ritmo'], F + dt, .5, n, 92))
        N.append((S['baj'], F + dt, .5, ton(g)[0] - 12, 100)); N.append((S['punto'], F + dt, .5, ton(g)[0] + 12, 90))
    EST = np.zeros((int((total + 3) * 44100), 2)); vez = 0
    if os.path.exists(BAN + '/notas.json'):
        for x in N:
            if x[0] not in BANCO: continue
            k, g, pa = BANCO[x[0]]; _, t, d, no, v = x; vez += 1
            lo, hi = dict(bajo=(28, 55), marimba=(41, 96), xilo=(65, 108), glock=(77, 110), clarinete=(50, 88), fagot=(34, 70), flauta=(60, 94), violin=(55, 96), spic_vc=(36, 76), trombon=(40, 72), tuba=(28, 58), trompa=(41, 77)).get(k, (0, 127))
            while no < lo: no += 12
            while no > hi: no -= 12
            y = _muestra(k, no, vez)
            if k in LARGOS or k == 'arpa': m = min(len(y), int((d + (.12 if k != 'arpa' else 1.2)) * 44100)); y = y[:m].copy(); q = min(m, int(.1 * 44100 if k != 'arpa' else .6 * 44100)); y[-q:] *= np.linspace(1, 0, q)[:, None]
            i = int(t * 44100); y = y * g * (v / 100) ** 1.5 * np.array([min(1, 1 - pa), min(1, 1 + pa)]); y = y[:len(EST) - i]; EST[i:i + len(y)] += y
        N = [x for x in N if x[0] not in BANCO]
    pistas = {}
    for x in N: pistas.setdefault(x[0], []).append(x)
    mf = mido.MidiFile(ticks_per_beat=960); tk = lambda s: int(round(s * 1920)); ch = [c for c in range(16) if c != 9]
    for i, (n, L_) in enumerate(pistas.items()):
        c = 9 if n == 'bat' else ch[i % 15]; tr = mido.MidiTrack(); mf.tracks.append(tr); pr, vo, pa = I.get(n, (0, 84, 64))
        M = [(0, mido.Message('program_change', channel=c, program=pr)), (0, mido.Message('control_change', channel=c, control=7, value=vo)), (0, mido.Message('control_change', channel=c, control=10, value=pa)), (0, mido.Message('control_change', channel=c, control=91, value=46 if n != 'bajo' else 12))]
        for _, t, d, no, v in L_:
            while no > 96: no -= 12
            M += [(tk(t) + 1, mido.Message('note_on', channel=c, note=no, velocity=v)), (tk(t + max(.05, d * .96)), mido.Message('note_off', channel=c, note=no))]
        M.sort(key=lambda x: (x[0], x[1].type == 'note_on')); u = 0
        for a, e in M: tr.append(e.copy(time=a - u)); u = a
    with tempfile.TemporaryDirectory() as q:
        mf.save(f'{q}/m.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', '44100', '-R', '0', '-C', '0', '-o', 'synth.polyphony=256', '-F', f'{q}/m.wav', SF, f'{q}/m.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); x, r = sf.read(f'{q}/m.wav')
    n = int(total * 44100); x = np.vstack([x, np.zeros((max(0, n - len(x)), 2))])[:n]; r1, r2 = (np.sqrt((q ** 2).mean()) + 1e-9 for q in (x, EST[:n])); x = x / r1 * .1 + EST[:n] / r2 * (.1 if r2 > 1e-6 else 0); x = x + sala(x) * .2; return x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1
if __name__ == '__main__':
    import json, sys; d, e, o = sys.argv[1:4]; T = json.load(open(d + '/timeline.json')); g = T['segs']; c = [(a['start'] + a['dur'] + b['start']) / 2 for a, b in zip(g, g[1:])]; gi = (T.get('golpes') or [c[int(len(c) * .65)]])[0]
    x = toca(T['total'], c, gi, e, sum(map(ord, d.split('/')[-1]))); sf.write(o, x / np.abs(x).max() * .8, 44100); print(o, round(T['total'], 1))
