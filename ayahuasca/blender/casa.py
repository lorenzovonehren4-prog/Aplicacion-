# Levanta la casona en Blender a partir de plano.json, hornea la luz con Cycles y la exporta para la web.
# Uso: python blender/casa.py <carpeta de trabajo> <salida> [--fotos 24 --cuarto barra,palos --ancho 640] [--reves] | [--muestras N] [--mapa N]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import muebles as mu, cocina, bmesh, zlib, colorsys
from mathutils.geometry import tessellate_polygon
from scipy import ndimage as nd
MAD, HI, BL = 'madera:#7e432a', 'laca:#17181a', 'pintura:#efe9dc'; G, T0 = P['nivel'], T; EXT = {c['id'] for c in P['cuartos'] if c.get('ext')}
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
    if v.get('pts'): return [tuple(p) for p in v['pts']]
    if v['tipo'] == 'oculo': return [(math.cos(i*math.pi/12)*w, z+h/2+math.sin(i*math.pi/12)*w) for i in range(24)]
    if v.get('forma') == 'palos': a, l = v['ancho']/2, v['alfeizar']; return [(-w, z), (w, z), (w, l), (a, l), (a, h), (-a, h), (-a, l), (-w, l)]
    return [(-w, z), (w, z), (w, z+h), (-w, z+h)]
def base(m): a, b = Vector((*m['de'], 0)), Vector((*m['a'], 0)); L = (b-a).length; u = (b-a)/L; return a, u, Vector((-u.y, u.x, 0)), L
for m in P['muros']:
    T = m.get('g', T0); a, u, n, L = base(m); z0, z1 = -.05, m['alto']; e = T/2; e0, e1 = [0 if any(x is not m and p in (x['de'], x['a']) and abs(base(x)[1].dot(u)) > .9 for x in P['muros']) else e-.006 for p in (m['de'], m['a'])]   # si el muro sigue derecho no se encima
    cont = [[Vector((-e0, z0, 0)), Vector((L+e1, z0, 0)), Vector((L+e1, z1, 0)), Vector((-e0, z1, 0))]]+[[Vector((v['en']+x, y, 0)) for x, y in contorno(v)] for v in m['vanos']]
    pts = [p for c in cont for p in c]; al = lambda p, k: a+u*p.x+Vector((0, 0, p.y))+n*(e*k)
    for t in tessellate_polygon(cont):
        for k in (1, -1): tri(*[al(pts[i], k) for i in t], n*k)
    for c, v in zip(cont[1:], m['vanos']):
        for i in range(len(c)):
            p, q = c[i], c[(i+1) % len(c)]; ed = q-p
            if abs(p.y)+abs(q.y) < 1e-6: continue   # el piso ya pasa por ahí
            no = Vector((-ed.y, ed.x, 0)); cuad([al(p, 1), al(q, 1), al(q, -1), al(p, -1)], u*no.x+Vector((0, 0, no.y)), BL if v.get('forma') else 'x' if v.get('liso') else 'pared:#cfc4b4' if v['tipo'] == 'oculo' or v['w'] > 3 else 'pintura:#ece2d0' if v['tipo'] == 'hueco' else MAD)
for c in C:
    if c.get('ext'): continue
    pa = c.get('partes', [c['caja']])
    for b in c.get('piso', pa): hoz(b, 0, 1, c['suelo'])
    for b in pa[:1] if c.get('aire') else pa: hoz(b, c['z'][1], -1, 'madera:#8a5a3a' if c.get('aire') else 'pintura:#f3eee3')
FAC = 'pared:#dba04a'

# ---------- color de cada pared, como en las fotos ----------
def pared(q, x, y, z, nx, ny):
    b = CU[q]['caja']; cx = (b[0]+b[2])/2
    if q == 'trepador': return '#8f4622' if nx < -.5 or (ny < -.5 and x > cx) else '#b8437a'
    if q == 'palos': return '#1b5140' if nx < -.5 or x > cx else '#2b3658'
    if q == 'vitrinas': return '#232226' if abs(nx) > .5 else '#b89461'
    if q in ('cocina', 'lavado') and z < 2.1: return 'azulejo:#f2efe6'
    if q == 'galeria' and abs(nx) > .5: return '#7d1f33'
    return dict(botellas='#3c393d', mascaras='#29282a', barra='#ece2d0', pasocina='#ece2d0', cocina='#ece4d2', lavado='#ece4d2', escI='#ece2d0', escD='#ece2d0', bar='#cdbba0').get(q, '#d9d3c8' if CU[q].get('vacio') else '#dba04a')

# ---------- puertas, ventanas y molduras ----------
def corridas(m, k, z=1):   # tramos de cada muro que dan a un mismo cuarto
    a, u, n, L = base(m); r = []; N = max(2, int(L/.05))
    for i in range(N+1):
        s = L*i/N; p = a+u*s+n*k*(T/2+.08); q = cuarto(p.x, p.y, z)
        if r and r[-1][2] == q: r[-1][1] = s
        else: r.append([s, s, q])
    return [x for x in r if x[2] and x[1]-x[0] > .1]
