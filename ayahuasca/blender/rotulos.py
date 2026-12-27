# Pone los números y nombres de los cuartos sobre la vista aérea. Uso: python rotulos.py <aerea.png> <salida.png> <fuente título> <fuente texto>
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); P = json.load(open(sys.argv[1]+'.json')); W, H = im.size; k = W/1600
FT = lambda s: ImageFont.truetype(sys.argv[3], int(s*k)); F = lambda s: ImageFont.truetype(sys.argv[4], int(s*k))
sombra = Image.new('RGBA', im.size, (0, 0, 0, 0)); capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds, d = ImageDraw.Draw(sombra), ImageDraw.Draw(capa); CR, OS, MO = (255, 250, 240, 255), (43, 22, 34, 255), (200, 36, 110, 255)
def pill(x, y, t, f, fondo, tinta, px=18, py=10):
    a = d.textbbox((0, 0), t, font=f, anchor='mm'); w, h = (a[2]-a[0])/2+px*k, f.size*.5+py*k; b = [x-w, y-h, x+w, y+h]; ds.rounded_rectangle([b[0], b[1]+5*k, b[2], b[3]+5*k], h, fill=(0, 0, 0, 150)); d.rounded_rectangle(b, h, fill=fondo); d.text((x, y), t, font=f, fill=tinta, anchor='mm'); return b
def cuarto(n, ref, t, dx=0, dy=0, vacio=0):
    MO = (112, 104, 98, 255) if vacio else (200, 36, 110, 255)
    x, y = P[ref][0]*W+dx*k, P[ref][1]*H+dy*k; b = pill(x, y+26*k, t, F(38), CR, OS); q = 33*k; cy = b[1]-22*k; ds.ellipse([x-q, cy-q+5*k, x+q, cy+q+5*k], fill=(0, 0, 0, 150)); d.ellipse([x-q, cy-q, x+q, cy+q], fill=MO, outline=CR, width=int(4*k)); d.text((x, cy), str(n), font=F(42), fill=CR, anchor='mm')
def muro(ref, t):   # etiqueta parada sobre el muro que nombra
    f = F(28); w = int(d.textlength(t, font=f)+32*k); h = int(44*k); q = Image.new('RGBA', (w, h), (0, 0, 0, 0)); e = ImageDraw.Draw(q); e.rounded_rectangle([0, 0, w-1, h-1], h/2, fill=OS); e.text((w/2, h/2), t, font=f, fill=CR, anchor='mm'); q = q.rotate(90, expand=True); capa.alpha_composite(q, (int(P[ref][0]*W-h/2), int(P[ref][1]*H-w/2)))
def chico(ref, t, vacio=0): pill(P[ref][0]*W, P[ref][1]*H, t, F(29), (112, 104, 98, 255) if vacio else OS, CR, 16, 8)
def duda(ref):
    x, y = P[ref][0]*W, P[ref][1]*H; q = 24*k; d.ellipse([x-q, y-q, x+q, y+q], fill=(112, 104, 98, 255), outline=CR, width=int(3*k)); d.text((x, y), '?', font=F(32), fill=CR, anchor='mm')
def nota(x, y, t, a):   # etiqueta chica con una línea hasta lo que nombra
    b = pill(x*k, y*k, t, F(29), OS, CR, 15, 8); ax, ay = a[0]*k, a[1]*k; ex = min(max(ax, b[0]+20*k), b[2]-20*k); ey = b[1] if ay < b[1] else b[3] if ay > b[3] else y*k
    if ey == y*k: ex = b[0] if ax < b[0] else b[2]
    d.line([(ex, ey), (ax, ay)], fill=OS, width=int(5*k)); d.ellipse([ax-9*k, ay-9*k, ax+9*k, ay+9*k], fill=CR, outline=OS, width=int(4*k))
for a in json.load(open(sys.argv[5])): dict(c=cuarto, m=muro, p=chico, q=duda, n=nota)[a[0]](*a[1:])
d.text((56*k, 62*k), 'Ayahuasca', font=FT(74), fill=CR, anchor='lm'); d.text((W-56*k, 62*k), 'Vista desde arriba, sin techo', font=F(33), fill=CR, anchor='rm'); d.ellipse([56*k, H-78*k, 92*k, H-42*k], fill=(112, 104, 98, 255), outline=CR, width=int(3*k)); d.text((106*k, H-60*k), 'Gris: falta foto', font=F(31), fill=CR, anchor='lm')
im = im.convert('RGBA'); im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(9*k))); im.alpha_composite(capa); im.convert('RGB').save(sys.argv[2], quality=93)
