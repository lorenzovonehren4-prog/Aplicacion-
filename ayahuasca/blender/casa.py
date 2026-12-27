# Levanta la casona en Blender a partir de plano.json, hornea la luz con Cycles y la exporta para la web.
# Uso: python blender/casa.py <carpeta de trabajo> <salida> [--fotos 24 --cuarto barra,palos --ancho 640] [--reves] | [--muestras N] [--mapa N]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import muebles as mu, cocina, bmesh, zlib, colorsys
from mathutils.geometry import tessellate_polygon
from scipy import ndimage as nd
MAD, HI, BL = 'madera:#a0572f', 'laca:#17181a', 'pintura:#efe9dc'
# ---------- arquitectura (luz en mapa) ----------
ARQ = []
def tri(a, b, c, n, mat=None):
    a, b, c = Vector(a), Vector(b), Vector(c)
    if (b-a).cross(c-a).dot(Vector(n)) < 0: b, c = c, b
    ARQ.append((a, b, c, Vector(n), mat))
def cuad(p, n, mat=None): tri(p[0], p[1], p[2], n, mat); tri(p[0], p[2], p[3], n, mat)
def hoz(c, z, n, mat): x0, y0, x1, y1 = c; cuad([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], (0, 0, n), mat)
def contorno(v):
    w, h, z = v['w']/2, v['h'], v['z']
    if v['tipo'] == 'oculo': return [(math.cos(i*math.pi/12)*w, z+h/2+math.sin(i*math.pi/12)*w) for i in range(24)]
    if v.get('forma') == 'palos': a, l = v['ancho']/2, v['alfeizar']; return [(-w, z), (w, z), (w, l), (a, l), (a, h), (-a, h), (-a, l), (-w, l)]
    return [(-w, z), (w, z), (w, z+h), (-w, z+h)]
def base(m): a, b = Vector((*m['de'], 0)), Vector((*m['a'], 0)); L = (b-a).length; u = (b-a)/L; return a, u, Vector((-u.y, u.x, 0)), L
for m in P['muros']:
    a, u, n, L = base(m); z0, z1 = -.05, m['alto']; e = T/2; e0, e1 = [0 if any(x is not m and p in (x['de'], x['a']) and abs(base(x)[1].dot(u)) > .9 for x in P['muros']) else e-.006 for p in (m['de'], m['a'])]   # si el muro sigue derecho no se encima
    cont = [[Vector((-e0, z0, 0)), Vector((L+e1, z0, 0)), Vector((L+e1, z1, 0)), Vector((-e0, z1, 0))]]+[[Vector((v['en']+x, y, 0)) for x, y in contorno(v)] for v in m['vanos']]
    pts = [p for c in cont for p in c]; al = lambda p, k: a+u*p.x+Vector((0, 0, p.y))+n*(e*k)
    for t in tessellate_polygon(cont):
        for k in (1, -1): tri(*[al(pts[i], k) for i in t], n*k)
    for c, v in zip(cont[1:], m['vanos']):
        for i in range(len(c)):
            p, q = c[i], c[(i+1) % len(c)]; ed = q-p
            if abs(p.y)+abs(q.y) < 1e-6: continue   # el piso ya pasa por ahí
            no = Vector((-ed.y, ed.x, 0)); cuad([al(p, 1), al(q, 1), al(q, -1), al(p, -1)], u*no.x+Vector((0, 0, no.y)), BL if v.get('forma') else 'pared:#cfc4b4' if v['tipo'] == 'oculo' or v['w'] > 3 else MAD)
OSC, ROJ = '#7a4c39', '#a95c40'
for c in C:
    if c['id'] in ('jardin', 'patio'): continue
    for b in c.get('partes', [c['caja']]): hoz(b, 0, 1, 'pintura:#b3aca1' if c.get('vacio') else 'terracota' if c['id'] == 'cocina' else 'duelas:'+(ROJ if c['id'] == 'mascaras' else '#8a5236' if c.get('aire') or c['id'] == 'galeria' else OSC)); hoz(b, c['z'][1], -1, 'pintura:#f3eee3' if c['id'] != 'balcon' else 'madera:#8a5a3a')
FAC = 'pared:#dba04a'
hoz((-14.2, -16, 14.2, -2.7), -2.4, 1, 'pasto'); hoz((-14.2, 22.2, 15.5, 28), -2.4, 1, 'terracota'); hoz((12.8, 14, 15.5, 22.2), -2.4, 1, 'terracota')
F0 = -2.975; cuad([(-10.975, F0, -2.45), (12.825, F0, -2.45), (12.825, F0, 0), (-10.975, F0, 0)], (0, -1, 0), 'pared:#b9782e'); cuad([(-14.2, 22.2, -2.45), (12.825, 22.2, -2.45), (12.825, 22.2, 0), (-14.2, 22.2, 0)], (0, 1, 0), FAC); cuad([(12.825, 14, -2.45), (12.825, 22.4, -2.45), (12.825, 22.4, 0), (12.825, 14, 0)], (1, 0, 0), FAC)
cuad([(-10.975, F0, 4.25), (12.825, F0, 4.25), (12.825, F0, 5.2), (-10.975, F0, 5.2)], (0, -1, 0), FAC); cuad([(-4.75, F0, 3.95), (4.75, F0, 3.95), (4.75, F0, 4.25), (-4.75, F0, 4.25)], (0, -1, 0), FAC); cuad([(-4.75, F0, 3.95), (4.75, F0, 3.95), (4.75, F0+.4, 3.95), (-4.75, F0+.4, 3.95)], (0, 0, -1), BL); cuad([(-4.75, F0+.4, 4.3), (4.75, F0+.4, 4.3), (4.75, F0+.4, 3.95), (-4.75, F0+.4, 3.95)], (0, 1, 0), BL)
for x0, x1 in ((-14.2, -10.975), (12.825, 14.2)): cuad([(x0, -2.9, -2.45), (x1, -2.9, -2.45), (x1, -2.9, .4), (x0, -2.9, .4)], (0, -1, 0), 'pared:#c9b089')
for s in (-1, 1): cuad([(s*14.2, -16, -2.45), (s*14.2, -2.9, -2.45), (s*14.2, -2.9, .4), (s*14.2, -16, .4)], (-s, 0, 0), 'pared:#c9b089')
curva = lambda x: .55+1.5/(1+math.exp((x+9.4)*1.6))   # el muro amarillo del fondo sube en curva
for i in range(28): x0, x1 = -14.2+i*29.7/28, -14.2+(i+1)*29.7/28; cuad([(x0, 28, -2.45), (x1, 28, -2.45), (x1, 28, curva(x1)), (x0, 28, curva(x0))], (0, -1, 0), 'pared:#e0a848'); [mu.plano('patio', BL, p) for p in ([(x0, 27.88, curva(x0)), (x1, 27.88, curva(x1)), (x1, 27.88, curva(x1)+.12), (x0, 27.88, curva(x0)+.12)], [(x0, 27.88, curva(x0)+.12), (x1, 27.88, curva(x1)+.12), (x1, 28.1, curva(x1)+.12), (x0, 28.1, curva(x0)+.12)])]
cuad([(-14.2, 22.2, -2.45), (-14.2, 28, -2.45), (-14.2, 28, 2), (-14.2, 22.2, 2)], (1, 0, 0), 'pared:#e0a848'); cuad([(15.5, 14, -2.45), (15.5, 28, -2.45), (15.5, 28, 3.2), (15.5, 14, 3.2)], (-1, 0, 0), 'pared:#e0a848')
cuad([(-14.42, 28.4, -1), (15.7, 28.4, -1), (15.7, 28.4, 3.4), (-14.42, 28.4, 3.4)], (0, -1, 0), 'pared:#a9abb3')