P2_ = lambda a, u, n, x, d: tuple((a+u*x+n*d)[:2])
ZOC, CORN = [(.03, 0), (.03, .2), (.018, .235), (0, .24)], [(0, -.16), (.03, -.15), (.05, -.07), (.1, -.03), (.12, 0)]
PRIO = ['botellas', 'vitrinas', 'trepador', 'mascaras', 'palos', 'bar', 'barra', 'pasocina', 'cocina', 'lavado', 'tienda', 'escI', 'escD']
for m in P['muros']:
    T = m.get('g', T0); a, u, n, L = base(m); o = lambda s, d, z: tuple(a+u*s+n*d+Vector((0, 0, z))); lado = {}
    for k in (1, -1):
        d = (n.x*k, n.y*k); pt = lambda s: tuple((a+u*s+n*k*T/2)[:2])
        for s0, s1, q in corridas(m, k):
            if q in EXT: p0, p1 = pt(s0), pt(s1); cuad([(*p0, G-.1), (*p1, G-.1), (*p1, -.05), (*p0, -.05)], (*d, 0), 'pared:#b9782e'); continue   # zócalo del primer piso
            if q in ('escI', 'escD') or (q == 'balcon' and not m['vanos']): continue
            hu = sorted((v['en']-v['w']/2-.17, v['en']+v['w']/2+.17) for v in m['vanos'] if v['z'] < .1); s = s0; vac = CU[q].get('vacio')
            for h0, h1 in hu+[(s1, s1)]:
                e = min(h0, s1)
                if e-s > .06: moldura(q, 'pintura:#c9c3b8' if vac else MAD, pt(s), pt(e), d, ZOC, 0)
                s = max(s, h1)
            z = min(CU[q]['z'][1], m['alto']); moldura(q, BL, pt(s0), pt(s1), d, CORN, z)
    for v in m['vanos']:
        if v.get('liso'):
            if v.get('tabla'): x0, x1, zt = v['tabla']; i = 0 if abs(u.x) > .5 else 1; q = cuarto(*(a+u*v['en']+n*.5)[:2], 1); c_ = a+u*0; lo = lambda x, d, zz: o((x-a[i])*u[i], d, zz); caja(q, 'madera:#9a5a30', lo(x0, -T/2-.07, zt), lo(x1, T/2+.07, zt+.045), .6); plano(q, 'luz:#ffcf9a', [lo(x0, T/2+.02, zt-.004), lo(x1, T/2+.02, zt-.004), lo(x1, T/2+.05, zt-.004), lo(x0, T/2+.05, zt-.004)][::-1])
            continue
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
                for i in (-1, 1): caja(q, mc, o(s+i*A2, f, al_-.08), o(s+i*(A2+.13), f+k*.05, h)); caja(q, mc, o(s+i*W2, f, 0), o(s+i*(W2+.1), f+k*.04, al_)); caja(q, mc, o(s+i*(W2-.02), f, al_-.09), o(s+i*(A2+.13), f+k*.07, al_+.02)); caja(q, MAD, o(s+i*(W2+.1), f, 0), o(s+i*(A2+.2), f+k*.03, .22))
                caja(q, mc, o(s-A2-.13, f, h), o(s+A2+.13, f+k*.05, h+.13)); caja(q, mc, o(s-A2-.16, f, h+.13), o(s+A2+.16, f+k*.075, h+.17)); continue
            for i in (-1, 1): caja(q, mc, o(s+i*(W2+.055), f, z), o(s+i*(W2+.135), f+k*.035, z1+.135)); caja(q, mc, o(s+i*W2, f, z), o(s+i*(W2+.055), f+k*.06, z1+.055)); caja(q, mc, o(s+i*(W2+.135), f, z), o(s+i*(W2+.17), f+k*.055, z1+.17))
            caja(q, mc, o(s-W2-.055, f, z1+.055), o(s+W2+.055, f+k*.035, z1+.135)); caja(q, mc, o(s-W2, f, z1), o(s+W2, f+k*.06, z1+.055)); caja(q, mc, o(s-W2-.135, f, z1+.135), o(s+W2+.135, f+k*.055, z1+.17))
            if z > .1: caja(q, mc, o(s-W2-.2, f, z-.07), o(s+W2+.2, f+k*.09, z)); caja(q, mc, o(s-W2-.15, f, z-.2), o(s+W2+.15, f+k*.03, z-.07))
        if z < .1 and w < 3 and t != 'balcon': caja(min((x for x in q2.values() if x), key=lambda x: PRIO.index(x) if x in PRIO else 9), 'madera:#5e3320', o(s-w/2, -T/2-.02, 0), o(s+w/2, T/2+.02, .014), .4)
        qs = [q for q in q2.values() if q]; q = min(qs, key=lambda x: PRIO.index(x) if x in PRIO else 9); k = 1 if q2[1] == q else -1; zt = z+h-.7
        if v.get('forma') == 'palos':
            CS = [['#1f2126', '#1f2126', '#7d4055', '#a58d98', '#a98a35', '#5d2c40', '#3b3f4a'], ['#23452f', '#23452f', '#8fa892', '#b8962e', '#7d4636', '#2c3a33', '#23452f']]; A2, al_ = v['ancho']/2, v['alfeizar']
            for g, x0, x1 in ((0, -A2+.15, -w/2-.12), (1, w/2+.12, A2-.15)):
                cs = CS[g]
                for i in range(12):
                    f0, f1, am = rng.uniform(0, 6), rng.uniform(1.2, 2.1), rng.uniform(.09, .18); xx = x0+(x1-x0)*(i+.5)/13; X = lambda t: xx+am*math.sin(f0+t*f1*math.pi)*min(1, 4*t, 4*(1-t))+(rng.uniform(-.02, .02) if 0 else 0); yy = rng.uniform(-.14, .14)
                    ps = [o(s+X(t), yy+.05*math.sin(f0*2+t*5)*min(1, 4*t, 4*(1-t)), al_+(h-al_)*t) for t in np.linspace(0, 1, 22)]; c = 'laca:'+cs[int(rng.integers(7))]; tubo('palos' if yy*n.y > 0 else 'trepador', c, ps, .0155, 6)
                    for zz, zs in ((al_, .02), (h-.03, .03)): torno('palos', c, o(s+xx, yy, zz), [(0, zs), (.04, zs), (.04, 0)], 7)
            continue
        if t == 'hueco': caja(q, 'acero', o(s-w/2-.05, -T/2-.3, z-.02), o(s+w/2+.05, T/2+.3, z+.012), .5); continue
        if t == 'vaiven':   # dos hojas que se empujan, entreabiertas
            for i in (-1, 1): x = s+i*(w/2-.02); tabla(q, 'puerta', P2_(a, u, n, x, k*.02), P2_(a, u, n, x-i*.24, k*(w/2-.1)), z, z+h-.03)
            continue
        if t == 'paso':
            if not CU[q].get('vacio') and w < 3: plano(q, 'montante', [o(s-w/2, 0, zt), o(s+w/2, 0, zt), o(s+w/2, 0, z+h), o(s-w/2, 0, z+h)]); caja(q, MAD, o(s-w/2, -.05, zt-.05), o(s+w/2, .05, zt+.03))
            continue
        plano(q, 'montante', [o(s-w/2, 0, zt), o(s+w/2, 0, zt), o(s+w/2, 0, z+h), o(s-w/2, 0, z+h)]); caja(q, MAD, o(s-w/2, -.055, zt-.05), o(s+w/2, .055, zt+.03)); P2 = lambda x, d: o(x, d, 0)[:2]
        es = t in ('cerrada', 'vidriera') or (t == 'ventana' and q in ('trepador', 'cocina', 'lavado', 'tienda', 'deposito')); plano(q, 'luz:#6d7f92' if es else 'vidrio', [o(s-k*-w/2, -k*.012, zt), o(s+k*-w/2, -k*.012, zt), o(s+k*-w/2, -k*.012, z+h), o(s-k*-w/2, -k*.012, z+h)][::-1])
        if t == 'cerrada':
            N = 4 if w > 1 else 2
            for i in range(N): x0 = s-w/2+w*i/N; tabla(q, 'puerta', P2(x0+.004, 0), P2(x0+w/N-.004, 0), z, zt-.05)
            continue
        if v.get('vidrio'):   # dos hojas con vidrio, abiertas
            for i in (-1, 1): x = s+i*(w/2-.025); tabla(q, 'hojaVidrio', P2(x, k*(T/2-.06)), P2(x+i*.05, k*(T/2+w/2-.12)), z, zt-.05, .04)
            continue
        if t == 'puerta':   # cuatro hojas plegadas contra el marco
            for i in (-1, 1): x = s+i*(w/2-.03); tabla(q, 'puerta', P2(x, k*(T/2-.1)), P2(x+i*.05, k*(T/2+.24)), z, z+h-.05); tabla(q, 'puerta', P2(x+i*.11, k*(T/2+.24)), P2(x+i*.1, k*(T/2-.06+.04)), z, z+h-.05)
            continue
        N = 4 if w > 1.4 else 3 if t == 'vidriera' else 4
        if t == 'balcon': plano(q, 'calado', [o(s-w/2, .02, .06), o(s+w/2, .02, .06), o(s+w/2, .02, .84), o(s-w/2, .02, .84)], ((0, 0), (w/.4, 0), (w/.4, 1), (0, 1)), 4, 2); caja(q, 'madera:#6d3a22', o(s-w/2, -.05, .84), o(s+w/2, .07, .9)); caja(q, 'madera:#6d3a22', o(s-w/2, -.02, 0), o(s+w/2, .05, .07))
        if t == 'balcon' or v.get('abierta') or (t == 'ventana' and q in ('botellas', 'mascaras', 'bar')):
            for i in (-1, 1): x = s+i*(w/2-.02); tabla(q, 'hojaVidrio', P2(x, k*.08), P2(x+i*.03, k*(.08+w/4)), z+.0, zt-.05, .035); tabla(q, 'puerta', P2(x+i*.045, k*(T/2-.02)), P2(x+i*.09, k*(T/2+.26)), z, zt-.05)
        else:
            for i in range(N): x0 = s-w/2+w*i/N; tabla(q, 'hojaVidrio', P2(x0+.003, 0), P2(x0+w/N-.003, 0), z, zt-.05, .04)
            plano(q, 'luz:'+('#7f8f9d' if q == 'trepador' else '#8d8a7c'), [o(s+k*w/2, -k*.03, z), o(s-k*w/2, -k*.03, z), o(s-k*w/2, -k*.03, zt), o(s+k*w/2, -k*.03, zt)])

