# Narración interpretada (Gemini TTS, capa gratuita): python3 motor/voz_actuada.py <carpeta> [--wav toma.wav]
# Pide el guion entero en UNA toma (así el tono es continuo), la corta por frases y deja las pausas en "gap".
# La clave se lee de /root/.config/watch/.env (GEMINI_API_KEY); nunca se escribe en el repositorio.
import json, sys, os, base64, io, re, subprocess, time, urllib.request, numpy as np, soundfile as sf
VOZ = os.environ.get('VOZ_G', 'Puck'); MODELOS = os.environ.get('MODELO_G', 'gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts,gemini-3.8-flash-tts,gemini-3.8-flash-lite-tts').split(',')
CPS = float(os.environ.get('CPS', 17.5))  # letras por segundo de voz que buscamos
ESTILO = ("Lee en español latino neutro, como el narrador de un vídeo corto viral de historia: voz joven, cercana y con chispa. "
 "Empieza con intriga y energía; baja la voz y ve más lento en el peligro; suelta las sorpresas de golpe; haz una pausa breve antes de cada revelación, "
 "y termina retando al oyente con una sonrisa. Ritmo ágil. Haz una pausa clara entre párrafos.")
def pedir(txt, modelo):
    k = [l.split('=', 1)[1].strip() for l in open('/root/.config/watch/.env') if l.startswith('GEMINI_API_KEY=')][0]
    b = {"contents": [{"parts": [{"text": txt if "3.8" in modelo else ESTILO + "\n\n" + txt}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ}}}}}
    r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent', json.dumps(b).encode(), {'x-goog-api-key': k, 'Content-Type': 'application/json'})
    p = json.loads(urllib.request.urlopen(r, timeout=110).read())['candidates'][0]['content']['parts'][0]['inlineData']; raw = base64.b64decode(p['data'])
    if raw[:4] == b'RIFF': return sf.read(io.BytesIO(raw))
    return np.frombuffer(raw, '<i2').astype(float) / 32768, 24000
def silencios(a, sr):
    h = int(.01 * sr); e = np.sqrt([np.mean(a[i:i + h] ** 2) for i in range(0, len(a) - h, h)]); q = e < max(.004, np.percentile(e, 90) * .05); R = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if j - i >= 12: R.append((i * h, j * h))
            i = j
        else: i += 1
    return R
def cortar(a, sr, T):
    R = silencios(a, sr); ini = R[0][1] if R and R[0][0] == 0 else 0; fin = R[-1][0] if R and R[-1][1] >= len(a) - sr // 20 else len(a)
    C = [r for r in R if r[0] > ini and r[1] < fin]; L = np.array([len(re.sub(r'\W', '', t)) + 3 for t in T], float); n = len(T)
    if len(C) < n - 1: raise SystemExit('pocas pausas para cortar')
    voz = (fin - ini - sum(r[1] - r[0] for r in C)) / sr; esp = L / L.sum() * voz
    P = [ini] + [r[1] for r in C]; Q = [r[0] for r in C] + [fin]; m = len(P); sil = np.array([0] + [(r[1] - r[0]) / sr for r in C]); ac = np.cumsum(sil)
    D = np.full((n + 1, m + 1), 1e9); D[0, 0] = 0; B = np.zeros((n + 1, m + 1), int)
    for i in range(n):
        for s in range(m):
            if D[i, s] > 1e8: continue
            for f in range(s, m):
                du = (Q[f] - P[s]) / sr - (ac[f] - ac[s]); c = D[i, s] + (np.log(du / esp[i])) ** 2 * 4 - (min(sil[f + 1], 1.2) * 1.5 if f + 1 < m else 0)
                if c < D[i + 1, f + 1]: D[i + 1, f + 1] = c; B[i + 1, f + 1] = s
    X = []; f = m
    for i in range(n, 0, -1): s = B[i, f]; X.append((P[s], Q[f - 1])); f = s
    return X[::-1], esp
if __name__ == '__main__':
    d = sys.argv[1]; g = json.load(open(f'{d}/guion.json')); T = [s['t'] for s in g]; os.makedirs(f'{d}/voz', exist_ok=True)
    if '--wav' in sys.argv: a, sr = sf.read(sys.argv[sys.argv.index('--wav') + 1])
    else:
        for m in [MODELOS[0]] * 3 + MODELOS[1:]:
            try: a, sr = pedir('\n\n'.join(T), m); print(d, m); break
            except Exception as e:
                if '429' in repr(e) and m == MODELOS[0]: MODELOS[0] = MODELOS[1]
                print(m, repr(e)[:120], getattr(e, 'read', lambda: b'')()[:0]); time.sleep(3)
        else: raise SystemExit('sin voz actuada: cuota o red')
    X, esp = cortar(a, sr, T); peor = max(abs(np.log(((q - p) / sr) / e)) for (p, q), e in zip(X, esp))
    v = min(1.45, max(1, CPS / (sum(len(t) for t in T) / sum((q - p) / sr for p, q in X))))
    for i, (s, (p, q)) in enumerate(zip(g, X)):
        f = f"{d}/voz/{s['id']}.wav"; sf.write(f + '.t.wav', a[max(0, p - int(.03 * sr)):q + int(.07 * sr)], sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f + '.t.wav', '-af', f'atempo={v:.3f}', '-ac', '1', '-ar', '24000', f], check=True); os.remove(f + '.t.wav')
        b, r2 = sf.read(f); s['dur'] = round(len(b) / r2, 3)
        if i + 1 < len(X): s['gap'] = round(min(.42, max(.1, (X[i + 1][0] - q) / sr / v * .45)), 3)
    json.dump(g, open(f'{d}/guion.json', 'w'), ensure_ascii=False, indent=1); print(d, 'voz', round(sum(s['dur'] + s.get('gap', 0) for s in g), 1), 's | velocidad x%.2f | peor corte %.2f' % (v, peor))
