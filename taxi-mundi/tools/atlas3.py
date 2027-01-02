# Hoja de texturas realista: repinta encima de la hoja de atlas.py/atlas2.py.
# En ventanas y tiendas el alfa manda: 1 = marco, .5 = vidrio (detrás, el juego dibuja un cuarto de verdad).
# Uso: python -I atlas3.py <atlas viejo.png> <carpeta de fotos (mat/, pan/, letras/)> <salida.png>
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
VIEJO,D,SAL=sys.argv[1:4]; U=256; A=Image.open(VIEJO).convert('RGBA'); R=random.Random(7); az=np.random.default_rng(7)
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def foto(n,w,h,esc=1.,col=None,sat=1.,bri=1.,giro=0):
    """Trozo de un material de foto; col lo tiñe (la foto queda en gris)."""
    im=Image.open(f'{D}/mat/{n}_diff.jpg').convert('RGB'); im=im.rotate(giro) if giro else im; t=im.resize((int(1024/esc),)*2,Image.LANCZOS); o=Image.new('RGB',(w,h))
    for y in range(0,h,t.height):
        for x in range(0,w,t.width): o.paste(t,(x,y))
    a=np.asarray(o,float)/255
    if col: g=a.mean(2); g=g/g.mean(); a=np.clip(g[...,None]**.9*np.array(hx(col))/255,0,1)
    else: g=a.mean(2,keepdims=True); a=np.clip((g+(a-g)*sat)*bri,0,1)
    return Image.fromarray((a*255).astype('u1'))