# vigas del techo
for c in C:
    if c.get('ext') or c.get('vacio') or c['id'] in ('escI', 'escD'): continue
    for x0, y0, x1, y1 in c.get('partes', [c['caja']])[:1]:
        z = c['z'][1]; mt = 'madera:#7a4c30' if c['id'] == 'balcon' else BL; largo = (x1-x0) > (y1-y0); L = (x1-x0) if largo else (y1-y0); k = max(1, round(L/.78))
        for i in range(k): t = (i+.5)/k*L; caja(c['id'], mt, *(((x0+t-.06, y0, z-.2), (x0+t+.06, y1, z-.002)) if largo else ((x0, y0+t-.06, z-.2), (x1, y0+t+.06, z-.002))), 1.2)

# ---------- escaleras curvas, barandas y fachada ----------
def sector(cx, cy, r0, r1, a0, a1, z0, z1):
    k = max(2, round((a1-a0)/4)); an = [rad(a0+(a1-a0)*i/k) for i in range(k+1)]; X = lambda r, a, z: (cx+math.cos(a)*r, cy+math.sin(a)*r, z); mt = 'marmol:#efe8da'
    rejilla('jardin', mt, lambda u, v: X(r0+(r1-r0)*u, an[0]+(an[-1]-an[0])*v, z1), 4, k, (1.5/1.6, .5)); [rejilla('jardin', mt, lambda u, v: X(r, an[0]+(an[-1]-an[0])*u, z0+(z1-z0)*v), k, 2, (.5, (z1-z0)/1.6), l) for r, l in ((r1, 1), (r0, -1))]
    for ang, l in ((an[0], 1), (an[-1], -1)): rejilla('jardin', mt, lambda u, v: X(r0+(r1-r0)*u, ang, max(z0, z1-.34)+(z1-max(z0, z1-.34))*v), 4, 1, (.9, .2), l)