# ---------- color de cada pared, como en las fotos ----------
def pared(q, x, y, z, nx, ny):
    if q == 'trepador': return '#8f4622' if nx < -.5 or (ny < -.5 and x > -7.75) or (ny > .5 and x > -6.6) else '#bb3c6c'
    if q == 'palos': return '#1b5140' if nx < -.5 or x > -7.75 else '#2b3658'
    if q == 'vitrinas': return '#232226' if abs(nx) > .5 else '#c08a4c'
    if q == 'cocina' and z < 2.1: return 'azulejo:#f2efe6'
    if q == 'galeria' and abs(nx) > .5: return '#7d1f33'
    return dict(botellas='#3c393d', mascaras='#29282a', barra='#ece2d0', pasocina='#ece2d0', pasmasc='#ece2d0', cocina='#ece4d2').get(q, '#d9d3c8' if CU[q].get('vacio') else '#dba04a')

# ---------- puertas, ventanas y molduras ----------
def corridas(m, k, z=1):   # tramos de cada muro que dan a un mismo cuarto
    a, u, n, L = base(m); r = []; N = max(2, int(L/.05))
    for i in range(N+1):
        s = L*i/N; p = a+u*s+n*k*(T/2+.08); q = cuarto(p.x, p.y, z)
        if r and r[-1][2] == q: r[-1][1] = s
        else: r.append([s, s, q])
    return [x for x in r if x[2] and x[1]-x[0] > .1]
ZOC, CORN = [(.03, 0), (.03, .2), (.018, .235), (0, .24)], [(0, -.16), (.03, -.15), (.05, -.07), (.1, -.03), (.12, 0)]
PRIO = ['botellas', 'vitrinas', 'trepador', 'mascaras', 'palos', 'barra', 'pasocina', 'pasmasc', 'cocina']
for m in P['muros']:
    a, u, n, L = base(m); o = lambda s, d, z: tuple(a+u*s+n*d+Vector((0, 0, z))); lado = {}
    for k in (1, -1):
        d = (n.x*k, n.y*k); pt = lambda s: tuple((a+u*s+n*k*T/2)[:2])
        for s0, s1, q in corridas(m, k):
            if q in ('patio', 'jardin'): continue
            hu = sorted((v['en']-v['w']/2-.17, v['en']+v['w']/2+.17) for v in m['vanos'] if v['z'] < .1); s = s0; vac = CU[q].get('vacio')
            for h0, h1 in hu+[(s1, s1)]:
                e = min(h0, s1)
                if e-s > .06: moldura(q, 'pintura:#c9c3b8' if vac else MAD, pt(s), pt(e), d, ZOC, 0)
                s = max(s, h1)
            z = min(CU[q]['z'][1], m['alto']); moldura(q, BL, pt(s0), pt(s1), d, CORN, z)
    for v in m['vanos']:
        s, w, h, z, t = v['en'], v['w'], v['h'], v['z'], v['tipo']; q2 = {}
        for k in (1, -1): p = a+u*s+n*k*(T/2+.3); q2[k] = cuarto(p.x, p.y, 1)
        if t == 'oculo':
            q2 = {k: cuarto(*(a+u*s+n*k*(T/2+.3))[:2], z+.4) for k in (1, -1)}; q = 'barra'; k = 1 if q2[1] == 'barra' else -1; c = z+h/2
            plano(q, 'roseton', [o(s-k*w/2*1.05, k*.08, c-w/2*1.05), o(s+k*w/2*1.05, k*.08, c-w/2*1.05), o(s+k*w/2*1.05, k*.08, c+w/2*1.05), o(s-k*w/2*1.05, k*.08, c+w/2*1.05)]); plano(q, 'luz:#2c3f73', [o(s-w/2, k*.02, c-w/2), o(s+w/2, k*.02, c-w/2), o(s+w/2, k*.02, c+w/2), o(s-w/2, k*.02, c+w/2)]); tubo(q, 'madera:#5a3220', [o(s+math.cos(b)*w/2, k*T/2, c+math.sin(b)*w/2) for b in np.linspace(0, 2*math.pi, 29)], .035, 6); continue
        for k in (1, -1):
            q = q2[k]
            if not q: continue
            mc = 'pintura:#c9c3b8' if CU[q].get('vacio') and t == 'paso' else MAD; f = k*T/2; W2, z1 = w/2, z+h
            if v.get('forma') == 'palos':
                mc, W2, A2, al_ = BL, w/2, v['ancho']/2, v['alfeizar']
                for i in (-1, 1): caja(q, mc, o(s+i*A2, f, al_-.1), o(s+i*(A2+.13), f+k*.05, h+.13)); caja(q, mc, o(s+i*W2, f, 0), o(s+i*(W2+.1), f+k*.04, al_)); caja(q, mc, o(s+i*(W2-.02), f, al_-.09), o(s+i*(A2+.13), f+k*.07, al_+.02)); caja(q, MAD, o(s+i*(W2+.1), f, 0), o(s+i*(A2+.2), f+k*.03, .22))
                caja(q, mc, o(s-A2-.13, f, h), o(s+A2+.13, f+k*.05, h+.13)); caja(q, mc, o(s-A2-.16, f, h+.13), o(s+A2+.16, f+k*.075, h+.17)); continue
            for i in (-1, 1): caja(q, mc, o(s+i*(W2+.055), f, z), o(s+i*(W2+.135), f+k*.035, z1+.135)); caja(q, mc, o(s+i*W2, f, z), o(s+i*(W2+.055), f+k*.06, z1+.055)); caja(q, mc, o(s+i*(W2+.135), f, z), o(s+i*(W2+.17), f+k*.055, z1+.17))
            caja(q, mc, o(s-W2-.055, f, z1+.055), o(s+W2+.055, f+k*.035, z1+.135)); caja(q, mc, o(s-W2, f, z1), o(s+W2, f+k*.06, z1+.055)); caja(q, mc, o(s-W2-.135, f, z1+.135), o(s+W2+.135, f+k*.055, z1+.17))
            if z > .1: caja(q, mc, o(s-W2-.2, f, z-.07), o(s+W2+.2, f+k*.09, z)); caja(q, mc, o(s-W2-.15, f, z-.2), o(s+W2+.15, f+k*.03, z-.07))
        if z < .1 and w < 3 and t != 'balcon': caja(min((x for x in q2.values() if x), key=lambda x: PRIO.index(x) if x in PRIO else 9), 'madera:#5e3320', o(s-w/2, -T/2-.02, 0), o(s+w/2, T/2+.02, .014), .4)
        qs = [q for q in q2.values() if q]; q = min(qs, key=lambda x: PRIO.index(x) if x in PRIO else 9); k = 1 if q2[1] == q else -1; zt = z+h-.7
        if v.get('forma') == 'palos':
            cs = ['#8d8f92', '#b08a2c', '#5c1f30', '#23423a', '#a9a59b', '#3a3a3e', '#7d6a2e']; A2, al_ = v['ancho']/2, v['alfeizar']
            for g, x0, x1 in ((0, -A2+.15, -w/2-.12), (1, w/2+.12, A2-.15)):
                for i in range(13):
                    f0, f1, am = rng.uniform(0, 6), rng.uniform(1.2, 2), rng.uniform(.06, .13); xx = x0+(x1-x0)*(i+.5)/13; X = lambda t: xx+am*math.sin(f0+t*f1*math.pi)*min(1, 4*t, 4*(1-t))+(rng.uniform(-.02, .02) if 0 else 0); yy = rng.uniform(-.14, .14)
                    ps = [o(s+X(t), yy+.05*math.sin(f0*2+t*5)*min(1, 4*t, 4*(1-t)), al_+(h-al_)*t) for t in np.linspace(0, 1, 15)]; c = 'laca:'+cs[int(rng.integers(7))]; tubo('palos' if yy*n.y > 0 else 'trepador', c, ps, .017, 6)
                    for zz, zs in ((al_, .02), (h-.03, .03)): torno('palos', c, o(s+xx, yy, zz), [(0, zs), (.04, zs), (.04, 0)], 7)
            continue
        if t == 'paso':
            if not CU[q].get('vacio') and w < 3: plano(q, 'montante', [o(s-w/2, 0, zt), o(s+w/2, 0, zt), o(s+w/2, 0, z+h), o(s-w/2, 0, z+h)]); caja(q, MAD, o(s-w/2, -.05, zt-.05), o(s+w/2, .05, zt+.03))
            continue
        plano(q, 'montante', [o(s-w/2, 0, zt), o(s+w/2, 0, zt), o(s+w/2, 0, z+h), o(s-w/2, 0, z+h)]); caja(q, MAD, o(s-w/2, -.055, zt-.05), o(s+w/2, .055, zt+.03)); P2 = lambda x, d: o(x, d, 0)[:2]
        es = t in ('cerrada', 'vidriera') or (t == 'ventana' and q in ('trepador', 'cocina')); plano(q, 'luz:#6d7f92' if es else 'vidrio', [o(s-k*-w/2, -k*.012, zt), o(s+k*-w/2, -k*.012, zt), o(s+k*-w/2, -k*.012, z+h), o(s-k*-w/2, -k*.012, z+h)][::-1])
        if t == 'cerrada':
            N = 4 if w > 1 else 2
            for i in range(N): x0 = s-w/2+w*i/N; tabla(q, 'puerta', P2(x0+.004, 0), P2(x0+w/N-.004, 0), z, zt-.05)
            continue
        if v.get('vidrio'):   # dos hojas con vidrio, abiertas
            for i in (-1, 1): x = s+i*(w/2-.025); tabla(q, 'hojaVidrio', P2(x, k*(T/2-.06)), P2(x+i*.05, k*(T/2+w/2-.12)), z, zt-.05, .04)
            continue
        if t == 'puerta':   # cuatro hojas plegadas contra el marco
            for i in (-1, 1): x = s+i*(w/2-.03); tabla(q, 'puerta', P2(x, k*(T/2-.1)), P2(x+i*.05, k*(T/2+.24)), z, zt-.05); tabla(q, 'puerta', P2(x+i*.11, k*(T/2+.24)), P2(x+i*.1, k*(T/2-.06+.04)), z, zt-.05)
            continue
        N = 4 if w > 1.4 else 3 if t == 'vidriera' else 4
        if t == 'balcon': plano(q, 'calado', [o(s-w/2, .02, .06), o(s+w/2, .02, .06), o(s+w/2, .02, .84), o(s-w/2, .02, .84)], ((0, 0), (w/.4, 0), (w/.4, 1), (0, 1)), 4, 2); caja(q, 'madera:#6d3a22', o(s-w/2, -.05, .84), o(s+w/2, .07, .9)); caja(q, 'madera:#6d3a22', o(s-w/2, -.02, 0), o(s+w/2, .05, .07))
        if t == 'balcon' or v.get('abierta') or (t == 'ventana' and q in ('botellas', 'mascaras')):
            for i in (-1, 1): x = s+i*(w/2-.02); tabla(q, 'hojaVidrio', P2(x, k*.08), P2(x+i*.03, k*(.08+w/4)), z+.0, zt-.05, .035); tabla(q, 'puerta', P2(x+i*.045, k*(T/2-.02)), P2(x+i*.09, k*(T/2+.26)), z, zt-.05)
        else:
            for i in range(N): x0 = s-w/2+w*i/N; tabla(q, 'hojaVidrio', P2(x0+.003, 0), P2(x0+w/N-.003, 0), z, zt-.05, .04)
            plano(q, 'luz:'+('#7f8f9d' if q == 'trepador' else '#8d8a7c'), [o(s+k*w/2, -k*.03, z), o(s-k*w/2, -k*.03, z), o(s-k*w/2, -k*.03, zt), o(s+k*w/2, -k*.03, zt)])