def sombra(im,f): a=np.asarray(im,float); return Image.fromarray(np.clip(a*np.asarray(f)[...,None],0,255).astype('u1'))
def pon(im,c,r): A.paste(im.convert('RGBA'),(int(c*U),int(r*U)))
# ---------- marcos ----------
def marco(w,h,col,vidrios,mat=('weathered_planks',3.,0),bisel=3,zocalo=0,suciedad=.10):
    """vidrios: rectángulos (x0,y0,x1,y1) en pixeles. Devuelve RGBA con bisel y alfa .5 en los vidrios."""
    k=3; n,e,g=mat; base=foto(n,w,h,e,col,giro=g); m=Image.new('L',(w*k,h*k),255); d=ImageDraw.Draw(m)
    for v in vidrios: d.rectangle([v[0]*k,v[1]*k,v[2]*k-1,v[3]*k-1],fill=0)
    m=m.resize((w,h),Image.LANCZOS); a=np.asarray(m,float)/255; b=np.asarray(m.filter(ImageFilter.GaussianBlur(bisel*.55)),float)/255; gy,gx=np.gradient(b); luz=1+np.clip((gy*1.5+gx*.9)*bisel,-.55,.45)
    f=luz*(1-suciedad*az.random((h//8+1,w//8+1)).repeat(8,0).repeat(8,1)[:h,:w]); yy=np.linspace(0,1,h)[:,None]; f=f*(1-.14*np.clip((yy-.82)/.18,0,1))
    im=np.asarray(sombra(base,f),float); vid=np.array([22,26,28.]); im=im*a[...,None]+vid*(1-a[...,None]); al=128+127*a; return Image.fromarray(np.dstack([im,al]).astype('u1'),'RGBA')
def hojas(x0,y0,x1,y1,nx,ny,g=5,b=9):
    """Divide un hueco en nx x ny vidrios con travesaños de g y bastidor de b."""
    o=[]; W=(x1-x0-2*b-(nx-1)*g)/nx; H=(y1-y0-2*b-(ny-1)*g)/ny
    for i in range(nx):
        for j in range(ny): a=x0+b+i*(W+g); c=y0+b+j*(H+g); o.append((a,c,a+W,c+H))
    return o
# fila 0: ventanas
pon(marco(U,U,'#e4e1da',hojas(8,66,126,250,1,1)+hojas(130,66,248,250,1,1)+hojas(8,8,248,60,2,1)),0,0)
pon(marco(U,U,'#dedad2',hojas(6,6,88,250,1,1)+hojas(90,6,166,250,1,1)+hojas(168,6,250,250,1,1)),1,0)
pon(marco(U,U,'#8d9193',hojas(5,5,127,251,1,1,b=7)+hojas(125,5,251,251,1,1,b=11),('painted_plaster_wall',2.,0)),2,0)
pon(marco(U,U,'#dcd7cb',hojas(6,6,127,250,1,4)+hojas(129,6,250,250,1,4)),3,0)
pon(marco(U,U,'#b9bab6',hojas(6,6,127,250,1,3)+hojas(129,6,250,250,1,3)),4,0)
pon(marco(U,U,'#5a3a26',hojas(6,6,127,250,1,2,b=13)+hojas(129,6,250,250,1,2,b=13),('weathered_planks',2.2,0)),5,0)
def celosia(col,n=17):
    im=foto('weathered_planks',U,U,2.6,col); y=np.arange(U)[:,None]*np.ones((1,U)); x=np.ones((U,1))*np.arange(U); f=np.ones((U,U)); p=(y-16)/((U-32)/n)%1; dentro=((x%128>14)&(x%128<114)&(y>16)&(y<U-16)&(abs(y-128)>7)); f=np.where(dentro,.50+.72*p**.7,1.); f=np.where(abs(x-128)<2,.25,f); f=np.where((x<3)|(x>252)|(y<3)|(y>252),.6,f); return sombra(im,f)
pon(celosia('#3a5145'),6,0); pon(celosia('#4d6273'),2,15)
for c,r in((7,0),(7,4)): pon(marco(U,U,'#4a4d50',hojas(0,0,256,256,6,6,8,4),('painted_plaster_wall',2.,0)),c,r)
# tiendas de 2 x 1: escaparate con zócalo, puerta y montante
def tienda(col,puerta=.5,cortes=(.25,.75),zoc=34,mont=40,mat=('weathered_planks',2.6,0),pw=96):
    w,h=512,256; v=[]; px=puerta*w; X=[6]+[c*w for c in cortes]+[w-6]; X=sorted(set([x for x in X if abs(x-px)>pw*.5]+[px-pw/2,px+pw/2]))
    for a,b in zip(X,X[1:]):
        if abs((a+b)/2-px)<4: v+=[(a+10,mont+10,a+(b-a)/2-3,h-26),(a+(b-a)/2+3,mont+10,b-10,h-26)]
        else: v.append((a+5,mont+6,b-5,h-zoc))
        mont and v.append((a+5,9,b-5,mont-3))
    return marco(w,h,col,v,mat,4)
T=[('#c9cac8',.5,(.25,.75),16,0,('painted_plaster_wall',2.,0)),('#3c2a20',.5,(.25,.75),42,40,('weathered_planks',2.6,0)),('#26282a',.30,(.55,.78),20,34,('painted_plaster_wall',2.,0)),('#2b3a4d',.5,(.22,.78),44,38,('weathered_planks',2.6,0)),
   ('#8fa095',.5,(.25,.75),46,38,('weathered_planks',2.6,0)),('#54392a',.72,(.24,.48),50,40,('weathered_planks',2.6,0)),('#6c6a66',.5,(.28,.72),24,36,('painted_plaster_wall',2.,0)),('#26392f',.28,(.5,.76),46,40,('weathered_planks',2.6,0))]
for i,t in enumerate(T): pon(tienda(*t),(i%4)*2,1+i//4)
for i,t in enumerate([('#3d5346',.13,(.42,.71),46,38),('#1b1c1e',.5,(.25,.75),12,0,('painted_plaster_wall',2.,0)),('#4e2329',.45,(.22,.72),52,42),('#b58a35',.85,(.34,.62),40,36)]): pon(tienda(*t),i*2,13)
# puertas y ventana redonda
def tablero(im,x0,y0,x1,y1,prof=.45):
    a=np.ones((im.height,im.width)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle([x0,y0,x1,y1],fill=255); b=np.asarray(m.filter(ImageFilter.GaussianBlur(2.2)),float)/255; gy,gx=np.gradient(b); return np.clip(1-(gy*1.7+gx)*prof*4,.4,1.5)
def puerta(col,vid,esc=2.4):
    im=marco(U,U,col,vid,('weathered_planks',esc,0),4); rgb=im.convert('RGB'); f=np.ones((U,U))
    for s in(0,128): f=f*tablero(rgb,s+18,150 if vid else 20,s+110,238)*(tablero(rgb,s+18,20,s+110,130) if not vid else 1)
    f[:,126:130]*=.35; rgb=sombra(rgb,f); d=ImageDraw.Draw(rgb)
    for x in(112,144): d.ellipse([x-4,138,x+4,146],fill=(150,128,84)); d.ellipse([x-3,139,x+1,143],fill=(214,196,150))
    rgb.putalpha(im.getchannel('A')); return rgb
pon(puerta('#2c4438',hojas(16,18,112,132,2,1,4,2)+hojas(144,18,240,132,2,1,4,2)),0,3); pon(puerta('#5b3a24',[]),1,3); pon(puerta('#d6d2c8',hojas(16,18,112,132,1,1,4,2)+hojas(144,18,240,132,1,1,4,2)),2,3)
yy,xx=np.mgrid[0:U,0:U]; rr=np.hypot(xx-127.5,yy-127.5); im=np.asarray(foto('painted_plaster_wall',U,U,2.,'#d9d5cc'),float); mk=np.clip(104-rr,0,1)*np.clip(np.minimum(abs(xx-127.5),abs(yy-127.5))-4,0,1); im=im*(1-.35*np.exp(-((rr-106)/3.)**2))[...,None]; im=im*(1-mk[...,None])+np.array([22,26,28.])*mk[...,None]; pon(Image.fromarray(np.dstack([im,255-127*mk]).astype('u1'),'RGBA'),7,3)
# toldos de lona
def toldo(a,b=None,n=8):
    im=np.asarray(foto('hessian_380' if 0 else 'painted_plaster_wall',U,U,1.6,a),float);
    if b: k=(xx*n//U)%2==1; im[k]=np.asarray(foto('painted_plaster_wall',U,U,1.6,b),float)[k]
    f=(.88+.12*np.cos(xx/U*math.tau*4+.6))*(1.04-.22*(yy/U)**2)*(.95+.1*az.random((U,U))); return sombra(Image.fromarray(im.astype('u1')),f)
pon(toldo('#8e2f2b','#ddd5c4'),3,3); pon(toldo('#2f4257'),4,3); pon(toldo('#2f4a3a','#d9d2c0'),5,3); pon(toldo('#5f1f26'),6,3)
# muros: la misma foto que usa el sombreador (sirve para lo lejano)
for (c,r),(n,e,col,s,b) in {(0,4):('clay_roof_tiles_02',4,None,.72,.8),(1,4):('box_profile_metal_sheet',4,'#9aa1a6',0,1),(2,4):('japanese_stone_wall',4,None,.7,1),(3,4):('marble_01',4,'#e6dfd0',0,1),(5,4):('red_brick',4,None,.82,1),(6,4):('medieval_blocks_03',4,None,.75,1.1),(3,15):('weathered_planks',4,'#e8e4de',0,1),(5,15):('white_sandstone_blocks_02',4,'#e6e2da',0,1),(6,11):('grey_roof_tiles_02',4,None,.8,.9)}.items(): pon(foto(n,U,U,e,col,s,b,90 if n=='weathered_planks' else 0),c,r)
pon(foto('painted_plaster_wall',U,U,4,'#f2f0ec'),4,4)
# azulejo apagado
o=A.crop((4*U,15*U,5*U,16*U)).convert('RGB'); a=np.asarray(o,float); g=a.mean(2,keepdims=True); a=(g+(a-g)*.6)*.9; p=(xx%64<2)|(yy%64<2); a[p]*=.72; pon(Image.fromarray(a.astype('u1')),4,15)
# mural gastado por el sol
o=np.asarray(A.crop((6*U,15*U,8*U,16*U)).convert('RGB'),float); g=o.mean(2,keepdims=True); pa=np.asarray(foto('plaster_grey_04',512,256,2.),float); pa=pa/pa.mean(); pon(Image.fromarray(np.clip((g+(o-g)*.55)*.82*pa**1.3,0,255).astype('u1')),6,15)
# rejas: fierro negro
o=A.crop((6*U,5*U,8*U,6*U)); a=np.asarray(o,float).copy(); g=a[...,:3].mean(2,keepdims=True); a[...,:3]=np.clip(g*.5+6,0,60); pon(Image.fromarray(a.astype('u1'),'RGBA'),6,5)
# ---------- letreros ----------
F=lambda n,t:ImageFont.truetype(f'{D}/letras/{n}.ttf',t); JP='/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf'
def ajusta(n,t,w,h):
    z=h
    while z>8:
        f=F(n,z); b=f.getbbox(t)
        if b[2]-b[0]<=w and b[3]-b[1]<=h: return f,b
        z-=2
def letrero(t,fondo,col,fu,tipo='chapa',w=512,h=128,luz=0):
    """tipo: madera, chapa o caja (caja de luz)."""
    im=foto('weathered_planks' if tipo=='madera' else 'painted_plaster_wall',w,h,2.6 if tipo=='madera' else 1.5,fondo,giro=90 if tipo=='madera' else 0); y,x=np.mgrid[0:h,0:w]
    f=1.06-.20*y/h if tipo!='caja' else .84+.22*np.exp(-((y-h/2)/(h*.42))**2); im=sombra(im,f*np.ones((h,w))); d=ImageDraw.Draw(im); c=hx(col); bor=tuple(int(v*.45) for v in hx(fondo))
    d.rectangle([0,0,w-1,h-1],outline=bor,width=6); tipo!='caja' and d.rectangle([13,13,w-14,h-14],outline=tuple(int(a*.55+b*.45) for a,b in zip(c,hx(fondo))),width=2)
    fo,b=ajusta(fu,t,w-64,h*.56); tx=(w-(b[2]-b[0]))/2-b[0]; ty=(h-(b[3]-b[1]))/2-b[1]
    s=Image.new('L',(w,h),0); ImageDraw.Draw(s).text((tx+3,ty+4),t,font=fo,fill=170); s=s.filter(ImageFilter.GaussianBlur(2.5)); im=Image.composite(Image.new('RGB',(w,h),(0,0,0)),im,s.point(lambda v:int(v*.75))); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((tx,ty),t,font=fo,fill=255); im=Image.composite(sombra(Image.new('RGB',(w,h),c),(1.05-.18*y/h)),im,m); return im
S=[('HOTEL AURORA','#f0ede6','#8f2f2c','cinzel','caja'),('Café','#33231b','#e6d3a8','playfair','madera'),('Gelato','#e9e4d8','#4a6b62','lobster','chapa'),('PIZZERIA','#7c2420','#efe2c4','oswald','chapa'),('Boulangerie','#22324a','#d9bd84','playfair','madera'),('Trattoria','#2c4133','#ead9ae','cormorant','madera'),('LIBRAIRIE','#3b3a34','#dcc990','cinzel','madera'),('BEACH CLUB','#e6e3dc','#2f5f73','montserrat','chapa')]
S2=[('Bistrot','#1d2226','#d8bd86','playfair','chapa'),('FLEURS','#e6ded2','#57443b','cormorant','madera'),('CINÉMA','#6d1b20','#f3e7c8','bebas','caja'),('FARMACIA','#f2f4f2','#1c7a4f','montserrat','caja'),('ESPRESSO','#2a201b','#e2cfa6','oswald','madera'),('SURF SHOP','#d9e2e3','#22505f','bebas','madera'),('TACOS','#c98a24','#3a1c14','bebas','chapa'),('MOTEL','#20262e','#e8efe9','oswald','caja')]
for i,t in enumerate(S): pon(letrero(*t),(i%4)*2,6+(i//4)*.5)
for i,t in enumerate(S2): pon(letrero(*t),(i%4)*2,14+(i//4)*.5)
# fila 7: gasolina, taller, taxi
im=foto('painted_plaster_wall',U,U,2.,'#ffffff'); im.paste(letrero('GASOLINA','#a3241f','#ffffff','montserrat','caja',256,64),(0,0)); im.paste(letrero('TALLER','#24405c','#ffffff','montserrat','caja',256,64),(0,192)); pon(im,0,7)
im=Image.new('RGB',(U,U),(232,176,20)); d=ImageDraw.Draw(im)
for i in range(8):
    for j in range(2): (i+j)%2 or d.rectangle([i*32,j*32,i*32+31,j*32+31],fill=(20,20,20))
f,b=ajusta('montserrat','TAXI',180,48); d.text(((256-b[2]+b[0])/2-b[0],70-b[1]),'TAXI',font=f,fill=(18,18,18)); im.paste(letrero('POLICÍA','#f2f2f0','#15233c','montserrat','chapa',256,64),(0,128)); im.paste(letrero('MUNDI 6','#eef0ee','#15181c','barlow','chapa',256,64),(0,192)); pon(im,1,7)
# vallas con fotos: recorte en perspectiva de una panorámica
def vista(n,az_,el,fov,w,h,exp=1.,sat=1.1):
    p=np.load(f'{D}/pan/{n}.npy'); H,W,_=p.shape; t=math.tan(math.radians(fov)/2); x=(np.arange(w)+.5)/w*2-1; y=(1-(np.arange(h)+.5)/h*2)*h/w; X,Y=np.meshgrid(x*t,y*t); e=math.radians(el); d=np.stack([X,Y*math.cos(e)+math.sin(e),math.cos(e)-Y*math.sin(e)],2); d/=np.linalg.norm(d,axis=2,keepdims=True)
    u=((np.arctan2(d[...,0],d[...,2])/math.tau+az_/360)%1)*W; v=np.clip((.5-np.arcsin(d[...,1])/math.pi)*H,0,H-1); a=p[v.astype(int),u.astype(int)%W].astype(float); a=a/np.median(a)*.32*exp; a=a*(1+a/9)/(1+a); g=a.mean(2,keepdims=True); a=np.clip(g+(a-g)*sat,0,1)**(1/2.2); return Image.fromarray((a*255).astype('u1'))
def valla(im,lin,pie=None,x=26,col=(255,255,255),vel=.5,jp=False):
    w,h=im.size; y_,x_=np.mgrid[0:h,0:w]; im=sombra(im,1-vel*np.clip(1-x_/(w*.75),0,1)); d=ImageDraw.Draw(im); y=34
    for t,fu,z in lin:
        f=ImageFont.truetype(JP,z) if fu=='jp' else F(fu,z); d.text((x+2,y+2),t,font=f,fill=(0,0,0),stroke_width=2 if fu=='jp' else 0); d.text((x,y),t,font=f,fill=col,stroke_width=2 if fu=='jp' else 0,stroke_fill=col); y+=int(z*1.14)
    if pie: d.text((x,h-38),pie,font=F('barlow',20),fill=(235,235,235))
    d.rectangle([0,0,w-1,h-1],outline=(30,30,32),width=5); return im
if len(sys.argv)>4:                               # vallas: nombre, azimut, altura y apertura de cada vista
    import json
    for k,(c,r,n,a_,e_,fv,ex,lin,pie) in json.load(open(sys.argv[4])).items(): pon(valla(vista(n,a_,e_,fv,512,256,ex),lin,pie),c,r)
# ---------- Tokio ----------
def noren(im,col,t,x0=90,x1=422,y0=14,y1=86):
    rgb=im.convert('RGB'); al=im.getchannel('A'); n=4; w=(x1-x0)/n
    for i in range(n):
        a=int(x0+i*w+1); b=int(x0+(i+1)*w-3); te=sombra(foto('painted_plaster_wall',b-a,y1-y0,1.4,col),(.86+.16*np.cos(np.mgrid[0:y1-y0,0:b-a][1]/(b-a)*9))); rgb.paste(te,(a,y0)); al.paste(255,(a,y0,b,y1)); d=ImageDraw.Draw(rgb); f=ImageFont.truetype(JP,38); q=t[i] if i<len(t) else ''; bb=f.getbbox(q) if q else (0,0,0,0); d.text((a+(b-a-bb[2]+bb[0])/2-bb[0],y0+14),q,font=f,fill=(236,230,218),stroke_width=1)
    rgb.putalpha(al); return rgb
pon(noren(tienda('#3b2a20',.84,(.25,.5,.66),40,0),'#22304f',' 居酒屋'.replace(' ','')),0,10); pon(tienda('#dfe3e3',.5,(.25,.75),14,0,('painted_plaster_wall',2.,0)),2,10); pon(tienda('#1d1d22',.5,(.2,.8),16,30,('painted_plaster_wall',2.,0)),4,10); pon(noren(tienda('#5a1f1b',.84,(.25,.5,.66),44,0),'#8c231d','拉麺屋'),6,10)
pon(marco(U,U,'#a9adaf',hojas(3,3,129,253,1,1,b=6)+hojas(127,3,253,253,1,1,b=10),('painted_plaster_wall',2.,0)),4,11); pon(marco(U,U,'#4b4d50',hojas(3,3,253,253,2,1,7,7),('painted_plaster_wall',2.,0)),5,11); pon(marco(U,U,'#c6c8c6',hojas(3,3,253,253,3,1,6,6),('painted_plaster_wall',2.,0)),7,11)
pon(marco(U,U,'#1f2022',hojas(3,3,253,70,2,1,7,6)+hojas(3,68,253,253,2,1,7,6),('painted_plaster_wall',2.,0)),0,15); pon(marco(U,U,'#232426',hojas(3,3,253,253,3,1,7,6),('painted_plaster_wall',2.,0)),1,15)
# letreros de Tokio: los mismos, un poco gastados y con luz de caja
for (c,r,w,h) in [(0,9,8,1),(0,11,4,1)]:
    o=np.asarray(A.crop((c*U,r*U,(c+w)*U,(r+h)*U)).convert('RGB'),float); g=o.mean(2,keepdims=True); pa=np.asarray(foto('painted_plaster_wall',w*U,h*U,1.5),float); pa=pa/pa.mean(); pon(Image.fromarray(np.clip((g+(o-g)*.80)*.94*pa,0,255).astype('u1')),c,r)
# ---------- copas: ramas de árboles de verdad (fotos con fondo transparente) ----------
def ramas(capas_,tinte=None,sat=1.,bri=1.,flor=None,semi=3,px=256,borde=.47):
    """Junta varias ramas de atrás hacia adelante en una mata redonda de borde irregular."""
    n=px*2; r=random.Random(semi); C=np.zeros((n,n,3)); Al=np.zeros((n,n))
    for j,f in enumerate(capas_*2):
        im=Image.open(f'{D}/copas/{f}.png').convert('RGBA'); im=im.rotate(r.choice([-28,-12,14,31])+(180 if r.random()<.2 else 0),Image.BICUBIC,expand=False); q=r.randint(0,70); im=im.crop((q,q,512-q//2,512-q//2)).resize((n,n),Image.LANCZOS); a=np.asarray(im,float)/255; c,al=a[...,:3],a[...,3].copy()
        al*=np.clip((c[...,1]-c[...,0]*.93)*22+.55,0,1)                       # fuera la madera
        k=.42+.58*(j+1)/(len(capas_)*2); C=c*k*al[...,None]+C*(1-al[...,None]); Al=al+Al*(1-al)
    y,x=np.mgrid[0:n,0:n]; d=np.hypot(x-n/2,y-n/2)/n; an=np.arctan2(y-n/2,x-n/2); R_=np.random.default_rng(semi); ru=np.asarray(Image.fromarray((R_.random((26,26))*255).astype('u1')).resize((n,n),Image.BICUBIC),float)/255; lim=borde-.055-.05*np.sin(an*5+semi)-.035*np.sin(an*9+2.1*semi)+(ru-.5)*.05+(np.asarray(Image.fromarray((R_.random((72,72))*255).astype('u1')).resize((n,n),Image.BICUBIC),float)/255-.5)*.16; Al*=(d<lim)
    C=C/np.maximum(Al,1e-3)[...,None]; g=C.mean(2,keepdims=True); C=(g+(C-g)*sat)*bri
    if tinte: t=np.array(hx(tinte))/255; C=(g/max(g[Al>.5].mean(),1e-3))**.8*t
    if flor is not None: t=np.array(hx(flor[0]))/255; m=(ru*.55+np.asarray(Image.fromarray((R_.random((90,90))*255).astype('u1')).resize((n,n),Image.BICUBIC),float)/255*.45>1-flor[1])[...,None]; C=np.where(m,np.clip((g/max(g[Al>.5].mean(),1e-3))**.6*t,0,1),C)
    me=C[Al>.5].mean(0); C=np.where((Al>.25)[...,None],C,me); o=np.dstack([np.clip(C,0,1),Al]); return Image.fromarray((o*255).astype('u1'),'RGBA').resize((px,px),Image.LANCZOS)
def planta(im,c,r): A.paste(im,(c*U,r*U))
planta(ramas(['i1','i2'],bri=1.85,sat=.95),2,5); planta(ramas(['t1','t2','i1'],bri=1.75,sat=.95,semi=5),3,5); planta(ramas(['f1','f2','f1'],bri=1.75,sat=.95,semi=8),4,5); planta(ramas(['s1','s2','i2'],bri=1.7,flor=('#9c2a55',.44),semi=11),5,5)
planta(ramas(['i1','i2','t1'],tinte='#e3bcc4',semi=14),0,12); planta(ramas(['t1','i2'],tinte='#8f7f3a',semi=17),1,12)
p_=np.asarray(Image.open(f'{D}/copas/palma.png').convert('RGBA'),float); m_=p_[...,3]>90; p_[~m_,:3]=p_[m_,:3].mean(0); planta(Image.fromarray(p_.astype('u1'),'RGBA').resize((512,256),Image.LANCZOS),0,5)
A.save(SAL); A.convert('RGB').resize((1024,2048)).save(SAL.replace('.png','_ver.jpg'),quality=85)
