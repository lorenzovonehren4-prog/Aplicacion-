#!/usr/bin/env python3
"""reescribe.py <textos.json>: cambia el texto narrado de las fichas sin tocar escenas, sonidos ni objetos.
textos.json = {"y10-magdeburgo": ["frase 1", "frase 2", …], …}; exige el mismo número de frases."""
import re, sys, json, glob
N = json.load(open(sys.argv[1])); F = {f: open(f).read() for f in glob.glob('herramientas/fichas3d/*.py')}; tocadas = set()
for e, T in N.items():
    f = [k for k, s in F.items() if "EP('" + e + "'" in s]; assert len(f) == 1, (e, f); f = f[0]; s = F[f]
    a = s.index("EP('" + e + "'"); b = s.find("\nEP('", a + 5); b = len(s) if b < 0 else b
    assert not any('"' in t for t in T), e
    k = iter(T); n = len(re.findall(r'^ ?\("[^"]*"', s[a:b], re.M)); assert n == len(T), (e, 'frases', n, len(T))
    F[f] = s[:a] + re.sub(r'^( ?)\("[^"]*"', lambda m: m[1] + '("' + next(k) + '"', s[a:b], flags=re.M) + s[b:]; tocadas.add(f)
    print(e, n, 'frases', sum(len(re.sub(r'\W', '', t)) for t in T), 'letras')
for f in tocadas: open(f, 'w').write(F[f])
print(*sorted(tocadas))
