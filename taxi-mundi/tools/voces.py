# Graba las frases de src/frases.js con Kokoro-82M (licencia Apache 2.0), sin conexión.
#   python voces.py <carpeta del modelo> <carpeta de salida> [parte/total]
# La carpeta del modelo lleva modelo.onnx, tokenizer.json y las voces .bin de onnx-community/Kokoro-82M-v1.0-ONNX; necesita espeak-ng y ffmpeg.
import json, subprocess, os, sys, re, hashlib, numpy as np, onnxruntime as ort
AQ = os.path.dirname(os.path.abspath(__file__)); MO, SA = sys.argv[1], sys.argv[2]; PA, TO = map(int, (sys.argv[3] if len(sys.argv) > 3 else '0/1').split('/')); os.makedirs(SA, exist_ok=True)
F = json.loads(subprocess.run(['node', '-e', f"require({json.dumps(AQ + '/../src/frases.js')});const T=globalThis.TM;console.log(JSON.stringify({{t:T.TIPOS,l:T.LUGAR_DICE,o:T.LOLA,e:T.ELENCO}}))"], capture_output=True, text=True, check=True).stdout)
V = json.load(open(MO + '/tokenizer.json'))['model']['vocab']; o = ort.SessionOptions(); o.intra_op_num_threads = int(os.environ.get('HIL', '2')); M = ort.InferenceSession(MO + '/modelo.onnx', o)
E2M = [('a^ɪ', 'I'), ('a^ʊ', 'W'), ('d^z', 'ʣ'), ('d^ʒ', 'ʤ'), ('e^ɪ', 'A'), ('o^ʊ', 'O'), ('ə^ʊ', 'Q'), ('s^s', 'S'), ('t^s', 'ʦ'), ('t^ʃ', 'ʧ'), ('ɔ^ɪ', 'Y')]
DI = {'Machu Picchu': 'machu pichu', 'Torre Eiffel': 'torre eifel', 'Shh': 'shhh', 'Jajá': 'ja ja'}
def fon(t):
    for a, b in DI.items(): t = t.replace(a, b)
    out = ''
    for p in re.findall(r'[^¿?¡!,.;:…]+|[¿?¡!,.;:…]', t):
        if re.match(r'[¿?¡!,.;:…]', p):
            if p not in '¿¡': out = out.rstrip() + p + ' '
            continue
        if not p.strip(): continue
        x = re.sub(r'\([a-z-]+\)', '', subprocess.run(['espeak-ng', '-q', '--ipa', '--tie=^', '-v', 'es-419', p], capture_output=True, text=True).stdout.replace('\n', ' ').strip())
        for a, b in E2M: x = x.replace(a, b)
        out += x.replace('^', '').replace('-', '') + (' ' if p.endswith(' ') else '')
    return re.sub(' +', ' ', out).strip()
def voz(n): return np.fromfile(f'{MO}/{n}.bin', np.float32).reshape(-1, 1, 256)
def di(t, e):
    i = [V[c] for c in fon(t) if c in V]; s = sum(voz(a) * k for a, k in e[0].items())
    x = M.run(None, {'input_ids': np.array([[0] + i + [0]], np.int64), 'style': s[min(len(i), 509)].astype(np.float32), 'speed': np.array([e[1] / e[2]], np.float32)})[0].reshape(-1)
    a = np.abs(x); k = np.nonzero(a > .012)[0]; x = x[max(0, k[0] - 480):k[-1] + 1800]; n = np.sqrt((x[np.abs(x) > .02] ** 2).mean()); return x * .16 / n
L = [('Lola', t) for t in F['o'].values()]
for T in F['t']:
    for n in T['n']: L += [(n, t) for k in ('sube', 'va', 'fin', 'ay') for t in T[k]] + [(n, t) for t in F['l'].values()]
L = list(dict.fromkeys(L)); I = {}
for j, (n, t) in enumerate(L):
    k = hashlib.md5(f'{n}|{t}'.encode()).hexdigest()[:10]; I[n + '|' + t] = k; p = f'{SA}/{k}.mp3' # una frase nueva no mueve las demás
    if j % TO != PA or os.path.exists(p): continue
    x = di(t, F['e'][n]); to = F['e'][n][2]
    # el tono se cambia estirando la cinta; Lola suena por la radio del taxi
    af = f'asetrate={round(24000 * to)},aresample=24000' + (',highpass=f=420,lowpass=f=3600,acompressor=threshold=-20dB:ratio=5:attack=4:release=90,volume=1.9,asoftclip=type=tanh' if n == 'Lola' else ',highpass=f=90') + ',alimiter=limit=0.89'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '24000', '-ac', '1', '-i', '-', '-af', af, '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '32k', p], input=x.astype(np.float32).tobytes(), check=True)
json.dump(I, open(SA + '/indice.json', 'w'), ensure_ascii=False); print(len(L), 'frases', PA)