# vigas del techo
for c in C:
    if c['id'] in ('jardin', 'patio') or c.get('vacio'): continue
    for x0, y0, x1, y1 in c.get('partes', [c['caja']]):
        z = c['z'][1]; mt = 'madera:#7a4c30' if c['id'] == 'balcon' else BL; largo = (x1-x0) > (y1-y0); L = (x1-x0) if largo else (y1-y0); k = max(1, round(L/.78))
        for i in range(k): t = (i+.5)/k*L; caja(c['id'], mt, *(((x0+t-.06, y0, z-.2), (x0+t+.06, y1, z-.002)) if largo else ((x0, y0+t-.06, z-.2), (x1, y0+t+.06, z-.002))), 1.2)

# ---------- escaleras curvas, barandas y fachada ----------
cx, cy, r0, r1 = P['escalera']; N = 16
def sector(a0, a1, z0, z1):
    k = max(3, round((a1-a0)/5)); an = [rad(a0+(a1-a0)*i/k) for i in range(k+1)]; X = lambda r, a, z: (cx+math.cos(a)*r, cy+math.sin(a)*r, z); mt = 'marmol:#efe8da'
    rejilla('jardin', mt, lambda u, v: X(r0+(r1-r0)*u, an[0]+(an[-1]-an[0])*v, z1), 4, k, (1.5/1.6, .5)); [rejilla('jardin', mt, lambda u, v: X(r, an[0]+(an[-1]-an[0])*u, z0+(z1-z0)*v), k, 2, (.5, (z1-z0)/1.6), l) for r, l in ((r1, 1), (r0, -1))]
    for ang, l in ((an[0], 1), (an[-1], -1)): rejilla('jardin', mt, lambda u, v: X(r0+(r1-r0)*u, ang, max(z0, z1-.34)+(z1-max(z0, z1-.34))*v), 4, 1, (.9, .2), l)
sector(60, 120, -2.4, -.004)
for i in range(N):
    for s in (-1, 1): b, d = 90+s*(30+120*i/N), 90+s*(30+120*(i+1)/N); sector(min(b, d), max(b, d), -2.4, -2.4*(i+1)/(N+1))
co = 0
for v in P['vallas']:
    p, r = np.array(v['de']), np.array(v['a']); L = np.linalg.norm(r-p); q = 'balcon' if p[1] > 15 else 'galeria' if abs(p[1]+2.65) < .01 else 'jardin'; h = v['alto']; za, zb = v['z'], v['z2']; k = max(1, round(L/.6)); e = lambda t, z: (*(p+(r-p)*t), za+(zb-za)*t+z)
    for i in range(k): t0_, t1_ = i/k, (i+1)/k; plano(q, 'calado', [e(t0_, .08), e(t1_, .08), e(t1_, h-.05), e(t0_, h-.05)], [(co+L*t0_/.4, 0), (co+L*t1_/.4, 0), (co+L*t1_/.4, 1), (co+L*t0_/.4, 1)], 1, 2)
    co += L/.4; tubo(q, 'madera:#8a4a2c', [e(t, h-.01) for t in np.linspace(0, 1, k+1)], .038, 7); tubo(q, 'madera:#6d3a22', [e(t, .06) for t in np.linspace(0, 1, k+1)], .025, 5)
    for i in range(0, k+1, 3 if L > 2 else k): torno(q, 'madera:#8a4a2c', e(i/k, 0), [(.05, 0), (.05, .1), (.035, .14), (.035, h-.12), (.05, h-.06), (.055, h+.04), (.03, h+.07), (.05, h+.12), (0, h+.17)], 8)
