# Dibuja los motivos propios: losetas hidráulicas, vitrales, tapices y etiquetas. Todo es provisional.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(7)
hx = lambda s: np.array([int(s[i:i+2], 16) for i in (1, 3, 5)], float)
def pinta(m, a, c): return m*(1-a[..., None]) + hx(c)*a[..., None]
def borde(d, w=.02): return np.clip(.5 - d/w, 0, 1)            # d<0 = adentro
def loseta(n, estilo):
    v, u = np.mgrid[-1:1:n*1j, -1:1:n*1j]; r = np.hypot(u, v); t = np.arctan2(v, u); a, b = abs(u), abs(v)
    k = np.minimum(a, b); K = np.maximum(a, b); rc = np.hypot(a-1, b-1)
    if estilo == 'A':
        m = np.ones((n, n, 3))*hx('#e9dcc0'); m = pinta(m, borde(r-.93), '#7c2a2a'); m = pinta(m, borde(r-.86), '#e9dcc0')
        m = pinta(m, borde(r-.80*(.55+.45*abs(np.cos(4*t)))), '#2f5d5a'); m = pinta(m, borde(r-.62*(.45+.55*abs(np.cos(4*t)))), '#e9dcc0')
        m = pinta(m, borde(r-.40*(.7+.3*np.cos(8*t))), '#c8893a'); m = pinta(m, borde(r-.14), '#7c2a2a'); m = pinta(m, borde(rc-.34), '#2f5d5a'); m = pinta(m, borde(rc-.2), '#c8893a')
    elif estilo == 'B':
        m = np.ones((n, n, 3))*hx('#20414c'); m = pinta(m, borde(a+b-1.0), '#dfe3d6'); m = pinta(m, borde(a+b-.88), '#20414c')
        m = pinta(m, borde(r-.6*(.5+.5*abs(np.cos(2*t)))), '#d9b36a'); m = pinta(m, borde(r-.42*(.5+.5*abs(np.cos(2*t)))), '#dfe3d6'); m = pinta(m, borde(r-.12), '#8f3b2e')
        m = pinta(m, borde(rc-.55), '#dfe3d6'); m = pinta(m, borde(rc-.45), '#8f3b2e'); m = pinta(m, borde(rc-.25), '#d9b36a')
    else:
        m = np.ones((n, n, 3))*hx('#d9c8a4'); m = pinta(m, borde(np.where((u*v) > 0, 0-.1, .1)), '#3a3230')
        m = pinta(m, borde(r-.62), '#d9c8a4'); m = pinta(m, borde(r-.54), '#96492f'); m = pinta(m, borde(np.minimum(a, b)*2.2+K-.5), '#d9c8a4'); m = pinta(m, borde(rc-.3), '#96492f')
    return m
def piso(estilo, n=256):
    t = loseta(n, estilo); s = np.vstack([np.hstack([t*(1+rng.uniform(-.09, .06)) for _ in range(4)]) for _ in range(4)])
    g = np.arange(n*4) % n; j = (np.minimum(g, n-g) < 2); s[j, :] *= .55; s[:, j] *= .55
    mancha = Image.fromarray(rng.integers(0, 255, (24, 24), dtype=np.uint8)).resize((n*4, n*4), 3)
    return s*(.88+.17*np.asarray(mancha)[..., None]/255)
def guarda(m, p): Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)).save(p)
def pared(p):
    a = sum(np.asarray(Image.fromarray(rng.integers(0, 255, (k, k), dtype=np.uint8)).resize((512, 512), 3), float)*w for k, w in ((6, .5), (18, .3), (70, .2)))/255
    guarda(np.repeat((222+30*a)[..., None], 3, 2), p)
def vitral(p, w=768, h=860):
    im = Image.new('RGB', (w, h), '#15100c'); d = ImageDraw.Draw(im); cx, cy = w/2, h*.52
    pal = ['#d8502e', '#e9a233', '#2f8f86', '#1f5a86', '#7d2f6b', '#f0d28a', '#4d8c3f']
    for k in range(9, 0, -1):
        R0, R1, n = (k-1)*66, k*66, 8 if k < 3 else 16 if k < 6 else 24
        for i in range(n):
            a0, a1 = (i+(k % 2)/2)/n*2*np.pi+.012, (i+1+(k % 2)/2)/n*2*np.pi-.012; tt = np.linspace(a0, a1, 10); mid = 9 if k % 2 else 0
            pts = [(cx+np.cos(q)*(R1-6+(mid*np.sin((q-a0)/(a1-a0)*np.pi))), cy+np.sin(q)*(R1-6+(mid*np.sin((q-a0)/(a1-a0)*np.pi)))) for q in tt]+[(cx+np.cos(q)*(R0+4), cy+np.sin(q)*(R0+4)) for q in tt[::-1]]
            c = hx(pal[(k*2+(i % 2)*3) % 7])*rng.uniform(.82, 1.12); d.polygon(pts, fill=tuple(int(min(255, x)) for x in c))
    d.ellipse([cx-50, cy-50, cx+50, cy+50], fill='#f6dc96')
    g = np.asarray(im.filter(ImageFilter.GaussianBlur(1)), float)*(.86+.2*np.asarray(Image.fromarray(rng.integers(0, 255, (90, 90), dtype=np.uint8)).resize((w, h), 3))[..., None]/255)
    guarda(g, p)
def tapiz(p, i, w=640, h=480):
    P = [['#5c1720', '#e2a13a', '#d8d0bd', '#1f4f55', '#c2502e'], ['#1d2f3a', '#d9793a', '#e8d7ac', '#8d2d35', '#3f8078'], ['#2c2320', '#c33b2f', '#eac06a', '#e8dfca', '#3b6d59'], ['#e4d3ac', '#a5322c', '#23535c', '#d98a2b', '#2d2523']][i]
    c = 16; nx, ny = w//c, h//c; G = np.zeros((ny, nx), int); q = 5+i
    for y in range(ny):
        f = y % (4*q+2)
        for x in range(nx):
            if f < 2: G[y, x] = 1 if (x//2) % 2 == f else 3
            else:
                e = abs((x % (2*q)) - q + .5); g = abs((f-2) - 2*q + .5)/2; s = int(e)+int(g)
                G[y, x] = [2, 4, 1, 0, 3, 0, 0, 4, 0, 0, 0, 0][min(11, s if i % 2 else abs(s-2)+(s > q)*2)]
    m = np.array([hx(s) for s in P])[np.repeat(np.repeat(G, c, 0), c, 1)]
    hilo = (.86+.14*np.sin(np.arange(w)*np.pi/2))[None, :, None]*(.9+.1*np.sin(np.arange(h)*np.pi/1.5))[:, None, None]
    guarda(m*hilo*rng.uniform(.93, 1.05, (h, w, 1)), p)
def todo(d):
    for e in 'ABC': guarda(piso(e), f'{d}/loseta{e}.png')
    pared(f'{d}/pared.png'); vitral(f'{d}/vitral.png')
    for i in range(4): tapiz(f'{d}/arte{i}.png', i)
if __name__ == '__main__':
    import sys; todo(sys.argv[1])