for g in P['gradas']: sector(*g)
for x0, y0, x1, y1, z0, z1 in P['cajas']: caja('jardin', 'marmol:#efe8da', (x0, y0, z0), (x1, y1, z1), .5)
co = 0
for v in P['vallas']:
    p, r = np.array(v['de']), np.array(v['a']); L = np.linalg.norm(r-p); q = v['q']; h = v['alto']; za, zb = v['z'], v['z2']; k = max(1, round(L/.6)); e = lambda t, z: (*(p+(r-p)*t), za+(zb-za)*t+z)
    for i in range(k): t0_, t1_ = i/k, (i+1)/k; plano(q, 'calado', [e(t0_, .08), e(t1_, .08), e(t1_, h-.05), e(t0_, h-.05)], [(co+L*t0_/.4, 0), (co+L*t1_/.4, 0), (co+L*t1_/.4, 1), (co+L*t0_/.4, 1)], 1, 2)
    co += L/.4; tubo(q, 'madera:#8a4a2c', [e(t, h-.01) for t in np.linspace(0, 1, k+1)], .038, 7); tubo(q, 'madera:#6d3a22', [e(t, .06) for t in np.linspace(0, 1, k+1)], .025, 5)
    for i in range(0, k+1, 3 if L > 2 else k): torno(q, 'madera:#8a4a2c', e(i/k, 0), [(.05, 0), (.05, .1), (.035, .14), (.035, h-.12), (.05, h-.06), (.055, h+.04), (.03, h+.07), (.05, h+.12), (0, h+.17)], 8)
COLU = [(.13, 0), (.13, .1), (.1, .14), (.09, .5), (.12, .9), (.085, 1), (.075, 2.2), (.07, 3.2), (.1, 3.26), (.08, 3.32), (.14, 3.45), (.15, 3.52), (.15, 3.6)]
for q, xs, y, medias, zb in P['porticos']:
    for x in medias:   # columnas apoyadas en el pasamano: base de ocho lados, caña lisa y arriba estriada
        torno(q, 'madera:#6d3a22', (x, y, zb), [(.17, 0), (.17, .08), (.13, .1), (.13, .13)], 8); torno(q, 'madera:#8a4a2c', (x, y, zb+.12), [(.14, 0), (.14, .03), (.11, .07), (.105, .9), (.125, .92), (.125, .95), (.1, .98), (.1, 1.16), (.12, 1.18), (.12, 1.21), (.092, 1.25), (.088, 2.75), (.12, 2.8), (.1, 2.86), (.15, 3.0), (.15, 3.1)], 16)
        for i in range(12): a = 2*math.pi*i/12; tubo(q, 'madera:#6d3a22', [(x+math.cos(a)*.092, y+math.sin(a)*.092, zb+1.4), (x+math.cos(a)*.088, y+math.sin(a)*.088, zb+2.85)], .008, 4)
    with lugar(0, 0, 0, 0, (1, 1, 1.17)):
        for x in xs: torno(q, 'madera:#9a5432', (x, y, 0), COLU, 14); caja(q, 'madera:#8a4a2c', (x-.13, y-.13, 3.6), (x+.1 if x > 0 else x+.13, y+.13, 3.95))
        caja(q, 'madera:#8a4a2c', (xs[0]-.1, y-.09, 3.72), (xs[-1]+.1, y+.09, 3.95), .8)
        for a, b in zip(xs, xs[1:]): n = max(2, round((b-a)/.5)); [plano(q, 'calado', [(a+(b-a)*i/n, y, 3.35), (a+(b-a)*(i+1)/n, y, 3.35), (a+(b-a)*(i+1)/n, y, 3.72), (a+(b-a)*i/n, y, 3.72)], ((0, 0), (2.4, 0), (2.4, 1), (0, 1))) for i in range(n)]

# ---------- paredes de exhibición ----------
MO_ = {x[0]: x[1:] for x in P['montajes'] if x[0] not in ('repisa', 'cordon', 'bajada')}; T = T0
Y0, Y1 = .4, 4.8; X_, Y_, ey, ez = MO_['vitrinas']
with lugar(X_-4.525, Y_-2.6*ey, 0, 0, (1, ey, ez)):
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
X_, Y_, ey, ez = MO_['periodicos']
with lugar(X_+4.525, Y_-2.6*ey, 0, 0, (1, ey, ez)):
    caja('vitrinas', HI, (-4.52, Y0-.05, 0), (-4.3, Y1+.05, .3)); caja('vitrinas', HI, (-4.52, Y0-.05, 0), (-4.45, Y1+.05, 3.72))
    for r in range(5):
        for c in range(13):
            ya, yb, z, d = Y0+c*4.4/13, Y0+(c+1)*4.4/13, 3.7-(r+1)*.68, -4.24+rng.uniform(-.05, .05); u0, u1, v0, v1 = c/13+.004, (c+1)/13-.004, 1-(r+1)/5+.004, 1-r/5-.012; e = .015
            plano('vitrinas', 'periodicos', [(d, ya+e, z), (d, yb-e, z), (d, yb-e, z+.655), (d, ya+e, z+.655)], ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), 1, 2); plano('vitrinas', 'periodicos', [(-4.46, yb-e, z+.655), (-4.46, ya+e, z+.655), (d, ya+e, z+.655), (d, yb-e, z+.655)], ((u0, v1-.03), (u1, v1-.03), (u1, v1), (u0, v1)))
            for y, s in ((ya+e, 1), (yb-e, -1)): p = [(-4.46, y, z), (d, y, z), (d, y, z+.655), (-4.46, y, z+.655)]; plano('vitrinas', 'periodicos', p if s > 0 else [p[1], p[0], p[3], p[2]], ((u0+.02, v0), (u0+.045, v0), (u0+.045, v1), (u0+.02, v1)))
        caja('vitrinas', HI, (-4.46, Y0, 3.7-(r+1)*.68-.02), (-4.3, Y1, 3.7-(r+1)*.68))
    for i in range(4): y = 1+i*1.05; tubo('vitrinas', HI, [(-4.5, y, 4.1), (-3.95, y, 4.12), (-3.9, y, 4.02)], .012, 5); torno('vitrinas', HI, (-3.9, y, 3.93), [(0, .02), (.04, .02), (.045, 0), (.05, .09), (.02, .11)], 8); foco((-3.88, y, 3.92), (-4.3, y, 1.8), 34, '#ffe6c4', 70)
