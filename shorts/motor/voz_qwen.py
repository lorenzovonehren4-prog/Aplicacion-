# Narración gratis y sin cupo con Qwen3-TTS (Apache-2.0, permite uso comercial): /root/voz-qwen/q/bin/python motor/voz_qwen.py <carpeta> [...]
# Las voces del canal se diseñaron con palabras y se guardan en motor/voces/ (voz + texto); aquí se imitan para que suenen igual en todos los vídeos.
# Reparto (canal/reparto_voces.json): una letra por frase. M misterio, E energía, P épico, N noticias, D deportes, A abuelo, C comediante, S terror, B tráiler, J tiktok.
# De cada frase se graban varias tomas (TOMAS, 3 si no se dice otra cosa), se descartan las que no dicen lo escrito y gana la más expresiva: la que mueve el tono como la voz original y no necesita estirarse.
# Cada frase se transcribe y se repite si no dice lo escrito. Se instala con herramientas/voz_instala.sh
import json, sys, os, re, time, difflib, hashlib, subprocess, unicodedata, numpy as np, soundfile as sf
from scipy import signal
AQ = os.path.dirname(os.path.abspath(__file__)); DIR = os.environ.get('VOZ_QWEN', '/root/voz-qwen'); SR = 24000
CPS = {'M': 15.8, 'E': 17.5, 'P': 15.5, 'N': 17.5, 'D': 17.5, 'A': 16.0, 'C': 17.5, 'S': 15.0, 'B': 14.8, 'J': 18.0}  # letras por segundo que buscamos
VOCES = json.load(open(f'{AQ}/voces/voces.json')); REPARTO = json.load(open(f'{AQ}/../canal/reparto_voces.json'))
def elenco(d, n):
    k = os.path.basename(os.path.normpath(d)).split('-')[0]; r = REPARTO.get(k) or ('EM', 'PM', 'CE', 'AM', 'EP')[int(hashlib.md5(d.encode()).hexdigest(), 16) % 5]
    # sin reparto escrito: la segunda voz sólo entra en el giro (penúltima frase) y en la apertura épica
    if len(r) == 2: r = ''.join(r[1] if i == n - 2 else r[0] for i in range(n))
    return [x if x in VOCES else 'E' for x in (r + r[-1] * n)[:n]]
def cifras(t):  # «1997» → «mil novecientos noventa y siete», para comparar con lo escrito
    from num2words import num2words
    t = re.sub(r'(?<=\d)[.,\s](?=\d{3}\b)', '', t); t = re.sub(r'(\d)\s*%', r'\1 por ciento', t)
    return re.sub(r'\d+', lambda q: ' ' + num2words(int(q.group()), lang='es') + ' ', t)
def norm(t): t = re.sub(r'\s+', ' ', cifras(t)).strip(); return re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
def pausas(a, tope=.42):
    # recorta los silencios del principio y del final y acorta los de dentro
    h = SR // 100; e = np.array([np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(0, len(a) - h, h)]); q = e < max(.003, np.percentile(e, 90) * .045); v = np.where(~q)[0]
    if not len(v): return a
    out = []; i = max(0, v[0] - 3); fin = min(len(q), v[-1] + 7)
    while i < fin:
        j = i
        while j < fin and q[j] == q[i]: j += 1
        x = a[i * h:j * h]
        if q[i] and j - i > tope * 100: m = int(tope * 50) * h; x = np.concatenate([x[:m], x[-m:]])
        out.append(x); i = j
    x = np.concatenate(out); f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); return x
def huella(d, g): E = [s['v'] if s.get('v') in VOCES else e for s, e in zip(g, elenco(d, len(g)))]; return E, hashlib.md5(' '.join(s['t'] for s in g).encode()).hexdigest() + '-v2-' + ''.join(E)
def hecha(d):
    g = json.load(open(f'{d}/guion.json')); f = f'{d}/voz/.qwen'; return os.path.exists(f) and open(f).read().strip() == huella(d, g)[1] and all('dur' in s for s in g)
def tono(a):  # (tono medio en Hz, recorrido en semitonos entre el 10 % más grave y el 10 % más agudo)
    import librosa
    x = librosa.resample(np.asarray(a, dtype='float32'), orig_sr=SR, target_sr=16000); f, v, _ = librosa.pyin(x, fmin=55, fmax=400, sr=16000, frame_length=1024, hop_length=320); z = f[v]
    if len(z) < 12: return 0, 0
    m = float(np.median(z)); st = 12 * np.log2(z / m); return m, float(np.percentile(st, 90) - np.percentile(st, 10))
REF = {}
def ref(q):
    if q not in REF: REF[q] = tono(sf.read(f'{AQ}/voces/{q}.flac')[0])
    return REF[q]