COLU = [(.13, 0), (.13, .1), (.1, .14), (.09, .5), (.12, .9), (.085, 1), (.075, 2.2), (.07, 3.2), (.1, 3.26), (.08, 3.32), (.14, 3.45), (.15, 3.52), (.15, 3.6)]
def portico(q, xs, y, s):
    for x in xs: torno(q, 'madera:#9a5432', (x, y, 0), COLU, 14); caja(q, 'madera:#8a4a2c', (x-.15, y-.15, 3.6), (x+.15, y+.15, 3.95))
    caja(q, 'madera:#8a4a2c', (xs[0]-.1, y-.09, 3.72), (xs[-1]+.1, y+.09, 3.95), .8)
    for a, b in zip(xs, xs[1:]): n = max(2, round((b-a)/.5)); [plano(q, 'calado', [(a+(b-a)*i/n, y, 3.35), (a+(b-a)*(i+1)/n, y, 3.35), (a+(b-a)*(i+1)/n, y, 3.72), (a+(b-a)*i/n, y, 3.72)], ((0, 0), (2.4, 0), (2.4, 1), (0, 1))) for i in range(n)]
portico('galeria', [-4.45, -1.95, 1.95, 4.45], -2.65, -1); portico('balcon', [-4.4, -2.2, 0, 2.2, 4.4], 22.08, 1); cuad([(-4.75, 22.2, 3.95), (4.75, 22.2, 3.95), (4.75, 22.2, 5), (-4.75, 22.2, 5)], (0, 1, 0), FAC); cuad([(-4.75, 22.19, 3.95), (4.75, 22.19, 3.95), (4.75, 22.19, 4.3), (-4.75, 22.19, 4.3)], (0, -1, 0), 'madera:#8a5a3a')
caja('jardin', BL, (-4.6, F0-.04, -.22), (4.6, F0+.24, -.012)); FCOR = [(0, -.3), (.08, -.28), (.1, -.18), (.22, -.12), (.26, -.05), (.3, 0), (0, .04)]
for z in (4.4, 5.2): moldura('jardin', BL, (-11, F0), (12.85, F0), (0, -1), FCOR, z)
for x0, x1 in ((-10.975, -4.6), (4.6, 12.825)): moldura('jardin', BL, (x0, F0), (x1, F0), (0, -1), [(0, -.14), (.07, -.1), (.07, .04), (0, .06)], 0)
for x in (-10.8, -4.78, 4.78, 12.65): caja('jardin', BL, (x-.2, F0-.1, -2.4), (x+.2, F0+.02, 4.15)); caja('jardin', BL, (x-.26, F0-.15, 3.95), (x+.26, F0+.02, 4.15)); caja('jardin', BL, (x-.26, F0-.15, 0), (x+.26, F0+.02, .22))
xb = 8.7; caja('jardin', BL, (xb-.95, F0-.32, -.1), (xb+.95, F0, 0))
torno('jardin', 'marmol:#efe8da', (0, -6, -2.4), [(1.25, 0), (1.25, .1), (1.12, .16), (1.12, .5), (1.24, .55), (1.24, .62), (1.05, .62), (1.0, .55), (0, .55)], 28)

# ---------- paredes de exhibición ----------
Y0, Y1 = .4, 4.8
caja('vitrinas', HI, (4.02, Y0-.04, 0), (4.52, Y1+.04, .26)); caja('vitrinas', HI, (4.47, Y0-.04, .26), (4.52, Y1+.04, 3.72))
FV = np.array(Image.open(ft+'vitrinas.png').convert('RGB'), float)/255; BV = []   # profundidad sacada de la foto: lo que tiene detalle va adelante, el fondo liso atrás
for r in range(6):
    for c in range(4):
        g = FV[r*192:(r+1)*192, c*448:(c+1)*448]; l = g.mean(2); det = nd.gaussian_filter(np.abs(l-nd.gaussian_filter(l, 5))+.5*(g.max(2)-g.min(2)), 9); m_ = np.clip((det-.035)/.07, 0, 1); m_ = np.maximum.accumulate(m_, 0)*.6+m_*.4; BV.append(nd.gaussian_filter(m_, 11)*(.72+.28*np.clip(nd.gaussian_filter(l, 4)*1.6, 0, 1)))
for r in range(6):
    for c in range(4):   # cada vitrina es una caja de vidrio con cantos negros; unas salen más que otras
        ya, yb, z, h = Y1-c*1.1-.022, Y1-(c+1)*1.1+.022, 3.7-(r+1)*.57+.02, .525; sal = [.0, .055, .02, .075, .035][(r*3+c*2+r*c) % 5]; x0, x1 = 4.12-sal, 4.47; e = .011; w_ = ya-yb; pf = BV[r*4+c]
        def fo(u, v):
            m_ = pf[min(191, int((1-v)*191)), min(447, int(u*447))]; d = .33*(1-m_)+m_*(.045+.17*v); d = min(d, .008+3.2*min(u, 1-u)*w_, .02+1.5*v*h, .03+2.2*(1-v)*h); return (x0+d, ya-w_*u, z+h*v)
        k = (30, 16); plano_ = [fo(i/k[0], j/k[1]) for i in range(k[0]+1) for j in range(k[1]+1)]; U = [((c+.004+.992*i/k[0])/4, 1-(r+1-.006-.988*j/k[1])/6) for i in range(k[0]+1) for j in range(k[1]+1)]; pieza('vitrinas', 'vitrinas', plano_, [[i*(k[1]+1)+j, (i+1)*(k[1]+1)+j, (i+1)*(k[1]+1)+j+1, i*(k[1]+1)+j+1] for i in range(k[0]) for j in range(k[1])], U, True, True)
        plano('vitrinas', 'luz:#f2f6ff', [(x0+.03, ya-.02, z+h-.012), (x0+.03, yb+.02, z+h-.012), (x0+.055, yb+.02, z+h-.012), (x0+.055, ya-.02, z+h-.012)][::-1]); plano('vitrinas', 'vidrio', [(x0-.002, ya, z), (x0-.002, yb, z), (x0-.002, yb, z+h), (x0-.002, ya, z+h)])
        for y in (ya, yb): caja('vitrinas', HI, (x0-e, y-e, z-e), (x0+e, y+e, z+h+e)); [caja('vitrinas', HI, (x0, y-e, zz-e), (x1, y+e, zz+e)) for zz in (z, z+h)]
        for zz in (z, z+h): caja('vitrinas', HI, (x0-e, yb, zz-e), (x0+e, ya, zz+e)); caja('vitrinas', HI, (x0, yb, zz-.004), (x1, ya, zz+.004))
        for y, s_ in ((ya, 1), (yb, -1)): caja('vitrinas', 'laca:#23272b', (x0+.012, y-.004, z), (x1, y+.004, z+h))
for y in (Y0+.1, Y1-.1): caja('vitrinas', HI, (4.24, y-.13, 3.82), (4.5, y+.13, 4.2)); plano('vitrinas', 'tela:#0c0c0d', [(4.236, y+.11, 3.84), (4.236, y-.11, 3.84), (4.236, y-.11, 4.18), (4.236, y+.11, 4.18)])
caja('vitrinas', HI, (-4.52, Y0-.05, 0), (-4.3, Y1+.05, .3)); caja('vitrinas', HI, (-4.52, Y0-.05, 0), (-4.45, Y1+.05, 3.72))
for r in range(5):
    for c in range(13):
        ya, yb, z, d = Y0+c*4.4/13, Y0+(c+1)*4.4/13, 3.7-(r+1)*.68, -4.24+rng.uniform(-.05, .05); u0, u1, v0, v1 = c/13+.004, (c+1)/13-.004, 1-(r+1)/5+.004, 1-r/5-.012; e = .015
        plano('vitrinas', 'periodicos', [(d, ya+e, z), (d, yb-e, z), (d, yb-e, z+.655), (d, ya+e, z+.655)], ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), 1, 2); plano('vitrinas', 'periodicos', [(-4.46, yb-e, z+.655), (-4.46, ya+e, z+.655), (d, ya+e, z+.655), (d, yb-e, z+.655)], ((u0, v1-.03), (u1, v1-.03), (u1, v1), (u0, v1)))
        for y, s in ((ya+e, 1), (yb-e, -1)): p = [(-4.46, y, z), (d, y, z), (d, y, z+.655), (-4.46, y, z+.655)]; plano('vitrinas', 'periodicos', p if s > 0 else [p[1], p[0], p[3], p[2]], ((u0+.02, v0), (u0+.045, v0), (u0+.045, v1), (u0+.02, v1)))
    caja('vitrinas', HI, (-4.46, Y0, 3.7-(r+1)*.68-.02), (-4.3, Y1, 3.7-(r+1)*.68))