# garrafones a contraluz
X_, Y_, ey, ez = MO_['garrafones']
with lugar(X_+4.525, Y_-17.25*ey, 0, 0, (1, ey, ez)):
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
# frascos con telas: módulos medidos en la foto
X_, bah, top = MO_['frascos']; n = 0
plano('botellas', 'luz:#bfa89e', [(X_-.03, bah[0][0], .3), (X_-.03, bah[-1][1], .3), (X_-.03, bah[-1][1], top-.05), (X_-.03, bah[0][0], top-.05)], nu=6, nv=6)
for i, (y0, y1, k) in enumerate(bah):
    yy = lambda c: y0+(y1-y0)*(c+.5)/k
    for y in (y0, y1+.045): caja('botellas', HI, (X_-.23, y-.045, 0), (X_-.005, y, top))
    for z in (.26, top-.06): caja('botellas', HI, (X_-.23, y1, z), (X_-.005, y0, z+.06))
    for r in range(10):
        z = .38+r*(top-.675)/9; caja('botellas', HI, (X_-.08, y1, z-.012), (X_-.06, y0, z+.012))
        for c in range(k):
            if r == 9 and c in ((4,), (1, 2), (2, 3))[i]: continue
            y = yy(c); a = int(rng.integers(42)); ar, ac = a//7, a % 7; pr_ = [(.05, -.082), (.1, -.075), (.126, -.045), (.13, 0), (.126, .045), (.1, .075), (.05, .082)]; V, F, U = [], [], []; xj = X_-.21
            for rr, d in pr_:
                for j in range(8): b = rad(-92+184*j/7); V.append((xj-math.cos(b)*rr, y-d, z+math.sin(b)*rr)); U.append(((ac+.5+d/.1*.5)/7, 1-(ar+.5-math.sin(b)*rr/.15*.5)/6))
            for e in range(len(pr_)-1): F += [[e*8+j, (e+1)*8+j, (e+1)*8+j+1, e*8+j+1] for j in range(7)]
            pieza('botellas', 'frasco', V, F, U, True, True)
            for s_ in (-1, 1): tubo('botellas', HI, [(X_-.07, y+s_*.105, z), (xj, y+s_*.105, z), (xj, y+s_*.08, z)], .013, 5); tubo('botellas', HI, [(xj, y+s_*.075, z), (xj, y+s_*.1, z)], .03, 8, True)
# marcos con luz sobre los sofás
for q, x, y, g, ma, c, w, h, z in P['marcos']:
    with lugar(x, y, 0, g): mu.marco(q, w, h, z, ma, c)
# máscaras
for i, (n, x, y, g) in enumerate(P['mascaras']):
    with lugar(x, y, 0, g):
        mu.mascara('mascaras', int(n[1])); mu.corchetes('mascaras', dict(m0='#d42a22', m1='#6a2a8c', m2='#e8641f', m3='#2f9a3a', m4='#2350b8', m5='#e2b41f')[n])
    a = rad(g); d = (math.sin(a), -math.cos(a)); foco((x+d[0]*1.2, y+d[1]*1.2, 4.35), (x, y, 1.9), 230, '#fff0dc', 46, .03, .8); torno('mascaras', HI, (x+d[0]*1.2, y+d[1]*1.2, 4.37), [(0, .02), (.045, .02), (.05, 0), (.055, .14), (.02, .16), (.012, .28)], 9)

# ---------- barra ----------
bx, by, hx, hy = MO_['barra']; q = 'barra'; F_ = .5
with lugar(bx, by):
    for a, b in (((-hx, -hy), (hx, -hy+F_)), ((-hx, hy-F_), (hx, hy)), ((-hx, -hy+F_), (-hx+F_, hy-F_)), ((hx-F_, -hy+F_), (hx, hy-F_))):
        caja(q, 'madera:#8a4a2c', (*a, 0), (*b, 1.04), .5); caja(q, 'acero', (a[0]-.07 if a[0] == -hx else a[0], a[1]-.07 if a[1] == -hy else a[1], 1.04), (b[0]+.07 if b[0] == hx else b[0], b[1]+.07 if b[1] == hy else b[1], 1.09), .4)
    for s, l, d in ((0, hx, hy), (90, hy, hx), (180, hx, hy), (270, hy, hx)):   # l: medio largo del lado, d: distancia al centro
        with lugar(0, 0, 0, s):
            k = round(2*l/.64)
            for i in range(k): p_ = 2*l/k; x = -l+i*p_; caja(q, 'madera:#a0572f', (x+.06, -d-.03, .16), (x+p_-.06, -d, .9), .5); caja(q, 'madera:#6d3a22', (x+.12, -d-.04, .22), (x+p_-.12, -d-.028, .84), .5)
            tubo(q, 'laca:#c79a4b', [(-l-.05+i*(2*l+.1)/6, -d-.17, .2) for i in range(7)], .022, 7); [tubo(q, 'laca:#c79a4b', [(x, -d, .2), (x, -d-.17, .2)], .014, 5) for x in (-l*.8, 0, l*.8)]
            for i in range(round((2*l-1.1)/.17)):
                x = -l+.62+i*.17; c = ['#2f5a34', '#7a3d16', '#d8d2be', '#a86a1c', '#28405c', '#8a1f2a', '#c9b06a'][int(rng.integers(7))]
                if rng.random() < .8: torno(q, 'cristal:'+c, (x, -d+.42+rng.uniform(-.03, .03), 1.09), [(0, 0), (.036, 0), (.038, .02), (.038, .17), (.03, .21), (.013, .25), (.012, .31), (.016, .312), (.016, .33), (0, .33)], 8, rng.uniform(.85, 1.08))
            for i in range(3): torno(q, 'cristal:#e8eef0', (-l*.7+i*l*.66+rng.uniform(-.2, .2), -d+.12, 1.09), [(0, .004), (.034, .004), (.036, .1), (.03, .1), (.028, .012), (0, .012)], 9)
    rx, ry = hx-.18, hy-.18; zb, zc = 2.12, 3.18; per = 4*(rx+ry); va = 0   # techito de flecos
    for a, b in (((-rx, -ry), (rx, -ry)), ((rx, -ry), (rx, ry)), ((rx, ry), (-rx, ry)), ((-rx, ry), (-rx, -ry))):
        d = np.array(b)-np.array(a); lar = np.linalg.norm(d); d = d/lar; n_ = np.array([d[1], -d[0]]); K = round(lar/.0465)
        for capa in (0, 1):
            for i in range(K):
                t = (i+.5+capa*.5)/K; p = np.array(a)+(np.array(b)-np.array(a))*t+n_*(-.05*capa+rng.uniform(-.012, .012)); u_ = ((va+t*lar)/per+.25) % 1; g = lar/K*.43; V, U = [], []; fa, zz = rng.uniform(0, 6), zb+rng.uniform(-.05, .13)
                for j in range(7): v = j/6; s_ = n_*.018*math.sin(fa+v*9); gi = .5*math.sin(fa*2+v*6); e = d*g*math.cos(gi)+n_*g*math.sin(gi); V += [(*(p-e+s_), zc+(zz-zc)*v), (*(p+e+s_), zc+(zz-zc)*v)]; U += [(u_, 1-v*.98-.01)]*2
                pieza(q, 'flecos', V, [[j*2, j*2+1, j*2+3, j*2+2][::-1] for j in range(6)], U, False, True)
        va += lar; caja(q, HI, (min(a[0], b[0])-.05, min(a[1], b[1])-.05, zc), (max(a[0], b[0])+.05, max(a[1], b[1])+.05, zc+.1))
        plano(q, 'luz:#fff0c8', [(*(np.array(a)+n_*.055), zc-.03), (*(np.array(b)+n_*.055), zc-.03), (*(np.array(b)+n_*.055), zc), (*(np.array(a)+n_*.055), zc)])
    caja(q, HI, (-rx, -ry, zc+.05), (rx, ry, zc+.09), .6); [tubo(q, HI, [(x, y, zc+.09), (x, y, CU['barra']['z'][1])], .012, 5) for x in (-rx+.2, rx-.2) for y in (-ry+.2, ry-.2)]
