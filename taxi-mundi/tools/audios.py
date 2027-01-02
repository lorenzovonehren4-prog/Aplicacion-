# Arma src/audio/*.js a partir de grabaciones reales de FSD50K (Freesound), la música de musica.py y las voces de voces.py.
#   python audios.py <carpeta con wav/ID.wav> <música .raw> <voces> <fichas dev.json,eval.json> <salida>
# Sólo usa grabaciones CC0 y CC-BY; los autores quedan en creditos.js. Los lazos se alargan con WSOLA y se guardan con 0.2 s de sobra
# a cada lado: el juego repite sólo el centro, así el relleno del MP3 no se oye.
import sys, os, json, base64, subprocess, numpy as np
SR = 32000; WAV, MUS, VOZ, FI, SA = (sys.argv + [''] * 6)[1:6]
def lee(i, a=0, b=None, af=''):
    if (i, a, b, af) in lee.m: return lee.m[i, a, b, af].copy()
    c = ['ffmpeg', '-v', 'error', '-ss', str(a), *(['-t', str(b - a)] if b else []), '-i', f'{WAV}/{i}.wav', '-ac', '1', *(['-af', af] if af else []), '-ar', str(SR), '-f', 'f32le', '-']; x = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).copy(); x -= x.mean(); lee.m[i, a, b, af] = x; return x.copy()
lee.m = {}
def eq(x, lo=None, hi=None, q=2):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    if hi: F *= 1 / np.sqrt(1 + (f / hi) ** (2 * q))
    if lo: F *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** (2 * q))
    return np.fft.irfft(F, len(x)).astype(np.float32)
def tono(x, r): n = int(len(x) / r); return np.interp(np.arange(n) * r, np.arange(len(x)), x).astype(np.float32)
def parejo(x, s=.25):
    k = min(int(s * SR) // 2, len(x) - 1); c = np.cumsum(np.concatenate([[0], np.pad((x * x).astype(float), k, mode='reflect')])); e = np.sqrt((c[2 * k:] - c[:-2 * k])[:len(x)] / (2 * k) + 1e-9).astype(np.float32); return x * (e.mean() / e) ** .8
def wsola(x, seg, gr=.34, sem=1):
    """alarga un tramo corto y parejo sin que se note la repetición; devuelve un lazo cerrado"""
    az = np.random.default_rng(sem); G = int(gr * SR); G = min(G, len(x) // 2); S = G // 2; n = max(3, round(seg * SR / S)); W = np.sin(np.pi * (np.arange(G) + .5) / G) ** 2; o = np.zeros((n + 2) * S, np.float32); B = min(int(.055 * SR), (len(x) - G) // 2); pa = None; ini = None; ant = 0
    for k in range(n):
        for _ in range(6):
            p = int(az.integers(B, max(B + 1, len(x) - G - B)))
            if abs(p - ant) > .08 * SR: break
        if pa is not None:
            R = x[p - B:p + B + S]; N = 1 << int(np.ceil(np.log2(len(R) + S))); c = np.fft.irfft(np.fft.rfft(R, N) * np.conj(np.fft.rfft(pa, N)), N)[:len(R) - S + 1]; q = np.cumsum(np.concatenate([[0], (R * R).astype(float)])); e = np.sqrt(q[S:] - q[:-S] + 1e-6)[:len(c)]; p = p - B + int(np.argmax(c / e))
        g = x[p:p + G]; o[k * S:k * S + G] += g * W; pa = x[p + S:p + S + S] if p + 2 * S <= len(x) else x[-S:]; ant = p
    L = n * S; y = o[:L].copy(); y[:G - S] += o[L:L + G - S]; return y
def cierra(x, s):
    k = int(s * SR); u = np.linspace(0, np.pi / 2, k); y = x[:-k].copy(); y[:k] = x[:k] * np.sin(u) + x[-k:] * np.cos(u); return y.astype(np.float32)
def rms(x, v, t=.95): y = x * (v / np.sqrt((x ** 2).mean())); return np.where(np.abs(y) > .6, np.sign(y) * (.6 + (t - .6) * np.tanh((np.abs(y) - .6) / (t - .6))), y).astype(np.float32)
def pico(x, v=.9): return (x * v / np.abs(x).max()).astype(np.float32)
def orillas(x, a=.004, b=.06): x = x.copy(); k, m = int(a * SR), min(len(x) // 2, int(b * SR)); x[:k] *= np.linspace(0, 1, k); x[-m:] *= np.linspace(1, 0, m) ** 1.5; return x
def ataca(x, um=.12, antes=.008): i = int(np.argmax(np.abs(x) > np.abs(x).max() * um)); return x[max(0, i - int(antes * SR)):]
def cuerpo(f0, f1, d, s): t = np.arange(int(s * SR)) / SR; return (np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 28)) / SR) * np.exp(-t * d)).astype(np.float32)   # golpe grave de la carrocería
def suma(a, b, g): o = np.zeros(max(len(a), len(b)), np.float32); o[:len(a)] += a; o[:len(b)] += b * g; return o
def unabocina(i, a, b, hi=7000): x = ataca(lee(i, a, b), .25); return orillas(pico(eq(x, 180, hi)), .006, .09)
# ---- motores: de un acelerón real salen 9 lazos en fase (motores.py). carro → grabación, tramos limpios, rango del tono, velocidad
ACEL = { 'sedan': (106553, [(7.7, 9.2), (9, 11.2), (11, 13.3), (13, 16)], 38, 260, 1), 'brisa': (205505, [(.8, 5.8)], 50, 130, 1), 'bambino': (176641, [(1.3, 4.2), (4.7, 9.2)], 50, 170, 1.14),
    'combi': (425842, [(2.4, 11)], 24, 120, 1), 'suv': (425383, [(6.5, 13)], 24, 220, .86), 'rayo': (232271, [(1.5, 6.2)], 60, 240, 1),
    'moto': (97159, [(1, 3.5)], 28, 80, 1.5), 'camioneta': (26814, [(3, 5.7), (6.3, 13.2)], 40, 110, .9), 'chispa': (254508, [(4.5, 8.1), (9.6, 11.9)], 40, 135, 1.12), 'vittoria': (90404, [(3.7, 6)], 48, 150, 1.25), 'cometa': (370277, [(5.4, 6.6), (7.6, 9.4), (10.6, 14)], 60, 215, 1.35) }
