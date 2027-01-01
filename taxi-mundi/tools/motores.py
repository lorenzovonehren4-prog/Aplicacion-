# De un acelerón grabado a varios lazos de motor, uno por cada punto de revoluciones.
#  1. sigue(): encuentra el tono de las explosiones en cada instante (Viterbi sobre suma armónica).
#  2. marcas(): pone una marca por ciclo del motor, afinada por correlación con el ciclo anterior.
#  3. lazo(): arma un lazo cerrado con C ciclos reales tomados cerca de esas revoluciones, siempre en fase.
# Como todos los lazos de un carro tienen los mismos ciclos, al mezclarlos en el juego las explosiones coinciden.
import numpy as np
def sigue(x, sr, lo, hi, paso=.01):
    """tono por instante; lo/hi acotan la búsqueda para no saltar de octava"""
    r = 8000; x = np.interp(np.arange(int(len(x) * r / sr)) * sr / r, np.arange(len(x)), x); n = 1600; hop = int(paso * r); x = np.pad(x, n // 2); i = np.arange(0, len(x) - n, hop)[:, None] + np.arange(n); P = np.log(np.abs(np.fft.rfft(x[i] * np.hanning(n), 16384)) + 1e-4); k = 121; c = np.cumsum(np.pad(P, ((0, 0), (k // 2 + 1, k // 2)), mode='edge'), 1); P = np.clip(P - (c[:, k:] - c[:, :-k]) / k, -1, 3)
    N = 400; f = np.exp(np.linspace(np.log(lo), np.log(hi), N)); H = np.arange(1, 7); w = .8 ** (H - 1); M = (P[:, np.clip(np.round(f[:, None] * H * 16384 / r).astype(int), 0, P.shape[1] - 1)] * w).sum(2) / w.sum(); D = M[0].copy(); R = 6; B = np.zeros((len(M), N), int); pen = np.abs(np.arange(-R, R + 1)) * .03
    for t in range(1, len(M)):
        E = np.pad(D, R, constant_values=-9e9); Q = np.stack([E[R - r:R - r + N] - p for r, p in zip(range(-R, R + 1), pen)]); q = Q.argmax(0); D = Q.max(0) + M[t]; B[t] = np.clip(np.arange(N) - (q - R), 0, N - 1)
    j = int(D.argmax()); o = np.zeros(len(M), int)
    for t in range(len(M) - 1, -1, -1): o[t] = j; j = B[t][j]
    g = np.log(f[o]); k = np.hanning(9); g = np.convolve(np.pad(g, 4, mode='edge'), k / k.sum(), 'valid'); return np.exp(g), M[np.arange(len(M)), o]
def marcas(x, sr, f, n, paso=.01):
    """(posición, tono local) de cada ciclo de n explosiones"""
    F = lambda p: float(np.interp(p / sr / paso, np.arange(len(f)), f)); S = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / sr); y = np.fft.irfft(S / (1 + (q / 500) ** 4), len(x)); p = .06 * sr; L = []; ant = None
    while True:
        u = F(p); T = sr / u; W = int(T * n * .5); a = int(p)
        if a + W + int(T) >= len(x) or a - W < 0:
            if a + W + int(T) >= len(x): break
            p += T; continue
        if ant is not None:
            z = y[int(ant[0]) - W0:int(ant[0]) + W0]; s = ant[1] / u; B = int(T * .3); d = np.arange(-B, B + 1); g = np.interp(np.arange(-W, W) / s + W0, np.arange(len(z)), z); best = [np.dot(g, y[a + k - W:a + k + W]) / (np.linalg.norm(y[a + k - W:a + k + W]) + 1e-6) if a + k - W >= 0 and a + k + W < len(y) else -9 for k in d]; a += int(d[int(np.argmax(best))])
        L.append((a, u)); ant = (a, u); W0 = W; p = a + T * n
    return L
def lazo(x, sr, L, fi, n, C, ancho=.1, sem=1):
    """C ciclos a fi explosiones por segundo, con ciclos reales de tono parecido; cierra solo porque se arma en círculo"""
    az = np.random.default_rng(sem); Tc = n / fi * sr; N = int(round(C * Tc)); Tc = N / C; m = max(1, int(np.ceil(.055 * sr / Tc))); m = next(k for k in range(m, C + 1) if C % k == 0); hop = m * Tc; G = int(hop); P = np.array([p for p, _ in L]); U = np.array([u for _, u in L]); d = np.abs(np.log(U / fi)); bien = lambda i, t: P[i] - hop * U.mean() * 0 - G * fi / U[i] * 1.06 > 0 and P[i] + G * fi / U[i] * 1.06 + 2 < len(x)
    while True:
        K = [i for i in range(len(L)) if d[i] < ancho and bien(i, 0)]
        if len(K) >= 5 or ancho > .5: break
        ancho *= 1.25
    o = np.zeros(N); w = .5 + .5 * np.cos(np.pi * np.arange(-G, G + 1) / hop); X = np.arange(len(x)); ult = []; cola = None
    for k in range(C // m):
        mejor = None
        for i in (az.permutation(K)[:7] if len(K) > 1 else K):
            if i in ult[-min(3, len(K) - 1):]: continue
            g = np.interp(P[i] + np.arange(-G, G + 1) * fi / U[i], X, x); c = 0 if cola is None else np.dot(cola, g[:G + 1]) / (np.linalg.norm(cola) * np.linalg.norm(g[:G + 1]) + 1e-6)
            if mejor is None or c > mejor[0]: mejor = (c, i, g)
        _, i, g = mejor; ult.append(i); cola = g[G:]; np.add.at(o, (int(round(k * hop)) + np.arange(-G, G + 1)) % N, g * w)
    return o.astype(np.float32), C * n / (N / sr)
def banco(x, sr, tramos, lo, hi, n, puntos, C, **k):
    """tramos [(desde, hasta)] limpios de la grabación; puntos: cuántas revoluciones distintas"""
    T = []; f0 = []
    for a, b in tramos: s = x[int(a * sr):int(b * sr)]; f, m = sigue(s, sr, lo, hi); T.append((s, marcas(s, sr, f, n))); f0.append((round(float(f.min()), 1), round(float(f.max()), 1), round(float(m.mean()), 2)))
    X = np.concatenate([s for s, _ in T]); L = []; o = 0
    for s, M in T: L += [(p + o, u) for p, u in M]; o += len(s)
    U = np.array([u for _, u in L]); a, b = np.percentile(U, 1.5), np.percentile(U, 98.5); return [lazo(X, sr, L, fi, n, C, sem=j + 1, **k)[::-1] for j, fi in enumerate(np.geomspace(a, b, puntos))], f0