def repisa(x0, x1, y, s):   # tabla angosta contra la pared, con bancos
    caja('barra', 'madera:#8a4a2c', (x0, y, .98), (x1, y+s*.42, 1.04), .5); [caja('barra', HI, (x-.02, y, .72), (x+.02, y+s*.36, .98)) for x in np.linspace(x0+.15, x1-.15, 4)]
def barraLarga(x0, y0, x1, y1, q='bar'):   # barra larga del salón del bar, con estante atrás
    mt, md = 'madera:#8a6a4c', 'madera:#6f543c'
    for a, b in (((x0, y0), (x0+.5, y1)), ((x0+.5, y0), (x1, y0+.3)), ((x0+.5, y1-.3), (x1, y1))): caja(q, md, (*a, 0), (*b, 1.04), .6); caja(q, mt, (a[0]-(.06 if a[0] == x0 else 0), a[1]-.05, 1.04), (b[0]+.02, b[1]+.05, 1.1), .6)
    k = round((y1-y0)/.7); [caja(q, mt, (x0-.03, y0+(y1-y0)*i/k+.07, .16), (x0, y0+(y1-y0)*(i+1)/k-.07, .9), .5) for i in range(k)]; tubo(q, 'laca:#c79a4b', [(x0-.17, y, .2) for y in np.linspace(y0, y1, 8)], .022, 7)
    caja(q, md, (x1-.36, y0+.3, 0), (x1, y1-.3, .92), .6); caja(q, mt, (x1-.38, y0+.3, .92), (x1, y1-.3, .96), .6)
    for z in (1.42, 1.9, 2.38): caja(q, mt, (x1-.26, y0+.55, z), (x1, y1-.55, z+.035), .6); plano(q, 'luz:#ffdca8', [(x1-.05, y0+.6, z-.004), (x1-.05, y1-.6, z-.004), (x1-.09, y1-.6, z-.004), (x1-.09, y0+.6, z-.004)])
    for z in (.96, 1.455, 1.935):
        for y in np.arange(y0+.7, y1-.65, .13):
            if rng.random() < .82: torno(q, 'cristal:'+['#2f5a34', '#7a3d16', '#d8d2be', '#a86a1c', '#28405c', '#8a1f2a', '#c9b06a'][int(rng.integers(7))], (x1-.13+rng.uniform(-.02, .02), y, z), [(0, 0), (.036, 0), (.038, .02), (.038, .17), (.03, .21), (.013, .25), (.012, .31), (.016, .33), (0, .33)], 8, rng.uniform(.85, 1.08))
def cordon(x, y0, y1, q='barra'):   # cierra el paso a la escalera que baja
    for y in (y0, y1): torno(q, 'laca:#c79a4b', (x, y, 0), [(.15, 0), (.14, .02), (.02, .04), (.02, .9), (.035, .93), (0, .97)], 12)
    tubo(q, 'tela:#7d1f33', [(x, y0+(y1-y0)*i/14, .86-.22*4*(i/14)*(1-i/14)) for i in range(15)], .022, 8)