def MOT():
    import motores as Mo; R = {}
    for m, (i, t, lo, hi, r) in ACEL.items(): L, _ = Mo.banco(eq(lee(i), 38, 11000), SR, t, lo, hi, 4, 9, 24); R[m] = [(round(f * r, 3), rms(tono(y, r) if r != 1 else y, .2)) for f, y in L]
    return R
def efectos():
    global RPM; E = {}; lazo = lambda k, x, v=1: E.__setitem__(k, (x, 1)); una = lambda k, x: E.__setitem__(k, (x, 0))
    M = MOT(); RPM = {m: [r for r, _ in L] for m, L in M.items()}
    for m, L in M.items():
        for j, (r, x) in enumerate(L): lazo(f'm_{m}{j}', x)
    lazo('t_bus', rms(wsola(parejo(eq(lee(325809, 0, 2), 40, 5000)), 2.2), .2))
    lazo('llanta', rms(wsola(eq(lee(76804, 7.5, 9.3), 300, 10000), 4, .5), .2))
    lazo('grava', rms(cierra(parejo(eq(lee(97605, 19, 27), 90, 10000), .5), .6), .17)); lazo('rodar', rms(cierra(parejo(eq(lee(404975, 12, 18.6), 40, 7000), .5), .6), .2)); lazo('viento', rms(cierra(parejo(lee(400992, 2.8, 10.4, 'afftdn=nr=8'), .6), .8), .17))
    gotas, chorro = (rms(eq(lee(i, 1, 14), 90, 12500), .15) for i in (394792, 369492)); lazo('lluvia', rms(cierra(gotas * .5 + chorro * .5, 1.2), .15)); lazo('olas', rms(cierra(eq(lee(372020, 9, 23, 'afftdn=nr=6'), 70, 9000), 1.5), .15)); lazo('grillos', rms(cierra(eq(lee(146033, 5.5, 12, 'afftdn=nr=12'), 1500, 12000), .6), .1))
    lazo('surtidor', rms(cierra(parejo(eq(lee(94291, 5.4, 10), 60, 9000), .5), .6), .16)); una('llave', orillas(pico(ataca(eq(lee(181634, 0, 2.4), 200), .2))[:int(1.5 * SR)], .004, .25))
    lazo('gente', rms(cierra(eq(lee(263523, 4, 15), 150, 8000), 1.2), .14)); lazo('rumor', rms(cierra(parejo(eq(lee(394913, 7, 17, 'afftdn=nr=6'), 50, 5000), .8), 1.2), .14)); lazo('publico', rms(cierra(eq(lee(397434, 2, 14), 150, 9000), 1.5), .16)); lazo('sirena', rms(cierra(eq(lee(159753, 4.5, 14.5), 250, 7000), .8), .18))
    una('choque0', orillas(pico(ataca(eq(lee(346299, 3.4, 6.4), 45))), .002, .5)); una('choque1', orillas(pico(ataca(eq(lee(420356, 0, 2.3), 45), .06)), .002, .4)); una('choque2', orillas(pico(ataca(eq(lee(426021, 1.3, 3.1), 45))), .002, .5))
    una('tope', orillas(pico(suma(tono(pico(ataca(eq(lee(369051), 60, 9000), .08))[:int(.9 * SR)], .85), cuerpo(110, 48, 16, .35), .45)), .002, .18)); una('vidrio', orillas(pico(ataca(eq(lee(233606, 0, 2), 500))), .002, .3))
    una('puerta', orillas(pico(ataca(lee(369051, 0, 1.3), .05)), .003, .2)); una('puerta2', orillas(pico(ataca(lee(335092, 0, 1.6), .05)), .003, .2))
    una('arr_v8', orillas(pico(eq(lee(433584, 1, 4.6), 45)), .05, 1)); una('arr_gt', orillas(pico(eq(lee(26184, 0, 3.6), 45)), .05, 1.2)); una('arranca', orillas(pico(eq(lee(387674, 0, 3.4), 60)), .05, .8))
    una('boc_sedan', unabocina(322130, 0, 1)); una('boc_brisa', unabocina(125520, 0, .9)); una('boc_bambino', unabocina(170243, 0, .45)); una('boc_combi', unabocina(179861, 0, 1.3)); una('boc_suv', unabocina(175844, 0, 1)); una('boc_rayo', unabocina(431841, 0, 1)); una('boc_bus', unabocina(141273, 0, 1.3, 3500))
    una('moneda', orillas(pico(ataca(eq(lee(223341, 0, 1.2), 600))), .002, .2)); una('pop', orillas(pico(ataca(lee(385935, .1, .5), .3)), .002, .1)); una('trueno0', orillas(pico(ataca(lee(414050, 0, 9), .45)), .02, 2.5)); una('trueno1', orillas(pico(ataca(lee(253953, 0, 8), .1)), .02, 2.5))
    una('gaviota0', orillas(pico(ataca(eq(lee(379086, 0, 3), 500), .2)), .02, .4)); una('gaviota1', orillas(pico(ataca(eq(lee(174888, 3.7, 7), 500), .2)), .02, .4)); una('pajaro0', orillas(pico(ataca(eq(lee(189524, 0, 4.4, 'afftdn=nr=8'), 900), .2)), .02, .4)); una('pajaro1', orillas(pico(ataca(eq(lee(189521, 0, 3.6, 'afftdn=nr=8'), 900), .2)), .02, .4))
    una('campana0', orillas(pico(ataca(eq(lee(394657, 5, 10.5, 'afftdn=nr=10'), 120), .15)), .004, 1.8)); una('campana1', orillas(pico(ataca(eq(lee(55044, 5.5, 11, 'afftdn=nr=10'), 120), .15)), .004, 1.8)); una('vitores', orillas(pico(lee(397435, 10, 15.5)), .15, 1.5))
    if MUS:
        for k in ('gana', 'podio', 'nivel', 'bien', 'vibra'): x = np.fromfile(f'{MUS}/{k}.raw', np.float32).reshape(-1, 2).mean(1); una(k, pico(np.interp(np.arange(int(len(x) * SR / 44100)) * 44100 / SR, np.arange(len(x)), x).astype(np.float32)))
    return E
