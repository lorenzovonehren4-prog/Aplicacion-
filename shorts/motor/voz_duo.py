# Narración a dos voces (la que eligió el dueño el 23-dic-2026): python3 motor/voz_duo.py <carpeta>
# «Ella» (Leda) y «él» (Puck) se turnan frase a frase. Cada uno graba el guion entero, para que el tono sea continuo, y se alternan los cortes.
# Las tomas quedan en <carpeta>/voz/toma_*.wav para no gastar cupo dos veces con el mismo texto.
import json, sys, os, base64, io, re, subprocess, time, hashlib, urllib.request, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from voz_actuada import cortar
CPS = 17.0
ESTILO = ("Actúa como narradora joven latina de vídeos virales, con voz aguda, muy expresiva y rápida, casi sin aliento, como quien cuenta un secreto increíble a un amigo. "
 "Exagera mucho las subidas y bajadas del tono. Susurra la frase del peligro, suelta las sorpresas de golpe y haz una pausa dramática antes de cada revelación. Haz una pausa clara entre párrafos.")
QUIEN = {'ella': [('gemini-2.5-flash-preview-tts', 'Leda', 'estilo')] * 4,
         'el': [('gemini-3.8-flash-tts', 'Puck', 'etiqueta')] * 4,
         'e': [('gemini-3.8-flash-lite-tts', 'Fenrir', 'etiqueta')] * 3 + [('gemini-3.1-flash-tts-preview', 'Fenrir', 'etiqueta')],
         'g': [('gemini-3.8-flash-lite-tts', 'Charon', 'etiqueta')] * 3 + [('gemini-3.1-flash-tts-preview', 'Charon', 'etiqueta')]}
# reparto: voz D (ella, Leda), A (el, Puck), E (e, Fenrir), G (g, Charon); unas veces una sola y otras dos que se turnan
REPARTO = ('ella+el', 'e', 'ella+g', 'el', 'ella+e', 'g', 'el+g', 'ella')
# El dueño pidió variar (25-dic-2026): jugar con cuatro voces, unas veces una y otras dos (REPARTO). Sale del nombre (las dos partes de una serie, igual); "voz" en meta.json (p. ej. "ella+g") manda.
def elenco(d):
    n = os.path.basename(os.path.normpath(d)); m = {}
    try: m = json.load(open(f'{d}/meta.json'))
    except Exception: pass
    base = re.sub(r'^[a-z]+\d+-', '', re.sub(r'-[12]$', '', n))
    return m.get('voz') or REPARTO[int(hashlib.md5(base.encode()).hexdigest(), 16) % len(REPARTO)]
def etiqueta(i, t):
    if i == 0: return '[excited] '
    if '?' in t: return '[curious] '
    if len(t) < 45: return '[amazed] '
    if re.search(r'mil|ciento|veinte|peligro|sangr|grave|muert', t): return '[serious] '
    return ['[excited] ', '[fast] ', '[suspenseful] '][i % 3]
def pedir(T, modelo, voz, modo):
    k = [l.split('=', 1)[1].strip() for l in open('/root/.config/watch/.env') if l.startswith('GEMINI_API_KEY=')][0]
    txt = ESTILO + '\n\n' + '\n\n'.join(T) if modo == 'estilo' else '\n\n'.join(etiqueta(i, t) + t for i, t in enumerate(T))
    b = {"contents": [{"parts": [{"text": txt}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent', json.dumps(b).encode(), {'x-goog-api-key': k, 'Content-Type': 'application/json'})
    p = json.loads(urllib.request.urlopen(r, timeout=110).read())['candidates'][0]['content']['parts'][0]['inlineData']; raw = base64.b64decode(p['data'])
    return sf.read(io.BytesIO(raw)) if raw[:4] == b'RIFF' else (np.frombuffer(raw, '<i2').astype(float) / 32768, 24000)
def toma(d, T, q):
    h = hashlib.md5(' '.join(T).encode()).hexdigest()[:10]; f = f'{d}/voz/toma_{q}_{h}.wav'
    if not os.path.exists(f):
        # sin cupo de esta voz hace menos de 3 horas: no se vuelve a pedir
        sc = f'/tmp/voz_sin_cupo_{q}'
        if os.path.exists(sc) and time.time() - os.path.getmtime(sc) < 10800: raise SystemExit(f'sin voz de {q}: sin cupo')
        for m in QUIEN[q]:
            try: a, sr = pedir(T, *m); cortar(a, sr, T); sf.write(f, a, sr); print(d, q, m[0]); break
            except (Exception, SystemExit) as e: print(q, m[0], repr(e)[:60], ' '.join(re.findall(r'PerDay|PerMinute|retryDelay": "\w+', e.read().decode() if hasattr(e, 'read') else ''))[:80]); time.sleep(20)
        else: open(sc, 'w').close(); raise SystemExit(f'sin voz de {q}: cuota o red')
    a, sr = sf.read(f); X, esp = cortar(a, sr, T); v = min(1.45, max(1, CPS / (sum(map(len, T)) / sum((q2 - p) / sr for p, q2 in X))))
    print(q, 'velocidad x%.2f peor corte %.2f' % (v, max(abs(np.log(((b - p) / sr) / e)) for (p, b), e in zip(X, esp)))); return a, sr, X, v
if __name__ == '__main__':
    d = sys.argv[1]; EL = 'el' if '--el' in sys.argv else 'ella' if '--ella' in sys.argv else elenco(d); VOCES = EL.split('+'); g = json.load(open(f'{d}/guion.json')); T = [s['t'] for s in g]; os.makedirs(f'{d}/voz', exist_ok=True)
    K = {q: toma(d, T, q) for q in VOCES}
    for i, s in enumerate(g):
        a, sr, X, v = K[VOCES[i % len(VOCES)]]; p, q = X[i]; f = f"{d}/voz/{s['id']}.wav"; x = a[max(0, p - int(.03 * sr)):q + int(.07 * sr)]
        x = x * (.11 / max(1e-4, np.sqrt(np.mean(x ** 2)))); x = np.tanh(x * 1.05); sf.write(f + '.t.wav', x, sr)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f + '.t.wav', '-af', f'atempo={v:.3f}', '-ac', '1', '-ar', '24000', f], check=True); os.remove(f + '.t.wav')
        b, r2 = sf.read(f); s['dur'] = round(len(b) / r2, 3)
        if i + 1 < len(g): s['gap'] = .34 if '?' in s['t'] or i == 0 else .2
    json.dump(g, open(f'{d}/guion.json', 'w'), ensure_ascii=False, indent=1); print(d, EL, round(sum(s['dur'] + s.get('gap', 0) for s in g), 1), 's')