def bajada(xa, xb, y0, y1, n):   # escalera recta al primer piso
    q = 'escI' if xa < 0 else 'escD'; s = 1 if xb > xa else -1; a_, al = abs(xb-xa)/(n-1), -G/n
    for i in range(n-1): x = xa+s*a_*i; z = -al*(i+1); caja(q, 'madera:#7a4c39', (x, y0, z-.04), (x+s*(a_+.03), y1, z), .8); cuad([(x, y0, z), (x, y1, z), (x, y1, z+al), (x, y0, z+al)], (s, 0, 0), 'pintura:#d8cdb8')
    lim = [b for b in CU[q]['caja']]; x2 = xb+s*.0
    for y, ny in ((y0, 1), (y1, -1)): cuad([(xa, y, G), (x2+s*1.3, y, G), (x2+s*1.3, y, 0), (xa, y, 0)], (0, ny, 0), 'pared:#ece2d0'); tubo(q, 'madera:#8a4a2c', [(xa, y+ny*.06, .9), (xb, y+ny*.06, .9+G)], .025, 6)
    cuad([(xb, y0, G), (x2+s*1.3, y0, G), (x2+s*1.3, y1, G), (xb, y1, G)], (0, 0, 1), 'duelas:#7a4c39')
for f, *a in P['montajes']:
    if f in ('repisa', 'barraLarga', 'cordon', 'bajada'): globals()[f](*a)

# ---------- muebles, plantas, jardín ----------
for m in P['muebles']:
    n_ = {k: len(v) for k, v in LOTE.items()}
    with lugar(*m['en'], 0, m['giro'], (m.get('ancho', 1), 1, 1)): getattr(mu, m['t'])(m['q'], m)
    if 'alto' in m:   # alto real medido en las fotos: se ajusta sólo del asiento para arriba
        nu = [(k, i) for k, v in LOTE.items() for i in range(n_.get(k, 0), len(v))]; zm = max(LOTE[k][i][0][:, 2].max() for k, i in nu)
        for k, i in nu: V = LOTE[k][i][0]; V[:, 2] = np.where(V[:, 2] > .46, .46+(V[:, 2]-.46)*(m['alto']-.46)/(zm-.46), V[:, 2])
[getattr(cocina, f)(*a) for f, *a in P['cocina']]
for x, y in P['aranas']: mu.arana('vitrinas', x, y, CU['vitrinas']['z'][1], 2.24)
for p in P['plantas']: x, y, z = p['en']; mu.planta(p['q'], x, y, z, 1.45 if p['q'] != 'jardin' else 1.2)
GR = ['#2f5d2a', '#3f6b2a', '#4f7f33', '#28502a']
def arbol(x, y, e=1, cae=1, q='jardin'):
    tubo(q, 'madera:#6b4a35', [(x, y, -2.5), (x+.1, y+.08, -1), (x-.08, y, .6*e), (x+.12, y+.05, 1.8*e)], [.24, .19, .16, .1], 9)
    for i in range(7):
        a = i*.9; b = (x+math.cos(a)*1.7*e, y+math.sin(a)*1.7*e, (2.3+.5*(i % 3))*e); tubo(q, 'madera:#5a3d2c', [(x, y, .5*e), ((x+b[0])/2, (y+b[1])/2, 1.9*e), b], [.09, .06, .025], 6); hojas(q, b, 1.25*e, 200, .3, GR, .75)
        for j in range(4 if cae else 0): c = (b[0]+rng.uniform(-.9, .9), b[1]+rng.uniform(-.9, .9)); [hojas(q, (c[0], c[1], b[2]-.4-k*.42), .16, 12, .24, GR, 1.4) for k in range(5)]
def guirnalda(q, a, b, cae, n):
    f = lambda t: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-cae*4*t*(1-t)); tubo(q, HI, [f(i/14) for i in range(15)], .005, 3)
    for i in range(n): x, y, z = f((i+.5)/n); bombilla(q, (x, y, z-.035), .26, .02)
for g in P['guirnaldas']: guirnalda(*g)
def rejas(x0, x1, y, z0, paso):
    z1 = G+2.1; n = max(2, round((x1-x0)/.15))
    for i in range(n+1): x = x0+(x1-x0)*i/n; tubo('jardin', HI, [(x, y, z0), (x, y, z1)], .011, 4); torno('jardin', HI, (x, y, z1), [(.012, 0), (.026, .03), (0, .12)], 4)
    for z in (z0+.1, z1-.14): tubo('jardin', HI, [(x0, y, z), (x1, y, z)], .018, 4)
def camino(L):
    for x0, y0, x1, y1 in L: mu.rejilla('jardin', 'empedrado', lambda u, v: (x0+(x1-x0)*u, y0+(y1-y0)*v, G+.014), max(2, round((x1-x0)/1.2)), max(2, round((y1-y0)/1.2)), ((x1-x0)/2, (y1-y0)/2))
def puente(x0, x1, y0, y1):
    caja('balcon', 'madera:#6d3a22', (x0-.06, y0, -.3), (x1+.06, y1, -.012), .8); [caja('patio', 'pintura:#5a5148', (x, y-.07, G), (x+.14, y+.07, -.3)) for x in (x0, x1-.14) for y in (y0+1.7, y0+3.6)]
