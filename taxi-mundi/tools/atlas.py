# Trim sheet: una sola imagen viste todos los edificios, toldos, letreros y hojas.
# Uso: python atlas.py <salida.png>   (celdas de 256 px en una hoja de 2048)
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np
random.seed(6); np.random.seed(6)
U=256; A=Image.new('RGBA',(2048,2048),(255,255,255,255))
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in(0,2,4))
def mix(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
def grad(w,h,a,b,horiz=False):
    a,b=np.array(hx(a),float),np.array(hx(b),float); t=np.linspace(0,1,w if horiz else h)
    g=a[None]*(1-t[:,None])+b[None]*t[:,None]
    im=np.repeat(g[None],h,0) if horiz else np.repeat(g[:,None],w,1)
    return Image.fromarray(im.astype('uint8')).convert('RGBA')
def put(im,c,r): A.paste(im,(int(c*U),int(r*U)))
def glow(im,x,y,rad,col,a=200):
    g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    for k in range(12,0,-1): d.ellipse([x-rad*k/12,y-rad*k/12,x+rad*k/12,y+rad*k/12],fill=hx(col)+(int(a*(1-k/12)**1.6),))
    im.alpha_composite(g)
def noise(w,h,base,amp,scale=1):
    n=np.random.rand(max(1,h//scale),max(1,w//scale)); n=np.array(Image.fromarray((n*255).astype('uint8')).resize((w,h),Image.BICUBIC),float)/255-.5
    b=np.array(hx(base),float)[None,None]+n[...,None]*amp; return Image.fromarray(np.clip(b,0,255).astype('uint8')).convert('RGBA')
def font(sz,bold=True):
    for f in['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']:
        try: return ImageFont.truetype(f,sz)
        except Exception: pass
    return ImageFont.load_default(sz)

# ---------- ventanas ----------
def interior(w,h,lit,seed):
    r=random.Random(seed)
    if lit:
        im=grad(w,h,'#ffcf7d','#f0913f'); d=ImageDraw.Draw(im)
        d.rectangle([0,h*.82,w,h],fill=hx('#b8642f')+(255,))
        for _ in range(3):
            x=r.uniform(.1,.9)*w; bw=r.uniform(.08,.18)*w; bh=r.uniform(.2,.45)*h
            d.rounded_rectangle([x-bw/2,h*.86-bh,x+bw/2,h*.9],6,fill=mix(hx('#c9743a'),hx('#8a4630'),r.random())+(255,))
        x=r.uniform(.3,.7)*w; d.line([x,0,x,h*.2],fill=hx('#6b3a2a')+(255,),width=3); glow(im,x,h*.26,h*.42,'#fff3c4',230); d.ellipse([x-12,h*.2,x+12,h*.2+20],fill=(255,250,225,255))
    else:
        im=grad(w,h,'#8f7fc0','#e9a9c0'); d=ImageDraw.Draw(im)
        d.polygon([(0,h*.7),(w*.55,0),(w*.8,0),(w*.1,h)],fill=(255,225,235,255)); im=Image.blend(im,grad(w,h,'#7d73b8','#d99dbb'),.55)
    return im
def curtains(im,col,k=.2):
    w,h=im.size; d=ImageDraw.Draw(im)
    for s in(0,1):
        for i in range(5):
            x0=(i/5*k*w) if s==0 else w-(i+1)/5*k*w; c=mix(hx(col),(120,80,90),.12*(i%2)+.05*i); d.rectangle([x0,0,x0+k*w/5+1,h],fill=c+(255,))
def frame(im,col,bars_v,bars_h,t=12):
    w,h=im.size; d=ImageDraw.Draw(im); c=hx(col)+(255,)
    d.rectangle([0,0,w-1,h-1],outline=c,width=t)
    for b in bars_v: d.rectangle([b*w-t/3,0,b*w+t/3,h],fill=c)
    for b in bars_h: d.rectangle([0,b*h-t/3,w,b*h+t/3],fill=c)
    d.rectangle([t,t,w-t,t+7],fill=(60,30,50,90))
    return im
def win(c,r,lit,seed,cur,fr,bv,bh,t=12):
    im=interior(U,U,lit,seed)
    if cur: curtains(im,cur)
    put(frame(im,fr,bv,bh,t),c,r)
win(0,0,1,1,'#ffe3c9','#fff4ee',[.33,.66],[.5]); win(1,0,1,2,None,'#fff4ee',[.33,.66],[.5]); win(2,0,0,3,'#f6d6e0','#fff4ee',[.33,.66],[.5])
win(3,0,1,4,'#fff0dc','#f7f2ea',[.5],[.25,.72],14); win(4,0,0,5,'#f3e6ee','#f7f2ea',[.5],[.25,.72],14)
win(5,0,1,6,'#f8e0bb','#8a5a3c',[.5],[.5],14)
im=grad(U,U,'#4f8a72','#3d705f'); d=ImageDraw.Draw(im)
for s in(0,1):
    for i in range(15): y=14+i*16; d.rectangle([12+s*124,y,120+s*124,y+7],fill=hx('#6aa88c')+(255,)); d.rectangle([12+s*124,y+9,120+s*124,y+12],fill=hx('#2f584b')+(255,))
d.rectangle([0,0,255,255],outline=hx('#35604f')+(255,),width=9); d.rectangle([124,0,132,255],fill=hx('#35604f')+(255,)); put(im,6,0)
def tower(c,r,wall,n,m,seed,gl1,gl2):
    im=Image.new('RGBA',(U,U),hx(wall)+(255,)); d=ImageDraw.Draw(im); rr=random.Random(seed)
    for i in range(n):
        for j in range(m):
            x0=(i+.14)*U/n; x1=(i+.86)*U/n; y0=(j+.18)*U/m; y1=(j+.82)*U/m
            q=rr.random(); col=mix(hx('#ffd68a'),hx('#ff9f5a'),rr.random()) if q<.42 else mix(hx(gl1),hx(gl2),j/m)
            d.rectangle([x0,y0,x1,y1],fill=col+(255,)); d.rectangle([x0,y0,x1,y0+3],fill=mix(col,(60,30,70),.4)+(255,))
    put(im,c,r)
tower(7,0,'#ffffff',6,8,7,'#8d7fc6','#e8a6c4'); tower(7,4,'#ffffff',10,4,8,'#7f86cf','#f0b0c0')

# ---------- tiendas (512x256) ----------
def shop(c,r,seed,kind,wood,name):
    w,h=512,256; rr=random.Random(seed); im=grad(w,h,'#ffd58a','#f3a356'); d=ImageDraw.Draw(im)
    d.rectangle([0,h*.8,w,h],fill=hx('#a65d35')+(255,))
    for s in range(3):                                   # repisas y cosas
        y=70+s*42; d.rectangle([20,y+26,w-20,y+31],fill=hx('#9a5730')+(255,))
        x=30
        while x<w-40:
            bw=rr.randint(12,26); bh=rr.randint(12,25); pal={'ropa':['#ff8fa3','#7fd1c7','#fff1e0','#8d7fd0','#ffb25e'],'pan':['#e2a45c','#f3c987','#c9783e','#fbe3b9'],'libro':['#c8504f','#4f8fb8','#f2d06b','#6aa36f','#7c5aa6'],'helado':['#ff9eb5','#fff3c9','#b9e8cf','#b07d5b','#9fd0f2'],'vino':['#7b2b45','#3f6b4d','#c98a4a','#a63d4f'],'hotel':['#ffe2b0','#f5b06b','#ffd08a']}[kind]
            if kind=='ropa' and s<2: d.polygon([(x,y+24),(x+bw*.2,y-10),(x+bw*.8,y-10),(x+bw,y+24)],fill=hx(rr.choice(pal))+(255,))
            elif kind=='vino': d.rounded_rectangle([x,y+26-bh,x+bw*.45,y+26],4,fill=hx(rr.choice(pal))+(255,)); d.rectangle([x+bw*.15,y+14-bh,x+bw*.3,y+28-bh],fill=hx('#5d2a35')+(255,))
            else: d.rounded_rectangle([x,y+26-bh,x+bw,y+26],5 if kind in('pan','helado') else 1,fill=hx(rr.choice(pal))+(255,))
            x+=bw+rr.randint(3,12)
    for i in range(4): x=64+i*128; d.line([x,0,x,22],fill=hx('#5d3326')+(255,),width=3); glow(im,x,34,60,'#fff6d2',220); d.ellipse([x-10,22,x+10,42],fill=(255,252,235,255))
    c0=hx(wood)+(255,)
    d.rectangle([0,0,w-1,h-1],outline=c0,width=13)
    for b in(.25,.5,.75): d.rectangle([b*w-5,0,b*w+5,h],fill=c0)
    d.rectangle([0,h*.84,w,h],fill=c0); d.rectangle([8,h*.87,w-8,h-9],outline=mix(hx(wood),(255,255,255),.35)+(255,),width=3)
    d.rectangle([w*.39,20,w*.61,h],fill=mix(hx(wood),(0,0,0),.15)+(255,)); d.rectangle([w*.405,32,w*.495,h*.8],fill=hx('#ffc878')+(255,)); d.rectangle([w*.505,32,w*.595,h*.8],fill=hx('#ffc06a')+(255,)); d.ellipse([w*.49-6,h*.55,w*.49+2,h*.55+8],fill=(255,240,200,255)); d.ellipse([w*.51-2,h*.55,w*.51+6,h*.55+8],fill=(255,240,200,255))
    put(im,c,r)
shop(0,1,1,'hotel','#fff0ea','hotel'); shop(2,1,2,'pan','#7a3f35','cafe'); shop(4,1,3,'ropa','#f6c7d2','moda'); shop(6,1,4,'pan','#3f5f86','pan')
shop(0,2,5,'helado','#9adfd0','gelato'); shop(2,2,6,'vino','#7c4a2c','tratt'); shop(4,2,7,'ropa','#8d78c9','recuerdos'); shop(6,2,8,'libro','#2f6652','libros')

# ---------- puertas y toldos ----------
def door(c,wood,panel,glass):
    im=Image.new('RGBA',(U,U),hx(wood)+(255,)); d=ImageDraw.Draw(im)
    for s in(0,1):
        x=18+s*114
        if glass: d.rectangle([x,18,x+106,150],fill=hx('#ffcf85')+(255,)); d.line([x+53,18,x+53,150],fill=hx(wood)+(255,),width=6)
        else: d.rounded_rectangle([x,18,x+106,120],8,fill=hx(panel)+(255,),outline=mix(hx(wood),(0,0,0),.35)+(255,),width=5)
        d.rounded_rectangle([x,162 if glass else 134,x+106,240],8,fill=hx(panel)+(255,),outline=mix(hx(wood),(0,0,0),.35)+(255,),width=5)
    d.rectangle([126,0,130,256],fill=mix(hx(wood),(0,0,0),.5)+(255,)); d.ellipse([108,128,122,142],fill=(250,214,130,255)); d.ellipse([134,128,148,142],fill=(250,214,130,255))
    put(im,c,3)
door(0,'#2f5f55','#3f7a6c',1); door(1,'#7d4a2b','#96602f',0); door(2,'#fff0ea','#ffd9df',1)
for c,(a,b) in enumerate([('#ff7f7a','#fff4ec'),('#5fc9b8','#f4fffb'),('#3f8a63','#fbf6ea'),('#8c2f45','#f8e6d6')]):
    im=Image.new('RGBA',(U,U),hx(a)+(255,)); d=ImageDraw.Draw(im)
    for i in range(0,8,2): d.rectangle([i*32,0,i*32+31,255],fill=hx(b)+(255,))
    g=Image.new('RGBA',(U,U),(40,10,40,0)); gd=ImageDraw.Draw(g)
    for y in range(U): gd.line([0,y,U,y],fill=(60,20,50,int(60*(y/U)**2)))
    im.alpha_composite(g); put(im,3+c,3)
im=interior(U,U,1,11); m=Image.new('L',(U,U),0); ImageDraw.Draw(m).ellipse([6,6,250,250],fill=255); bg=Image.new('RGBA',(U,U),(255,255,255,255)); bg.paste(im,(0,0),m); d=ImageDraw.Draw(bg); d.ellipse([6,6,250,250],outline=(255,244,238,255),width=18); d.line([128,6,128,250],fill=(255,244,238,255),width=10); d.line([6,128,250,128],fill=(255,244,238,255),width=10); put(bg,7,3)

# ---------- superficies ----------
im=Image.new('RGBA',(U,U),hx('#b9573a')+(255,)); d=ImageDraw.Draw(im)
for j in range(8):
    for i in range(-1,9):
        x=i*32+(j%2)*16; c=mix(hx('#d9774f'),hx('#a94a32'),random.random()); d.rounded_rectangle([x+1,j*32-10,x+30,j*32+30],14,fill=c+(255,)); d.arc([x+1,j*32-2,x+30,j*32+30],20,160,fill=mix(c,(60,20,20),.5)+(255,),width=4)
put(im,0,4)
im=grad(U,U,'#8d97ad','#7c86a0'); d=ImageDraw.Draw(im)
for i in range(8): d.rectangle([i*32,0,i*32+3,256],fill=hx('#a9b3c6')+(255,)); d.rectangle([i*32+4,0,i*32+6,256],fill=hx('#69738c')+(255,))
put(im,1,4)
def stones(c,base,rows,lo,hi,mort,rad):
    im=Image.new('RGBA',(U,U),hx(mort)+(255,)); d=ImageDraw.Draw(im); h=U/rows
    for j in range(rows):
        n=random.choice([5,6,7]) if rows>5 else 4; xs=[i*U/n+(j%2)*U/n/2 for i in range(-1,n+1)]
        for i,x in enumerate(xs):
            cc=mix(hx(lo),hx(hi),random.Random(j*50+(i%n)).random()); d.rounded_rectangle([x+2,j*h+2,x+U/n-2,j*h+h-2],rad,fill=cc+(255,)); d.line([x+5,j*h+4,x+U/n-6,j*h+4],fill=mix(cc,(255,255,255),.3)+(255,),width=2)
    put(im,c,4)
stones(2,'',8,'#8f8494','#b3a5ac','#6a5f70',9); stones(3,'',5,'#efe2cf','#e2d0b9','#cbb79f',2)
put(Image.blend(noise(U,U,'#ffffff',26,32),noise(U,U,'#ffffff',20,4),.5),4,4); stones(5,'',12,'#c66a52','#a9503f','#d9b7a0',1); stones(6,'',7,'#b9b2a4','#8f897e','#5f6a50',6)

# ---------- hojas con transparencia ----------
def leafsheet(w,h): return Image.new('RGBA',(w,h),(70,110,80,0))
im=leafsheet(512,256); d=ImageDraw.Draw(im)                       # hoja de palmera
for k in range(64):
    t=k/63; x=10+t*480; y=128+math.sin(t*2)*6; L=112*math.sin(min(1,t*2.6+.15)*math.pi/2)*(1-t**3*.75)
    for s in(-1,1):
        a=s*(1.25-.55*t); x2=x+math.cos(a)*L*.75; y2=y+math.sin(a)*L; c=mix(hx('#4f8f6b'),hx('#8fc98a'),random.random()*.7+.15*(s<0))
        d.polygon([(x-5,y),(x+6,y),(x2,y2)],fill=c+(255,))
d.line([(4,128),(250,133),(500,136)],fill=hx('#a88a5a')+(255,),width=7); put(im,0,5)
def cluster(c,cols,n,lo,hi,needle=False):
    im=leafsheet(U,U); d=ImageDraw.Draw(im)
    for k in range(n):
        a=random.random()*6.283; r=(random.random()**.5)*100; x=128+math.cos(a)*r; y=128+math.sin(a)*r; cc=mix(hx(cols[0]),hx(cols[1]),max(0,min(1,.5-(y-128)/220+random.uniform(-.25,.25))))
        if needle: b=random.random()*6.283; d.line([x,y,x+math.cos(b)*hi,y+math.sin(b)*hi],fill=cc+(255,),width=4)
        else:
            s=random.uniform(lo,hi); b=random.random()*6.283; d.polygon([(x+math.cos(b)*s,y+math.sin(b)*s),(x+math.cos(b+1.3)*s*.6,y+math.sin(b+1.3)*s*.6),(x-math.cos(b)*s,y-math.sin(b)*s),(x+math.cos(b-1.3)*s*.6,y+math.sin(b-1.3)*s*.6)],fill=cc+(255,))
    put(im,c,5)
cluster(2,('#3f7d54','#9bcf7f'),420,10,20); cluster(3,('#5e8a4c','#d8d37c'),420,11,22); cluster(4,('#2f5f50','#6fa57d'),900,0,22,True); cluster(5,('#d2487e','#ffb3cf'),420,8,16)
def rail(c,kind):
    im=Image.new('RGBA',(U,U),(40,36,52,0)); d=ImageDraw.Draw(im); k=(44,38,56,255)
    d.rectangle([0,8,255,26],fill=k); d.rectangle([0,226,255,244],fill=k)
    for i in range(8):
        x=i*32+16
        if kind==0:
            d.line([x,20,x,236],fill=k,width=6); d.arc([x-15,60,x+15,120],0,360,fill=k,width=5); d.arc([x-13,130,x+13,200],0,360,fill=k,width=5)
        else: d.line([x,20,x,236],fill=k,width=7); d.ellipse([x-8,112,x+8,136],fill=k)
    put(im,c,5)
rail(6,0); rail(7,1)
# ---------- letreros ----------
def sign(x,y,w,h,txt,bg,fg,border=None,sz=78):
    im=Image.new('RGBA',(w,h),hx(bg)+(255,)); d=ImageDraw.Draw(im); f=font(sz)
    while d.textlength(txt,font=f)>w-36 and sz>14: sz-=3; f=font(sz)
    if border: d.rounded_rectangle([6,6,w-7,h-7],14,outline=hx(border)+(255,),width=5)
    d.text((w/2,h/2),txt,font=f,fill=hx(fg)+(255,),anchor='mm'); A.paste(im,(x,y))
S=[('HOTEL AURORA','#ff6f91','#fff6ec'),('CAFÉ','#6b2f3a','#ffe7c2'),('GELATO','#5cc7b2','#ffffff'),('PIZZERIA','#b5382f','#fff0d0'),('BOULANGERIE','#2f4f7f','#ffe9b0'),('TRATTORIA','#3f6b45','#fff3d6'),('LIBRAIRIE','#3c5a4b','#f6e3b2'),('BEACH CLUB','#7a5cc9','#ffe9f2')]
for i,(t,b,f) in enumerate(S): sign((i%4)*512,6*U+(i//4)*128,512,128,t,b,f,f)
im=Image.new('RGBA',(U,U),(255,255,255,255)); put(im,0,7)
sign(0,7*U,256,64,'GASOLINA','#ff5a7a','#fff6ec','#fff6ec',46); sign(0,7*U+192,256,64,'TALLER','#2f4f7f','#ffd23f','#ffd23f',46)   # el blanco liso queda en la franja del medio
im=Image.new('RGBA',(U,U),(28,26,36,255)); d=ImageDraw.Draw(im)   # ajedrez de taxi
for j in range(2):
    for i in range(8):
        if (i+j)%2: d.rectangle([i*32,j*32,i*32+31,j*32+31],fill=(255,206,60,255))
A.paste(im.crop((0,0,256,64)),(1*U,7*U)); sign(1*U,7*U+64,256,64,'TAXI','#ffd23f','#2a2030',None,54); sign(1*U,7*U+128,256,64,'POLICÍA','#ffffff','#3b3a8c',None,50); sign(1*U,7*U+192,256,64,'MUNDI 6','#f6f6fb','#33305a','#33305a',44)
def ad(c,a,b,t1,t2,col):
    im=grad(512,256,a,b); glow(im,390,90,120,'#fff0c8',255); d=ImageDraw.Draw(im)
    d.text((34,70),t1,font=font(62),fill=hx(col)+(255,)); d.text((36,150),t2,font=font(20),fill=hx(col)+(255,)); d.polygon([(300,256),(400,120),(512,256)],fill=mix(hx(b),(40,20,70),.35)+(255,)); put(im,c,7)
ad(2,'#ff8fb1','#8e6fe0','Vuela','a los Andes en taxi','#fff8ee'); ad(4,'#58c6c8','#f9d58b','Fresco','gaseosa de maracuyá','#23345a'); ad(6,'#ffb06b','#e2587f','RADIO 6','suena en todo el mundo','#fff6ea')
A.save(sys.argv[1]); print('ok',A.size)