for i in range(4): y = 1+i*1.05; tubo('vitrinas', HI, [(-4.5, y, 4.1), (-3.95, y, 4.12), (-3.9, y, 4.02)], .012, 5); torno('vitrinas', HI, (-3.9, y, 3.93), [(0, .02), (.04, .02), (.045, 0), (.05, .09), (.02, .11)], 8); foco((-3.88, y, 3.92), (-4.3, y, 1.8), 34, '#ffe6c4', 70)
# garrafones a contraluz
G0, G1, X0 = 15.12, 19.38, -4.505; plano('botellas', 'panel', [(X0, G0, .28), (X0, G1, .28), (X0, G1, 3.62), (X0, G0, 3.62)], nu=8, nv=6); pa = (G1-G0-.2)/24; JUG = [(.066, .0), (.074, .02), (.075, .19), (.062, .235), (.03, .262), (.026, .3), (.03, .31), (.03, .325)]
postes = [0, 5, 12, 19, 24]
for i, k in enumerate(postes): y = G0+k*pa+i*.05-.025*(i > 0)-.0; caja('botellas', HI, (X0+.285, y, 0), (X0+.325, y+.04, 3.68)); caja('botellas', HI, (X0+.01, y, .3), (X0+.04, y+.04, 3.68)); [caja('botellas', HI, (X0, y+.005, z), (X0+.315, y+.035, z+.03)) for z in (.3, 2, 3.64)]
caja('botellas', HI, (X0-.02, G0-.03, .2), (X0+.005, G1+.03, .28)); caja('botellas', HI, (X0-.02, G0-.03, 3.62), (X0+.005, G1+.03, 3.7))
for r in range(7):
    z = .4+(6-r)*.462
    for a, b in ((X0+.03, X0+.06), (X0+.295, X0+.325)): caja('botellas', HI, (a, G0, z-.035), (b, G1, z-.005))
    plano('botellas', 'luz:#1b1a1d', [(X0+.315, G0, z-.004), (X0+.315, G1, z-.004), (X0+.05, G1, z-.004), (X0+.05, G0, z-.004)]); tubo('botellas', HI, [(X0+.275, G0, z+.3), (X0+.275, G1, z+.3)], .004, 4); k = 0
    for c in range(24):
        while c >= postes[k+1]: k += 1
        y = G0+(c+.5)*pa+k*.05+.02; V, F, U = [], [], []
        for rr, h in JUG:
            for i in range(8): b = rad(-95+190*i/7); V.append((X0+.165+math.cos(b)*rr, y+math.sin(b)*rr, z+h)); U.append(((c+.5+math.sin(b)*rr/.075*.47)/24, 1-(r+1-min(.985, h/.325))/7))
        for j in range(len(JUG)-1): F += [[j*8+i, j*8+i+1, (j+1)*8+i+1, (j+1)*8+i] for i in range(7)]
        pieza('botellas', 'licores', V, F, U, True, True); torno('botellas', HI, (X0+.165, y, z+.315), [(.03, 0), (.03, .025), (0, .026)], 8); tubo('botellas', 'cristal:#cfd6d2', [(X0+.175, y+.028, z+.305), (X0+.175, y+.055, z+.3), (X0+.175, y+.055, z+.262), (X0+.175, y+.036, z+.25)], .006, 4)
# frascos con telas
plano('botellas', 'luz:#bfa89e', [(4.49, 18.72, .3), (4.49, 15.77, .3), (4.49, 15.77, 3.75), (4.49, 18.72, 3.75)], nu=6, nv=6); bah = [(18.69, 5), (17.66, 7), (16.35, 4)]; pj = .176; n = 0
for i, (y0, k) in enumerate(bah):
    y1 = [17.71, 16.4, 15.8][i]; yy = lambda c: y0+(y1-y0)*(c+.5)/k
    for y in (y0+.03, y1): caja('botellas', HI, (4.37, y-.045, 0), (4.52, y, 3.85))
    for z in (.26, 3.75): caja('botellas', HI, (4.37, y1, z), (4.52, y0, z+.06))
    for r in range(11):
        z = .5+r*.302; caja('botellas', HI, (4.45, y1, z-.012), (4.47, y0, z+.012))
        for c in range(k):
            if r == 10 and (c*7+i*3) % 5 == 0: continue
            y = yy(c); a = int(rng.integers(42)); ar, ac = a//7, a % 7; pr_ = [(.032, -.052), (.062, -.046), (.076, -.02), (.078, .015), (.066, .046), (.034, .056)]; V, F, U = [], [], []
            for rr, d in pr_:
                for j in range(8): b = rad(-92+184*j/7); V.append((4.37-math.cos(b)*rr, y-d, z+math.sin(b)*rr)); U.append(((ac+.5+d/.086*.5)/7, 1-(ar+.5-math.sin(b)*rr/.1*.5)/6))
            for e in range(len(pr_)-1): F += [[e*8+j, (e+1)*8+j, (e+1)*8+j+1, e*8+j+1] for j in range(7)]
            pieza('botellas', 'frasco', V, F, U, True, True); tubo('botellas', HI, [(4.45, y+.07, z), (4.37, y+.075, z), (4.37, y+.05, z)], .012, 5); torno('botellas', HI, (4.37, y+.0, z-.0), [(0, 0)]*2, 3) if 0 else None
# marcos con luz sobre los sofás
for q, x, y, g, ma, c, w, h in (('trepador', -4.98, 1.25, -90, 'oro', '#ffc766', 1.55, 1.5), ('palos', -4.98, 6.25, -90, 'plata', '#b5f0b4', 1.75, 1.45), ('palos', -10.52, 6.25, 90, 'plata', '#e6ecff', 1.75, 1.45)):
    with lugar(x, y, 0, g): mu.marco(q, w, h, 1.62, ma, c)
# máscaras
for i, (n, x, y, g) in enumerate(P['mascaras']):
    with lugar(x, y, 0, g):
        mu.mascara('mascaras', int(n[1])); mu.corchetes('mascaras', dict(m0='#d42a22', m1='#6a2a8c', m2='#e8641f', m3='#2f9a3a', m4='#2350b8', m5='#e2b41f')[n])
    a = rad(g); d = (math.sin(a), -math.cos(a)); foco((x+d[0]*1.15, y+d[1]*1.15, 4), (x, y, 1.85), 210, '#fff0dc', 46, .03, .8); torno('mascaras', HI, (x+d[0]*1.15, y+d[1]*1.15, 4.02), [(0, .02), (.045, .02), (.05, 0), (.055, .14), (.02, .16), (.012, .28)], 9)

