# Quita o recorta frases de un episodio ya narrado, sin volver a grabar la voz: python3 herramientas/recorta.py cortes.json
# cortes.json: {"v14-gandhi-sal": {"orden": [0, [1,7], 2, 3], "big": {"1": "1930"}}}
#   orden: frases que quedan y en qué orden; [k,n] = la frase k sin sus n primeras palabras. big: rótulo por número ORIGINAL de frase.
# Cambia la ficha, voz/sN.wav y guion.json (tiempos por palabra). Después: gen3d.py y la preparación normal.
import json, re, sys, glob, os, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
J = json.load(open(sys.argv[1])); F = {f: open(f).read() for f in glob.glob('herramientas/fichas3d/*.py')}
for d, c in J.items():
    f = next(f for f in F if f"EP('{d}'" in F[f]); s = F[f]; a = s.index(f"EP('{d}'"); b = s.index('\n])', a); L = s[a:b].split('\n')
    E = [i for i, l in enumerate(L) if re.match(r'\s*\("', l)]; cab = L[:E[0]]; esc = [L[i] for i in E]
    g = json.load(open(d + '/guion.json')); assert len(g) == len(esc), (d, len(g), len(esc))
    V = [sf.read(f'{d}/voz/s{k}.wav') for k in range(len(g))]; nl, ng, nv = [], [], []
    for j, it in enumerate(c['orden']):
        k, n = it if isinstance(it, list) else (it, 0); l, q, (x, sr) = esc[k], dict(g[k]), V[k]; q['id'] = f's{j}'
        if n:
            W = q['t'].split(); assert len(q['pal']) == len(W), (d, k, 'palabras')
            p = q['pal'][n]; i0 = int(max(q['pal'][n - 1] + .05, p - .22) * sr); i1 = int((p + .03) * sr); w = int(.012 * sr)
            e = np.convolve(np.abs(x[i0:i1 + w]), np.ones(w) / w, 'valid'); m = i0 + int(np.argmin(e)) + w // 2; t0 = m / sr
            x = x[m:].copy(); r = int(.012 * sr); x[:r] *= np.linspace(0, 1, r)
            t = ' '.join(W[n:]); t = t[0].upper() + t[1:]; assert q['t'] in l; l = l.replace(q['t'], t, 1); print(d, k, '→', t, '| ruido en el corte %.4f' % e.min())
            q.update(t=t, pal=[round(max(0, z - t0), 3) for z in q['pal'][n:]], dur=round(q['dur'] - t0, 3))
        B = c.get('big', {}).get(str(k))
        if B is not None:
            u = re.match(r"(.*?',\s*'[^']*',\s*'[^']*',\s*'[^']*',\s*')([^']*)('.*)", l); m = list(re.finditer(r"'[^']*'", l[l.rindex('",') :])); o = l.rindex('",'); z = m[4]; l = l[:o + z.start()] + f"'{B}'" + l[o + z.end():]
        nl.append(l); ng.append(q); nv.append((x, sr))
    for k in range(len(g)): os.remove(f'{d}/voz/s{k}.wav')
    for j, (x, sr) in enumerate(nv): sf.write(f'{d}/voz/s{j}.wav', x, sr)
    json.dump(ng, open(d + '/guion.json', 'w'), ensure_ascii=False, indent=1); F[f] = s[:a] + '\n'.join(cab + nl) + s[b:]; print(d, len(g), '→', len(ng), 'frases,', round(sum(q['dur'] for q in ng), 1), 's')
for f, s in F.items(): open(f, 'w').write(s)