def mp3(x, sr, kb, ch=1): return subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', str(ch), '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{kb}k', '-f', 'mp3', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
b64 = lambda b: base64.b64encode(b).decode()
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(SA, exist_ok=True); E = efectos(); P = int(.2 * SR); os.makedirs(SA + '/../oir', exist_ok=True) if os.environ.get('OIR') else None
    def una(kv):
        k, (x, l) = kv; f = [x.astype(np.float32)]
        if os.environ.get('OIR'): (np.tile(x, max(1, int(np.ceil(5 * SR / len(x))))) if l else x).astype(np.float32).tofile(os.environ['OIR'] + f'/{k}.f32')
        y = np.concatenate([np.resize(x[-P:], P), x, np.resize(x, P)]) if l else x; return k, [round(len(x) / SR, 6) if l else 0, b64(mp3(y, SR, 72 if k.startswith('m_') else 64))]
    R = dict(ThreadPoolExecutor(4).map(una, E.items()))
    open(SA + '/efectos.js', 'w').write('// Generado por tools/audios.py: no editar a mano\n(globalThis.TM = globalThis.TM || {}).AUD = ' + json.dumps({'sr': SR, 'rpm': RPM, 's': R}, separators=(',', ':')) + ';\n'); print('efectos', len(R), round(os.path.getsize(SA + '/efectos.js') / 1e6, 2), 'MB')
    for k in 'miami paris roma andes pista tokio casa'.split() if MUS else []:
        x = np.fromfile(f'{MUS}/{k}.raw', np.float32).reshape(-1, 2); p = int(.2 * 44100); y = np.concatenate([x[-p:], x, x[:p]]); open(f'{SA}/r_{k}.js', 'w').write(f'// Generado por tools/audios.py\n(TM.MUS = TM.MUS || {{}}).{k} = [{len(x) / 44100:.6f},"{b64(mp3(y, 44100, 96, 2))}"];\n')
    if VOZ and os.path.exists(VOZ + '/indice.json'):
        I = json.load(open(VOZ + '/indice.json')); D = {k: b64(open(f'{VOZ}/{v}.mp3', 'rb').read()) for k, v in I.items()}; lo = {k: v for k, v in D.items() if k.startswith('Lola|')}
        open(SA + '/voz_lola.js', 'w').write('// Generado por tools/audios.py\nObject.assign(TM.VOZ = TM.VOZ || {}, ' + json.dumps(lo, ensure_ascii=False, separators=(',', ':')) + ');\n'); open(SA + '/voces.js', 'w').write('// Generado por tools/audios.py\nObject.assign(TM.VOZ = TM.VOZ || {}, ' + json.dumps({k: v for k, v in D.items() if k not in lo}, ensure_ascii=False, separators=(',', ':')) + ');\n')
    if FI:
        J = {}; [J.update(json.load(open(f))) for f in FI.split(',')]; C = []
        for i in sorted({str(k[0]) for k in lee.m}): v = J[i]; li = v['license']; assert 'publicdomain' in li or '/by/' in li, i; C.append([v['title'], v['uploader'], int(i), 'CC0' if 'publicdomain' in li else 'CC BY 3.0'])
        open(SA + '/creditos.js', 'w').write('// Generado por tools/audios.py: autores de las grabaciones (freesound.org)\nTM.CREDITOS = ' + json.dumps(C, ensure_ascii=False, separators=(',', ':')) + ';\n'); print(len(C), 'grabaciones,', sum(c[3] != 'CC0' for c in C), 'piden crédito')