def calle(y):
    caja('jardin', 'pintura:#8d8579', (-20, y-2.2, G-.2), (20, y, G-.02), 3); caja('jardin', 'pintura:#3a3b3f', (-20, y-10, G-.3), (20, y-2.2, G-.15), 3); caja('jardin', 'pintura:#8d8579', (-20, y-11.5, G-.2), (20, y-10, G-.02), 3); x = -20; y -= 11.5
    for i, (w, h, c) in enumerate(((6, 5.4, '#b5533c'), (7, 7.6, '#8fa0a8'), (6, 4.8, '#d9a441'), (7.5, 6.9, '#b7a28c'), (7, 5.9, '#cf8f84'), (6.5, 7.4, '#3f6f86'))):
        caja('jardin', 'pared:'+c, (x, y-2.5, G-.2), (x+w-.05, y, h-1.6), 2); caja('jardin', BL, (x-.05, y-.1, h-1.9), (x+w, y+.2, h-1.6), 3)
        for k in range(int(w//1.9)):
            for z in ([-1.4, 1.9] if h > 5 else [-1.4]): xx = x+1.1+k*1.9; caja('jardin', BL, (xx-.55, y-.02, z-.1), (xx+.55, y+.08, z+2.2), 3); caja('jardin', 'luz:#ffb765' if rng.random() < .5 else HI, (xx-.43, y+.04, z), (xx+.43, y+.11, z+2.08), 3)
        x += w
def arco(q, mat, x, y, z, w, h, n=10): pu = [(x-w/2, y, z)]+[(x-w/2*math.cos(math.pi*i/n), y, z+h-w/2+w/2*math.sin(math.pi*i/n)) for i in range(n+1)]+[(x+w/2, y, z)]; pieza(q, mat, pu, [[0, i+1, i] for i in range(1, len(pu)-1)], [((p[0]-x)/w+.5, (p[2]-z)/h) for p in pu], False, True)
def anexo(x0, x1, y):   # casa amarilla del fondo: remate curvo con borde blanco y puertas en arco, como se ve en las fotos desde las ventanas
    am = 'pared:#e0a848'; curva = lambda x: .75+2.35/(1+math.exp((abs(x)-11.2)*1.9)); N = 36; X = [x0+(x1-x0)*i/N for i in range(N+1)]
    for a, b in zip(X, X[1:]): cuad([(a, y, G), (b, y, G), (b, y, curva(b)), (a, y, curva(a))], (0, -1, 0), am); [plano('patio', BL, p) for p in ([(a, y-.12, curva(a)), (b, y-.12, curva(b)), (b, y-.12, curva(b)+.12), (a, y-.12, curva(a)+.12)], [(a, y-.12, curva(a)+.12), (b, y-.12, curva(b)+.12), (b, y+.1, curva(b)+.12), (a, y+.1, curva(a)+.12)])]
    cuad([(x0, y+.4, 0), (x1, y+.4, 0), (x1, y+.4, 4.2), (x0, y+.4, 4.2)], (0, -1, 0), 'pared:#a9abb3')
    for x, z, w, h in [(0, 0, 1.15, 2.35)]+[(s*x, G, 1.1, 2.0) for s in (-1, 1) for x in (.0, 5.45, 7.8) if x]+[(s*x, .35, .95, 1.5) for s in (-1, 1) for x in (3.2, 5.6, 8.0)]: arco('patio', BL, x, y-.02, z, w+.26, h+.13); arco('patio', 'madera:#6d3a22', x, y-.035, z, w, h); arco('patio', 'luz:#d9a25a' if z > 0 else 'luz:#8a5a34', x, y-.045, z+(.1 if z > 0 else 1.0), w-.24, h-(.24 if z > 0 else 1.15))
def mesaLarga(q, x, y, z, g):
    with lugar(x, y, z, g): caja(q, 'madera:#7a4428', (-.75, -.34, .71), (.75, .34, .75), .8); [caja(q, 'madera:#5e3320', (a-.03, b-.03, 0), (a+.03, b+.03, .71)) for a in (-.68, .68) for b in (-.27, .27)]
    for a in (-.36, .36):
        for s in (-1, 1):
            c_, n_ = math.cos(rad(g)), math.sin(rad(g)); u, v = a, s*.6
            with lugar(x+c_*u-n_*v, y+n_*u+c_*v, z, g+(0 if s > 0 else 180)): caja(q, 'madera:#8a5230', (-.2, -.2, .42), (.2, .2, .46)); caja(q, 'madera:#8a5230', (-.2, .17, .46), (.2, .2, .86)); [caja(q, 'madera:#5e3320', (i-.018, j-.018, 0), (i+.018, j+.018, .42)) for i in (-.18, .18) for j in (-.18, .18)]
def tambor(q, x, y, r, h):   # remate redondo y calado de la baranda, con luz adentro
    rejilla = mu.rejilla; rejilla(q, 'calado', lambda u, v: (x+math.cos(2*math.pi*u)*r, y+math.sin(2*math.pi*u)*r, .1+(h-.16)*v), 18, 2, (2*math.pi*r/.4, 1)); torno(q, 'madera:#8a4a2c', (x, y, 0), [(r+.05, 0), (r+.05, .06), (r, .1)], 18); torno(q, 'madera:#8a4a2c', (x, y, h-.07), [(r, 0), (r+.07, .03), (r+.07, .07), (0, .08)], 18); torno(q, 'luz:#ffc27a', (x, y, .12), [(.05, 0), (.05, h-.25), (0, h-.24)], 8)
FN = dict(tambor=tambor, cuad=cuad, hoz=hoz, caja=caja, moldura=moldura, torno=torno, tubo=tubo, plano=plano, rejas=rejas, camino=camino, puente=puente, calle=calle, anexo=anexo, arbol=arbol, mesaLarga=mesaLarga)
for f, *a in P['piezas']: FN[f](*a)

# ---------- luces ----------
for f, *a in P['luces']:
    if f == 'trepa': x, y = a; [area((x+.07, y+d, float(mu.PERFIL(d))+.05), (x-.04, y+d, 3), 6.5, '#ff6a98', .52, .05) for d in np.arange(-2.05, 2.3, .52)]
    else: dict(luz=luz, foco=foco, area=area)[f](*a)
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
H_ = CU['trepador']['z'][1]; b_ = CU['trepador']['caja']; cx_ = (b_[0]+b_[2])/2
ejes = [sorted({round(p[e], 3) for m in P['muros'] for p in (m['de'], m['a']) if abs(m['de'][e]-m['a'][e]) < 1e-6}) for e in (0, 1)]
for i, ks in ((0, ejes[0]+[cx_, cx_+1.2]), (1, ejes[1]), (2, (0, 2.1, H_))):
    for k in ks: co_, no = [0, 0, 0], [0, 0, 0]; co_[i], no[i] = k, 1; bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co_, plane_no=no, dist=1e-4)
bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.normal_update(); quitar, final = [], []
for f in bm.faces:
    ce, n = f.calc_center_median(), f.normal; p = ce+n*.07; m = mats[f.material_index]; q = cuarto(p.x, p.y, p.z)
    if q is None and m != 'x': q = 'jardin' if p.y < 4.9 else 'patio'
    if q in EXT and m == 'x' and ce.z > H_+.02: q = None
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
