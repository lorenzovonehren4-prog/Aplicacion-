# Música grabada por músicos (CC0) montada sobre la historia. motor/musica/*.ogg + catalogo.json (lo arma herramientas/musica_catalogo.py).
#   monta(d, total, cortes, giro) -> (N,2), descripción.  Estructura: TEMA (gancho y explicación) → MISTERIO (dos escenas antes del secreto) → silencio → TEMA 2 o lo mejor del tema (revelación y final).
# La pieza se elige por ánimo y lugar de la historia; «musica» en herramientas/musica.json manda: "y30": ["acordeon1","misterio2","acordeon1"] o un estilo suelto.
import os, json, numpy as np, soundfile as sf
from scipy import signal
SR = 44100; M = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musica')
def catalogo():
    f = M + '/catalogo.json'; return json.load(open(f)) if os.path.exists(f) else {}
# estilo -> (lugares preferidos, ánimos del tema, ánimos del misterio)
EST = dict(comico=(['neutro', 'frances', 'clasico', 'jazz'], ['comico', 'curioso']), marino=(['frances', 'celta', 'neutro'], ['festivo', 'aventura', 'curioso']), intriga=(['neutro', 'jazz', 'clasico'], ['misterio', 'curioso', 'tension']), swing=(['jazz', 'country'], ['festivo', 'comico', 'curioso']), andino=(['andino', 'latino'], ['festivo', 'aventura', 'curioso', 'tranquilo']),
           oriental=(['oriental'], ['curioso', 'aventura', 'tranquilo', 'triste', 'misterio']), desierto=(['arabe', 'india'], ['aventura', 'curioso', 'misterio', 'festivo']), medieval=(['medieval', 'celta'], ['festivo', 'curioso', 'aventura', 'tranquilo']), epico=(['neutro', 'clasico'], ['epico', 'aventura', 'tension']), emotivo=(['neutro', 'clasico'], ['esperanza', 'triste', 'tranquilo']))
def puntos(c, L, A, h):
    a = c.get('animo', []); return sum(3 - i for i, x in enumerate(A[:3]) if x in a) + (4 if c['lugar'] in L[:1] else 2.5 if c['lugar'] in L else 0) + c['nota'] * .8 + ((h * 7919 + sum(map(ord, c['id']))) % 97) / 97 * 1.6
def elige(est, h, giro_frac=.7):
    C = catalogo(); L, A = EST[est]; V = sorted(C.values(), key=lambda c: -puntos(c, L, A, h)); t = V[0]
    m = sorted([c for c in C.values() if c['id'] != t['id'] and ('misterio' in c['animo'] or 'tension' in c['animo'])], key=lambda c: -puntos(c, L + ['neutro'], ['misterio', 'tension', 'curioso'], h))[0]
    return [t['id'], m['id'], t['id']]
def golpes(x):  # instantes donde la pieza ataca fuerte: ahí empieza cada tramo, para que el corte caiga en un tiempo fuerte
    e = np.abs(x).mean(1); h = 441; r = np.sqrt(np.convolve(e[:len(e) // h * h].reshape(-1, h).max(1) ** 2, np.ones(3) / 3, 'same')); d = np.maximum(0, r - np.r_[np.zeros(4), r[:-4]]); return d, h / SR
def tramo(p, desde, dur, usado=0):
    """dur segundos de la pieza p empezando en un ataque claro cerca de «desde»; si se acaba, vuelve a empezar en otro ataque con fundido."""
    x, r = sf.read(f'{M}/{p}.ogg'); x = x if x.ndim > 1 else np.stack([x, x], 1); assert r == SR
    d, u = golpes(x); a = int(max(0, desde - .2) / u); w = d[a:a + int(2.2 / u)]; i = int((a + int(np.argmax(w > w.max() * .6))) * u * SR) if len(w) else 0; i = max(0, i - 300); n = int(dur * SR); y = x[i:i + n].copy()
    while len(y) < n:  # sigue desde el principio con 1 s de fundido
        f = min(SR, len(y)); z = x[:n - len(y) + f]; k = np.linspace(0, 1, f)[:, None]; y[-f:] = y[-f:] * np.sqrt(1 - k) + z[:f] * np.sqrt(k); y = np.vstack([y, z[f:]])
        if len(z) <= f: y = np.vstack([y, np.zeros((n - len(y), 2))]); break
    return y / (np.sqrt((y ** 2).mean()) + 1e-9) * .1
def iguala(x):  # volumen parejo: la música no sube y baja sola debajo de la voz
    e = signal.sosfiltfilt(signal.butter(1, .7, fs=SR, output='sos'), (x ** 2).mean(1)); return x * np.clip(.1 / np.sqrt(np.maximum(e, 1e-6)), .5, 2)[:, None]
def monta(d, total, cortes, giro, est, forzado=None):
    C = catalogo(); h = sum(map(ord, os.path.basename(os.path.normpath(d)))); T, Mi, F = forzado or elige(est, h); N = int(total * SR); out = np.zeros((N + SR, 2)); P = [0] + sorted(cortes)
    k = min(range(len(P)), key=lambda i: abs(P[i] - giro)); giro = P[k]; mis = P[max(1, k - 2)] if k >= 3 else giro
    if giro - mis > 11: mis = P[max(1, k - 1)]
    def pon(y, t, ent, sal):
        a, b = int(ent * SR), int(sal * SR); y = iguala(y); y[:a] *= np.linspace(0, 1, a)[:, None] ** .5; y[-b:] *= np.linspace(1, 0, b)[:, None]; i = int(t * SR); y = y[:len(out) - i]; out[i:i + len(y)] += y
    dT = C[T].get('desde', 0); pon(tramo(T, dT, mis + .25), 0, .01, .35)
    if giro > mis: pon(tramo(Mi, C[Mi].get('desde', 0), giro - mis - .45) * .85, mis, .08, .3)
    dF = C[F].get('desde', 0) + (0 if F != T else 0); pon(tramo(F, dF, total - giro - .05) * 1.1, giro, .005, .9)
    return out[:N], f'{est}: {T} ({mis:.0f}s) → {Mi} → {F} ({giro:.0f}s)'