# ---------- barra ----------
B, Y = 1.9, 9.9; q = 'barra'
for a, b in (((-B, Y-B), (B, Y-B+.55)), ((-B, Y+B-.55), (B, Y+B)), ((-B, Y-B+.55), (-B+.55, Y+B-.55)), ((B-.55, Y-B+.55), (B, Y+B-.55))): caja(q, 'madera:#8a4a2c', (*a, 0), (*b, 1.04), .5); caja(q, 'acero', (a[0]-.07 if a[0] < -1 else a[0], a[1]-.07 if a[1] < 9 else a[1], 1.04), (b[0]+.07 if b[0] > 1 else b[0], b[1]+.07 if b[1] > 11 else b[1], 1.09), .4)
for s in (0, 90, 180, 270):
    with lugar(0, Y, 0, s):
        for i in range(6): x = -1.9+i*3.8/6; caja(q, 'madera:#a0572f', (x+.06, -B-.03, .16), (x+.57, -B, .9), .5); caja(q, 'madera:#6d3a22', (x+.12, -B-.04, .22), (x+.51, -B-.028, .84), .5)
        tubo(q, 'laca:#c79a4b', [(-1.95+i*.65, -B-.17, .2) for i in range(7)], .022, 7); [tubo(q, 'laca:#c79a4b', [(x, -B, .2), (x, -B-.17, .2)], .014, 5) for x in (-1.6, 0, 1.6)]
        for i in range(15):
            x = -1.2+i*.17; c = ['#2f5a34', '#7a3d16', '#d8d2be', '#a86a1c', '#28405c', '#8a1f2a', '#c9b06a'][int(rng.integers(7))]
            if rng.random() < .8: torno(q, 'cristal:'+c, (x, -1.36+rng.uniform(-.03, .03), 1.09), [(0, 0), (.036, 0), (.038, .02), (.038, .17), (.03, .21), (.013, .25), (.012, .31), (.016, .312), (.016, .33), (0, .33)], 8, rng.uniform(.85, 1.08))
        for i in range(3): torno(q, 'cristal:#e8eef0', (-1.4+i*1.3+rng.uniform(-.2, .2), -B+.12, 1.09), [(0, .004), (.034, .004), (.036, .1), (.03, .1), (.028, .012), (0, .012)], 9)
R = 1.72; zb, zc = 2.12, 3.18   # techito de flecos
for l, (a, b) in enumerate((((-R, Y-R), (R, Y-R)), ((R, Y-R), (R, Y+R)), ((R, Y+R), (-R, Y+R)), ((-R, Y+R), (-R, Y-R)))):
    d = np.array(b)-np.array(a); d = d/np.linalg.norm(d); n_ = np.array([d[1], -d[0]]); K = 74
    for capa in (0, 1):
        for i in range(K):
            t = (i+.5+capa*.5)/K; p = np.array(a)+(np.array(b)-np.array(a))*t+n_*(-.05*capa+rng.uniform(-.012, .012)); u_ = ((l+t)/4+.25) % 1; g = 2*R/K*.43; V, U = [], []; fa, zz = rng.uniform(0, 6), zb+rng.uniform(-.05, .13)
            for j in range(7): v = j/6; s_ = n_*.018*math.sin(fa+v*9); gi = .5*math.sin(fa*2+v*6); e = d*g*math.cos(gi)+n_*g*math.sin(gi); V += [(*(p-e+s_), zc+(zz-zc)*v), (*(p+e+s_), zc+(zz-zc)*v)]; U += [(u_, 1-v*.98-.01)]*2
            pieza(q, 'flecos', V, [[j*2, j*2+1, j*2+3, j*2+2][::-1] for j in range(6)], U, False, True)
    caja(q, HI, (min(a[0], b[0])-.05, min(a[1], b[1])-.05, zc), (max(a[0], b[0])+.05, max(a[1], b[1])+.05, zc+.1))
    plano(q, 'luz:#fff0c8', [(*(np.array(a)+n_*.055), zc-.03), (*(np.array(b)+n_*.055), zc-.03), (*(np.array(b)+n_*.055), zc), (*(np.array(a)+n_*.055), zc)])
caja(q, HI, (-R, Y-R, zc+.05), (R, Y+R, zc+.09), .6)
for x in (-1.5, 1.5):
    for y in (Y-1.5, Y+1.5): tubo(q, HI, [(x, y, zc+.09), (x, y, 7.6)], .012, 5)

# ---------- muebles, plantas, jardín ----------
for m in P['muebles']:
    with lugar(*m['en'], 0, m['giro']): getattr(mu, m['t'])(m['q'], m)
cocina.todo()
for x, y in P['aranas']: mu.arana('vitrinas', x, y, 4.3)
for p in P['plantas']: x, y, z = p['en']; mu.planta(p['q'], x, y, z, 1.45 if p['q'] != 'jardin' else 1.2)
GR = ['#2f5d2a', '#3f6b2a', '#4f7f33', '#28502a']
hojas('jardin', (0, -6, -1.6), .8, 170, .3, GR, .6)
def arbol(x, y, e=1, cae=1, q='jardin'):
    tubo(q, 'madera:#6b4a35', [(x, y, -2.5), (x+.1, y+.08, -1), (x-.08, y, .6*e), (x+.12, y+.05, 1.8*e)], [.24, .19, .16, .1], 9)
    for i in range(7):
        a = i*.9; b = (x+math.cos(a)*1.7*e, y+math.sin(a)*1.7*e, (2.3+.5*(i % 3))*e); tubo(q, 'madera:#5a3d2c', [(x, y, .5*e), ((x+b[0])/2, (y+b[1])/2, 1.9*e), b], [.09, .06, .025], 6); hojas(q, b, 1.25*e, 200, .3, GR, .75)
        for j in range(4 if cae else 0): c = (b[0]+rng.uniform(-.9, .9), b[1]+rng.uniform(-.9, .9)); [hojas(q, (c[0], c[1], b[2]-.4-k*.42), .16, 12, .24, GR, 1.4) for k in range(5)]
arbol(-9.2, -9.4, 1.15); arbol(9.6, -10.4, 1.05); arbol(-11.6, -14, .9, 0)
def guirnalda(q, a, b, cae, n):
    f = lambda t: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-cae*4*t*(1-t)); tubo(q, HI, [f(i/14) for i in range(15)], .005, 3)
    for i in range(n): x, y, z = f((i+.5)/n); bombilla(q, (x, y, z-.035), .26, .02)
for a, b in (((-9.2, -9.4, 2.6), (-4.7, -3.2, 4)), ((-9.2, -9.4, 2.9), (9.6, -10.4, 2.9)), ((9.6, -10.4, 2.6), (4.7, -3.2, 4)), ((-9.2, -9.4, 2.2), (-3, -15.6, 1.2)), ((9.6, -10.4, 2.2), (3, -15.6, 1.2))): guirnalda('jardin', a, b, .55 if abs(a[0]-b[0]) < 12 else 1.1, 16 if abs(a[0]-b[0]) < 12 else 30)
guirnalda('galeria', (-4.4, -2.4, 3.6), (4.4, -2.4, 3.6), .22, 14); guirnalda('balcon', (-4.4, 21.9, 3.6), (4.4, 21.9, 3.6), .2, 15)
for x in (-12, -8, -4, 0, 4): guirnalda('patio', (x, 22.3, 3.75), (x+1.5, 27.95, 2.9), .5, 14)
for x, y, e in ((-10.5, 26, .85), (3.6, 26.3, .8)): arbol(x, y, e, 0, 'patio')
[mu.planta('patio', x, 27.3, -2.4, 1.7) for x in (-8, -5.6, -3.2, -.8, 1.2, 6, 8.4)]
mu.rejilla('jardin', 'empedrado', lambda u, v: (-1.5+3*u, -16+6.3*v, -2.385), 5, 9, (1.5, 3.1)); mu.rejilla('jardin', 'empedrado', lambda u, v: (math.cos(u*2*math.pi)*(1+3.3*v), -6+math.sin(u*2*math.pi)*(1+3.3*v), -2.39), 40, 5, (9, 1.7), -1)
for s in (-1, 1):
    caja('jardin', FAC, (s*1.6, -15.85, -2.4), (s*2.05, -15.4, .5), .7); caja('jardin', BL, (s*1.53, -15.92, .5), (s*2.12, -15.33, .6)); torno('jardin', BL, (s*1.825, -15.62, .6), [(.16, 0), (.08, .05), (.19, .22), (.12, .4), (0, .46)], 12); caja('jardin', FAC, (s*2.05, -15.75, -2.4), (s*14.2, -15.5, -1.8), 1.2)
    for i in range(80): x = s*(2.15+i*.15); tubo('jardin', HI, [(x, -15.62, -1.8), (x, -15.62, -.35)], .011, 4); torno('jardin', HI, (x, -15.62, -.35), [(.012, 0), (.026, .03), (0, .12)], 4)
    for z in (-1.65, -.5): tubo('jardin', HI, [(s*2.05, -15.62, z), (s*14.2, -15.62, z)], .018, 4)