def puntua(a, q, igual, c):
    m, rec = tono(a); m0, r0 = ref(q); vivo = min(rec / max(6, min(r0, 12)), 1.15); lejos = abs(12 * np.log2(max(m, 1) / m0)) if m else 9
    return (0 if igual >= .9 else -3 * (.9 - igual) - .5) + vivo - .06 * max(0, lejos - 2) - .8 * abs(np.log(CPS[q] / c)) - (1 if c < 8.5 or c > 27 else 0), round(rec, 1), round(m)
def main(L):
    for d in L:
        if hecha(d): print('ya', d, flush=True)
    L = [d for d in L if not hecha(d)]
    if not L or '--mira' in sys.argv: return
    import torch; torch.set_num_threads(int(os.environ.get('HILOS', 4)))
    from qwen_tts import Qwen3TTSModel; from faster_whisper import WhisperModel
    m = Qwen3TTSModel.from_pretrained(f'{DIR}/base', device_map='cpu', dtype=torch.bfloat16 if 'amx_bf16' in open('/proc/cpuinfo').read() else torch.float32); W = WhisperModel('base', device='cpu', compute_type='int8', cpu_threads=4); K = {}
    def clon(q):
        if q not in K: K[q] = m.create_voice_clone_prompt(ref_audio=f'{AQ}/voces/{q}.flac', ref_text=VOCES[q]['texto'])[0]
        return K[q]
    def dice(a, t): return difflib.SequenceMatcher(None, norm(t), norm(' '.join(x.text for x in W.transcribe(signal.resample_poly(a, 2, 3).astype('float32'), language='es', beam_size=1)[0]))).ratio()
    for d in L:
        t0 = time.time(); g = json.load(open(f'{d}/guion.json')); E, H = huella(d, g); sello = f'{d}/voz/.qwen'
        os.makedirs(f'{d}/voz', exist_ok=True); B = {}; falta = list(range(len(g)))
        TOMAS = int(os.environ.get('TOMAS', 3))
        for intento in range(TOMAS + 3):
            if not falta: break
            torch.manual_seed(100 + intento * 17); w = {}; O = sorted(falta, key=lambda i: len(g[i]['t'])); LOTE = int(os.environ.get('LOTE', 3))
            for k in range(0, len(O), LOTE):  # de tres en tres y por largo parecido: ocho a la vez pedían 14 GB y el sistema mataba el proceso
                G = O[k:k + LOTE]; T = [g[i]['t'] for i in G]
                with torch.inference_mode(): a_, sr = m.generate_voice_clone(text=T, language=['Spanish'] * len(T), voice_clone_prompt=[clon(E[i]) for i in G], max_new_tokens=int(max(map(len, T)) / 8 * 12.5) + 40)
                w.update(zip(G, a_))
            for i, a in w.items():
                a = pausas(np.asarray(a, dtype='float64')); t = g[i]['t']; q = dice(a, t); c = len(t) / (len(a) / SR); nota, rec, hz = puntua(a, E[i], q, c)
                if i not in B or nota > B[i][0]: B[i] = (nota, a, q, c, rec, hz)
            print('  toma', intento + 1, round(time.time() - t0), 's', ' '.join(f'{i}{E[i]}:{B[i][0]:.2f}/{B[i][4]}st' for i in sorted(B)), flush=True)
            falta = list(range(len(g))) if intento + 1 < TOMAS else [i for i in B if B[i][2] < .86]
        for i, s in enumerate(g):
            nota, a, r, c, rec, hz = B[i]; v = min(1.14, max(.95, (CPS[E[i]] / c) ** .6));  # sólo se acerca a la velocidad de la voz: que unas frases corran y otras frenen es lo natural
            a = np.tanh(a * (.11 / max(1e-4, np.sqrt(np.mean(a ** 2)))) * 1.05); f = f"{d}/voz/{s['id']}.wav"; sf.write(f + '.t.wav', a, SR)
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f + '.t.wav', '-af', f'atempo={v:.3f}', '-ac', '1', '-ar', str(SR), f], check=True); os.remove(f + '.t.wav')
            b, q = sf.read(f); s['dur'] = round(len(b) / q, 3); s['voz'] = E[i]
            if 'pausa' in s: s['gap'] = s['pausa']
            elif i + 1 < len(g): s['gap'] = .3 if '?' in s['t'] or i == 0 or E[i] != E[i + 1] else .2
        json.dump(g, open(f'{d}/guion.json', 'w'), ensure_ascii=False, indent=1); mal = [i for i in B if B[i][2] < .7]
        if not mal: open(sello, 'w').write(H)
        print('MAL' if mal else 'ok', d, ''.join(E), round(sum(s['dur'] + s.get('gap', 0) for s in g), 1), 's | peor', round(min(x[2] for x in B.values()), 2), mal, '| tardó', round(time.time() - t0), flush=True)
if __name__ == '__main__': main([a for a in sys.argv[1:] if a[0] != '-'])
