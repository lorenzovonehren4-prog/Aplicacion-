# Un solo narrador, de corrido (elegido por el dueño el 26-dic-2026: «Narrador 2» = Algenib de Gemini TTS).
#   /root/voz-qwen/q/bin/python motor/voz_sola.py <carpeta> [--wav toma.wav] [--mira]
# Graba el guion entero en una toma, acorta silencios, ajusta la velocidad, escucha el resultado con whisper y guarda en guion.json
# cuándo empieza de verdad cada palabra ("pal", segundos desde el inicio de la frase): subtítulos, dibujos y efectos caen en su palabra.
import json, sys, os, re, subprocess, time, hashlib, difflib, unicodedata, warnings; warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
import voz_actuada as VA
VOZ = 'Algenib'; MODELOS = ['gemini-3.1-flash-tts-preview'] * 3 + ['gemini-2.5-flash-preview-tts'] * 2; LPS = 16.6
VA.VOZ = VOZ
VA.ESTILO = ("Narra en español latino neutro, en voz alta y clara, a buen ritmo, como un locutor de YouTube que cuenta una historia real increíble a un amigo: "
 "voz de hombre con presencia, segura y cercana; cada palabra se entiende; tensión cuando hay peligro, sorpresa en los giros, y explicación sencilla y animada. "
 "Une las frases con naturalidad, con pausas muy cortas. No arrastres las palabras:")
nor = lambda w: re.sub(r'[^a-z0-9ñ]', '', ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('ñ', '\1')) if not unicodedata.combining(c)).replace('\1', 'ñ'))
sello = lambda g: hashlib.md5(' '.join(s['t'] for s in g).encode()).hexdigest() + '-sola1-' + VOZ
def hecha(d, g): f = f'{d}/voz/.sola'; return os.path.exists(f) and open(f).read().strip() == sello(g) and all('dur' in s and 'pal' in s for s in g)
def limpia(a, b, v): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.42:stop_threshold=-42dB:stop_silence=0.42,atempo={v:.3f},highpass=f=75', '-ac', '1', '-ar', '24000', b], check=True)
def oye(f):
    from faster_whisper import WhisperModel
    from scipy import signal
    a, sr = sf.read(f); a = signal.resample_poly(a, 2, 3).astype('float32')  # de 24 a 16 kHz
    S, _ = WhisperModel('small', compute_type='int8', cpu_threads=4).transcribe(a, language='es', word_timestamps=True, condition_on_previous_text=False)
    return [w for s in S for w in s.words]
def main(d):
    g = json.load(open(f'{d}/guion.json'))
    if hecha(d, g): print('ya', d); return
    if '--mira' in sys.argv: print('falta', d); return
    os.makedirs(f'{d}/voz', exist_ok=True); T = [s['t'] for s in g]; crudo = f'{d}/voz/toma.wav'
    if '--wav' in sys.argv: a, sr = sf.read(sys.argv[sys.argv.index('--wav') + 1])
    else:
        fuera = set()
        for m in MODELOS:
            if m in fuera: continue
            try: a, sr = VA.pedir('\n'.join(T), m); print(d, m); break
            except Exception as e:
                if '429' in repr(e): fuera.add(m)
                print('aviso', m, repr(e)[:80]); time.sleep(3)
        else: raise SystemExit(f'MAL {d}: hoy no queda cupo de voz')
    sf.write(crudo, a, sr); L = sum(len(re.sub(r'\W', '', t)) for t in T); lim = f'{d}/voz/limpia.wav'; limpia(crudo, lim, 1)
    b, sr = sf.read(lim); hab = len(b) / sr - sum(q - p for p, q in VA.silencios(b, sr)) / sr; v = float(np.clip(LPS / (L / hab), 1, 1.2)); limpia(crudo, lim, v)
    b, sr = sf.read(lim); W = oye(lim); tok = [(i, w) for i, t in enumerate(T) for w in t.split()]; A = [nor(w) for _, w in tok]; B = [nor(w.word) for w in W]
    ini = [None] * len(tok); fin = [None] * len(tok); M = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for x, y, n in M.get_matching_blocks():
        for k in range(n): ini[x + k], fin[x + k] = W[y + k].start, W[y + k].end
    cla = sum(x is not None for x in ini) / len(ini); i = 0
    while i < len(tok):  # palabras que whisper escribió distinto (cifras, nombres): se reparten el hueco según sus letras
        if ini[i] is None:
            j = i
            while j < len(tok) and ini[j] is None: j += 1
            t0 = fin[i - 1] if i else 0; t1 = ini[j] if j < len(tok) else len(b) / sr; P = np.cumsum([0] + [len(A[k]) + 1 for k in range(i, j)]) / sum(len(A[k]) + 1 for k in range(i, j))
            for k in range(i, j): ini[k], fin[k] = t0 + (t1 - t0) * P[k - i], t0 + (t1 - t0) * P[k - i + 1]
            i = j
        else: i += 1
    S = [(p / sr, q / sr) for p, q in VA.silencios(b, sr)]; cort = []
    for k in range(1, len(tok)):
        if tok[k][0] == tok[k - 1][0]: continue
        a0, a1 = fin[k - 1] - .35, ini[k] + .35; C = [s for s in S if s[1] > a0 and s[0] < a1]
        if not C: raise SystemExit(f'MAL {d}: no hay pausa antes de «{tok[k][1]}» ({ini[k]:.1f} s)')
        cort.append(max(C, key=lambda s: (s[1] - s[0]) - .3 * abs((s[0] + s[1]) / 2 - (fin[k - 1] + ini[k]) / 2)))
    if any(y[0] <= x[0] for x, y in zip(cort, cort[1:])): raise SystemExit(f'MAL {d}: cortes desordenados')
    p0 = S[0][1] if S and S[0][0] < .02 else 0; pf = S[-1][0] if S and S[-1][1] > len(b) / sr - .05 else len(b) / sr
    I = [p0] + [c[1] for c in cort]; F = [c[0] for c in cort] + [pf]
    for i, s in enumerate(g):
        x0, x1 = max(0, I[i] - .03), min(len(b) / sr, F[i] + .07); y = b[int(x0 * sr):int(x1 * sr)].copy(); r = int(.012 * sr); y[:r] *= np.linspace(0, 1, r); y[-r:] *= np.linspace(1, 0, r)
        sf.write(f"{d}/voz/{s['id']}.wav", y, sr); s['dur'] = round(len(y) / sr, 3); s['pal'] = [round(max(0, min(ini[k] - x0, s['dur'])), 3) for k in range(len(tok)) if tok[k][0] == i]; s['pal'][0] = min(s['pal'][0], .06)
        if i + 1 < len(g): nat = max(.06, I[i + 1] - F[i] - .1); q = s.get('gap', 0); s['gap'] = round(q if q >= .55 else min(nat, .14 if i == 0 else .25 if i < 3 else .5), 3)
    json.dump(g, open(f'{d}/guion.json', 'w'), ensure_ascii=False, indent=1); os.remove(lim)
    print(d, 'voz %.1f s | x%.2f | palabras reconocidas %.0f %% | dudosas %d de %d' % (sum(s['dur'] + s.get('gap', 0) for s in g), v, cla * 100, sum(w.probability < .6 for w in W), len(W)))
    if cla < .8: raise SystemExit(f'MAL {d}: la voz no dice bien el guion')
    open(f'{d}/voz/.sola', 'w').write(sello(g))
if __name__ == '__main__': main(sys.argv[1].rstrip('/'))