caja('jardin', 'pintura:#8d8579', (-20, -18.2, -2.6), (20, -16, -2.42), 3); caja('jardin', 'pintura:#3a3b3f', (-20, -26, -2.7), (20, -18.2, -2.55), 3); caja('jardin', 'pintura:#8d8579', (-20, -27.5, -2.6), (20, -26, -2.42), 3); x = -20
for i, (w, h, c) in enumerate(((6, 5.4, '#b5533c'), (7, 7.6, '#c98a86'), (6, 4.8, '#d9a441'), (7.5, 6.9, '#3f6f86'), (6, 5.6, '#b7a28c'), (7.5, 7.4, '#7d8f5b'))):
    caja('jardin', 'pared:'+c, (x, -30, -2.6), (x+w-.05, -27.5, h-1.6), 2); caja('jardin', BL, (x-.05, -27.6, h-1.9), (x+w, -27.3, h-1.6), 3)
    for k in range(int(w//1.9)):
        for z in ([-1.4, 1.9] if h > 5 else [-1.4]): xx = x+1.1+k*1.9; caja('jardin', BL, (xx-.55, -27.52, z-.1), (xx+.55, -27.42, z+2.2), 3); caja('jardin', 'luz:#ffb765' if rng.random() < .5 else HI, (xx-.43, -27.46, z), (xx+.43, -27.39, z+2.08), 3)
    x += w

# ---------- luces ----------
CAL = '#ffd2a0'
for x, y in P['aranas']: luz((x, y, 2.95), 62, '#ffdfae', .3); luz((x, y, 2.35), 26, '#ffdfae', .3)
area((0, 2.6, 4.05), (0, 2.6, 0), 26, CAL, 5, 2.5)
[area((-10.45, .2+x, float(mu.PERFIL(x))+.05), (-10.56, .2+x, 3), 6.5, '#ff3d86', .52, .05) for x in np.arange(-2.05, 2.3, .52)]; luz((-9, 1.9, 3.7), 26, '#ff9ab0'); luz((-6.6, -1.4, 3.7), 34, '#ffc48a'); luz((-8.2, -1, 3.6), 26, '#ff9ab0'); area((-5.04, 1.25, 1.1), (-4.94, 1.25, 3), 14, '#ffac4a', 2, .05); luz((-6.5, 1.3, 3.7), 34, '#ffb878')
area((-5.04, 6.25, 1.1), (-4.94, 6.25, 3), 20, '#9cf5a6', 2, .05); area((-10.46, 6.25, 1.1), (-10.56, 6.25, 3), 22, '#cfdcff', 2, .05)
for x, y in ((-9.2, 5), (-6.3, 5), (-9.2, 7.6), (-6.3, 7.6), (-7.7, 9.9)): luz((x, y, 3.75), 30, '#ffe2c0')
for x, y in ((-1.5, 17.25), (1.5, 17.25)): foco((x, y, 4), (x, y, 0), 95, '#ffe6cc', 105, .06)
luz((0, 17.25, 3.6), 20, '#ffe6cc')
for x, y in ((-3, 6.2), (3, 6.2), (-3, 13.4), (3, 13.4)): foco((x, y, 5), (x*.9, y, 0), 90, CAL, 95, .1)
for s in (-1, 1): area((s*3.2, Y, 4.7), (s*4.7, Y, 7), 60, '#a34dff', 7, .5); area((0, Y+s*3.2, 4.7), (0, Y+s*4.7, 7), 60, '#7a4dff', 7, .5)
area((0, Y, 3.1), (0, Y, 0), 130, '#ffd9a0', 2.8, 2.8); area((0, Y, 3.35), (0, Y, 7), 40, '#ff9a5a', 3, 3)
for x in (-12.4, -9.4, -6.2): luz((x, 13.1, 3.7), 30, CAL)
for x in (6.4, 8.8, 11.2): luz((x, 12.95, 3.7), 28, CAL)
luz((14.2, 19, 1.8), 70, CAL); luz((8.6, 19.2, 3.9), 105, '#ffe2c8', .2); luz((8.4, 16.2, 3.8), 75, '#ffe2c8', .2)
for x in (-3.2, 0, 3.2): luz((x, -1.5, 3.55), 40, '#ffc98f')
for x in (-3.2, 0, 3.2): luz((x, 21.1, 3.5), 32, '#ffc98f')
for x, y in ((8.7, 8.2), (8.7, 1.2), (-12.5, 10.2), (-12.5, 7.9)): area((x, y, 4.1), (x, y, 0), 95 if x > 0 else 34, '#fff4e4', 2, 2)
for x in (-10.75, -8.95): luz((x, 18.55, 2.6), 40, '#ffe3bd', .12)
for x in (-11, -9.72): area((x, 21.5, 2.0), (x, 21.5, 0), 16, '#fff0d8', .6, .3)
for x, y in ((-12, 16.6), (-6.6, 16.8), (-6.6, 20.4), (-12, 20.4)): area((x, y, 4.05), (x, y, 0), 30, '#fff1de', 1.2, 1.2)
luz((0, -9.2, 2.4), 190, CAL); luz((-3, -7.5, 1.9), 60, CAL); luz((3, -7.5, 1.9), 60, CAL); luz((-9, -8.5, .4), 90, CAL); luz((9.2, -9.4, .4), 90, CAL); luz((-3.6, -10.4, -1.6), 22, CAL); luz((3.6, -10.4, -1.6), 22, CAL); luz((-10, -21.5, 3), 340, '#ffc080'); luz((8, -21.5, 3), 340, '#ffc080')
for x in (-10.8, -8.9, -5.6, 5.6, 7.4, 10.4, 12.4): foco((x, -3.6, -2.25), (x, -2.9, 2.5), 90, '#ffc27a', 80)
for x in (-12, -7, -2, 3, 8, 13): foco((x, 26.8, -2.3), (x, 28, .4), 110, '#ffcf8a', 110)
wo = bpy.data.worlds.new('w'); esc.world = wo; wo.use_nodes = True; bg = wo.node_tree.nodes['Background']; bg.inputs[0].default_value = (*lin('#7f9ad6'), 1); bg.inputs[1].default_value = .8

# ---------- mallas de Blender ----------
UVE = [(1, 2), (0, 2), (0, 1)]
def objeto(nom, partes, luzv):
    V, F, U, MI, S, TI, nm, N = [], [], [], [], [], [], [], 0
    for mat, (v, f, uv, su, ti) in partes:
        if mat not in nm: nm.append(mat)
        k, rep = nm.index(mat), M[mat].get('m', 1)
        if uv is None:
            uu = []
            for g in f: p = v[list(g)]; n = np.abs(np.cross(p[1]-p[0], p[2]-p[0])); a, b = UVE[int(n.argmax())]; uu.append([(x[a]/rep, x[b]/rep) for x in p])
        elif len(uv) == len(f) and np.ndim(uv[0]) == 2: uu = uv
        else: uu = [[uv[i] for i in g] for g in f]
        V.append(v); F += [[N+int(i) for i in g] for g in f]; U += [c for g in uu for c in g]; MI += [k]*len(f); S += [su]*len(f); N += len(v); TI.append(np.tile([*lin(ti), 1], (len(v), 1)))
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(p) for p in np.concatenate(V)], [], F); [me.materials.append(material(m)) for m in nm]
    me.uv_layers.new(name='uv').data.foreach_set('uv', np.array(U, np.float32).ravel()); me.polygons.foreach_set('material_index', MI); me.polygons.foreach_set('use_smooth', S)
    me.color_attributes.new('tinte', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.concatenate(TI).astype(np.float32).ravel())
    if luzv: a = me.color_attributes.new('luz', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a
    me.update(); o = bpy.data.objects.new(nom, me); col.objects.link(o); return o
cu = {}
for (q, m), L in LOTE.items(): cu[q] = cu.get(q, 0)+sum(sum(len(x)-2 for x in f) for _, f, *_ in L); cu['·'+m] = cu.get('·'+m, 0)+sum(sum(len(x)-2 for x in f) for _, f, *_ in L)
di('triángulos', sum(v for k, v in cu.items() if k[0] != '·'), sorted(cu.items(), key=lambda x: -x[1])[:26])
NOLUZ = {k for k in M if 'e' in M[k] or M[k].get('vidrio')}; PROPS, LUM = [], []
for c in C:
    pa = [(m, x) for (q, m), L in LOTE.items() if q == c['id'] for x in L]
    for tag, sel, lista in (('p', lambda m: m not in NOLUZ and m != 'cristal', PROPS), ('c', lambda m: m == 'cristal', PROPS), ('e', lambda m: m in NOLUZ, LUM)):
        s = [x for x in pa if sel(x[0])]
        if s:
            o = objeto(c['id']+'-'+tag, s, lista is PROPS); lista.append(o)
            if tag != 'p' and not (tag == 'e' and c['id'] == 'mascaras'): o.visible_shadow = False   # las máscaras sí hacen sombra en su pared
bm = bmesh.new(); mats = []; cache = {}; ti = bm.loops.layers.float_color.new('tinte'); capa = bm.faces.layers.int.new('q'); uvl = bm.loops.layers.uv.new('uv')
def mi(n):
    if n not in mats: mats.append(n)
    return mats.index(n)
for a, b, c, n, m in ARQ:
    if (b-a).cross(c-a).length < 1e-6: continue
    n = n.normalized(); k = tuple(round(x, 2) for x in n); vs = []
    for p in (a, b, c): h = (tuple(round(x, 4) for x in p), k, m); cache[h] = cache.get(h) or bm.verts.new(p); vs.append(cache[h])
    try: bm.faces.new(vs).material_index = mi(m or 'x')
    except ValueError: pass
for i, ks in ((0, (-14.2, -10.75, -7.75, -6.6, -4.75, 4.75, 12.6)), (1, (-2.75, 0, 3.2, 5.2, 6.9, 9, 11.3, 11.47, 14.6, 14.8, 19.9, 22.2)), (2, (0, 2.1, 4.3))):
    for k in ks: co_, no = [0, 0, 0], [0, 0, 0]; co_[i], no[i] = k, 1; bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co_, plane_no=no, dist=1e-4)
bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.normal_update(); quitar, final = [], []
for f in bm.faces:
    ce, n = f.calc_center_median(), f.normal; p = ce+n*.07; m = mats[f.material_index]; q = cuarto(p.x, p.y, p.z)
    if q is None and m != 'x': q = 'jardin' if p.y < -2.6 else 'patio' if p.y > 13.9 and (p.x > 12.7 or p.y > 22) else None
    if q in ('jardin', 'patio') and m == 'x' and ce.z > 4.3: q = None
    if q is None or (m == 'x' and ce.z < 0): quitar.append(f); continue
    if m == 'x': m = pared(q, p.x, p.y, p.z, n.x, n.y); m = m if ':' in m else 'pared:'+m
    f.material_index = mi(m); f[capa] = IDX[q]
bmesh.ops.delete(bm, geom=quitar, context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); base_ = []
for f in bm.faces:
    m, _, c = mats[f.material_index].partition(':')
    if m not in base_: base_.append(m)
    n = f.normal; a, b = UVE[max(range(3), key=lambda i: abs(n[i]))]; rep = M[m].get('m', 1); f.material_index = base_.index(m); c = (*lin(c or '#ffffff'), 1)
    for l in f.loops: l[uvl].uv = (l.vert.co[a]/rep, l.vert.co[b]/rep); l[ti] = c
me = bpy.data.meshes.new('casa'); bm.to_mesh(me); arq = bpy.data.objects.new('casa', me); col.objects.link(arq); [me.materials.append(material(n)) for n in base_]
di('casa', len(me.polygons), 'triángulos;', sum(len(o.data.vertices) for o in PROPS), 'vértices con luz')
esc.render.engine = 'CYCLES'; cy = esc.cycles; cy.device = 'CPU'; cy.max_bounces = 6; cy.diffuse_bounces = 4; cy.glossy_bounces = 2; cy.transparent_max_bounces = 12; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; cy.use_adaptive_sampling = False; esc.view_settings.view_transform = 'AgX'
if '--reves' in A:   # revisa que ninguna cara quede al revés
    r = bpy.data.materials.new('r'); r.use_nodes = True; N, L = r.node_tree.nodes, r.node_tree.links; g = N.new('ShaderNodeNewGeometry'); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; e = N.new('ShaderNodeEmission'); s = N.new('ShaderNodeVectorMath'); s.operation = 'DOT_PRODUCT'; L.new(g.outputs['Normal'], s.inputs[0]); L.new(g.outputs['Incoming'], s.inputs[1]); L.new(g.outputs['Backfacing'], x.inputs['Factor']); L.new(s.outputs['Value'], x.inputs[6]); x.inputs[7].default_value = (1, 0, 0, 1); L.new(x.outputs[2], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs[0]); esc.view_settings.view_transform = 'Standard'
    for o in PROPS+[arq]:
        for i, m in enumerate(o.data.materials):
            if not M[m['clave']].get('doble') and not M[m['clave']].get('a'): o.data.materials[i] = r
if '--fotos' in A:
    cy.samples = opc('--fotos', 24); cy.use_denoising = True; esc.render.resolution_x = opc('--ancho', 640); esc.render.resolution_y = opc('--alto', 420); esc.view_settings.exposure = opc('--expo', .6)
    for c in C:
        if not c['ir'] or ('--cuarto' in A and c['id'] not in opc('--cuarto', '').split(',')): continue
        x, y, g = c['ir']; ca = bpy.data.cameras.new('c'); ca.lens_unit = 'FOV'; ca.angle = rad(opc('--campo', 82.)); ca.clip_start = .03; o = bpy.data.objects.new('c', ca); o.location = (x, y, (c['z'][0] if c['id'] == 'jardin' else 0)+opc('--alza', 1.62)); o.rotation_euler = (math.pi/2+opc('--mira', float(c['mira'])), 0, rad(g)); col.objects.link(o); esc.camera = o
        esc.render.filepath = f"{OUT}/{opc('--pre', 'foto-')}{c['id']}.png"; bpy.ops.render.render(write_still=True); di('foto', c['id'])
    sys.exit()
if '--vistas' in A:   # x,y,z,giro,mira,campo;…
    cy.samples = opc('--muestras', 16); cy.use_denoising = True; esc.render.resolution_x, esc.render.resolution_y = opc('--ancho', 640), opc('--alto', 480); esc.view_settings.exposure = opc('--expo', .6)
    for i, v in enumerate(opc('--vistas', '').split(';')):
        x, y, z, g, mi_, f = map(float, v.split(',')); ca = bpy.data.cameras.new('c'); ca.lens_unit = 'FOV'; ca.angle = rad(f); ca.clip_start = .03; o = bpy.data.objects.new('c', ca); o.location = (x, y, z); o.rotation_euler = (math.pi/2+mi_, 0, rad(g)); col.objects.link(o); esc.camera = o; esc.render.filepath = f'{OUT}/v{i:02d}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
exec(open(AQ+'/hornea.py').read())
