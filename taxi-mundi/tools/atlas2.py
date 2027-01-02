# Filas 13 a 15 de la hoja: tiendas, letreros, ventanas y muros nuevos para que los edificios no se repitan.
# Lo llama atlas.py al final; recibe sus mismas herramientas.
import math, random
def pinta(G):
    U,A,Image,ImageDraw=G['U'],G['A'],G['Image'],G['ImageDraw']; hx,mix,grad,glow,noise,font,put,interior,frame,sign=(G[k] for k in('hx','mix','grad','glow','noise','font','put','interior','frame','sign'))
    op=lambda c:hx(c)+(255,)
    # ---------- fila 13: tiendas de 2 x 1 ----------
    def base(a,b,w=512,h=256): im=grad(w,h,a,b); return im,ImageDraw.Draw(im)
    def puerta(d,x0,x1,col,vid='#ffc878',h=256):
        d.rectangle([x0,18,x1,h],fill=op(col)); m=(x0+x1)/2
        d.rectangle([x0+8,30,m-3,h-46],fill=op(vid)); d.rectangle([m+3,30,x1-8,h-46],fill=op(vid)); d.ellipse([m-14,h*.55,m-6,h*.55+8],fill=(255,240,200,255)); d.ellipse([m+6,h*.55,m+14,h*.55+8],fill=(255,240,200,255))
    def marco(d,col,cortes,z=26,w=512,h=256):
        for b in cortes: d.rectangle([b*w-5,0,b*w+5,h],fill=op(col))
        d.rectangle([0,0,w-1,h-1],outline=op(col),width=12); d.rectangle([0,h-z,w,h],fill=op(col)); d.rectangle([10,h-z+7,w-10,h-7],outline=mix(hx(col),(255,255,255),.3)+(255,),width=2)
    # florería: baldes con flores y puerta a la izquierda
    im,d=base('#ffe6b0','#f7b978'); r=random.Random(131)
    for fila in range(3):
        y=92+fila*52
        d.rectangle([120,y+34,512,y+40],fill=op('#8a5a3c'))
        for x in range(132,500,31):
            d.polygon([(x-10,y+10),(x+10,y+10),(x+7,y+34),(x-7,y+34)],fill=op(r.choice(['#7fa8b8','#c9d6d2','#b98a5a'])))
            c=r.choice(['#ff6f91','#ffd23f','#ff9f5a','#c79bff','#ffffff','#ff5a6e'])
            for _ in range(9): a=r.uniform(0,6.28); q=r.uniform(2,14); xx=x+math.cos(a)*q; yy=y+math.sin(a)*q*.8-4; d.ellipse([xx-5,yy-5,xx+5,yy+5],fill=op(c if r.random()<.72 else '#5e9a5c'))
    for i in range(4): x=170+i*100; d.line([x,0,x,16],fill=op('#5d3326'),width=3); glow(im,x,28,56,'#fff6d2',220)
    d=ImageDraw.Draw(im); marco(d,'#3f7a5c',[.5,.75]); puerta(d,18,112,'#35684e'); put(im,0,13)
    # cristalera moderna: marco negro, maniquíes y luz fría
    im,d=base('#fdfaf2','#e6dccf'); r=random.Random(132)
    for x in range(0,512,64): d.rectangle([x+10,6,x+54,13],fill=(255,255,255,255))
    for i,x in enumerate((60,130,205,390,455)):
        c=op(['#2f3f6b','#ff7f7a','#3fa08f','#e0a63f','#7c5aa6'][i]); d.ellipse([x-9,62,x+9,82],fill=op('#d9bda4')); d.rectangle([x-3,80,x+3,90],fill=op('#d9bda4')); d.polygon([(x-20,90),(x+20,90),(x+13,140),(x+25,196),(x-25,196),(x-13,140)],fill=c); d.rectangle([x-2,196,x+2,224],fill=op('#8a8a92')); d.rectangle([x-14,222,x+14,226],fill=op('#8a8a92'))
    marco(d,'#26222e',[.25,.5,.64,.82],20); puerta(d,262,326,'#26222e','#fff2d8'); put(im,2,13)
    # café con gente en la barra
    im,d=base('#ffcf87','#e38f48'); r=random.Random(133)
    d.rectangle([0,60,512,64],fill=op('#7a4428')); d.rectangle([0,100,512,104],fill=op('#7a4428'))
    for x in range(20,500,15):
        for y in(60,100): h=r.randint(12,24); d.rectangle([x,y-h,x+9,y],fill=op(r.choice(['#7b2b45','#3f6b4d','#c98a4a','#f3e3c0','#4f6f8f'])))
    d.rectangle([0,168,512,256],fill=op('#8a4b2c')); d.rectangle([0,160,512,170],fill=op('#c98a5a'))
    for i,x in enumerate((50,118,300,372,452)): d.ellipse([x-15,112,x+15,142],fill=op(['#6b3a2a','#e9b48c','#4a2a22','#c98a62','#f0c8a4'][i])); d.rounded_rectangle([x-25,138,x+25,200],14,fill=op(['#3f6f8f','#b5414a','#efe6d6','#4f7a5a','#e0a63f'][i]))
    for x in(64,192,320,448): glow(im,x,30,70,'#fff3c8',240)
    d=ImageDraw.Draw(im); marco(d,'#6e2733',[.25,.75],40); puerta(d,196,262,'#5c1f2a'); put(im,4,13)
    # taller de arte y discos: cuadros y vinilos
    im,d=base('#e9f4ee','#bfe0d6'); r=random.Random(134)
    for i in range(11):
        x=24+(i%6)*82+r.randint(-6,6); y=34+(i//6)*84; w=r.randint(44,66); h=r.randint(46,64); a=r.choice(['#ff8fa3','#ffd23f','#7fd1c7','#8d7fd0','#ff9f5a']); b=r.choice(['#2f3f6b','#b5414a','#3f7a5c','#fff4e0'])
        d.rectangle([x,y,x+w,y+h],fill=op('#fffaf0')); d.rectangle([x+5,y+5,x+w-5,y+h-5],fill=op(a)); d.ellipse([x+12,y+12,x+w-12,y+h-12],fill=op(b)); d.ellipse([x+w/2-4,y+h/2-4,x+w/2+4,y+h/2+4],fill=op(a))
    d.rectangle([0,206,512,256],fill=op('#d9a86a')); marco(d,'#e8b23a',[.34,.68]); puerta(d,392,482,'#d49a20','#ffe9b8'); put(im,6,13)
    # ---------- fila 14: ocho letreros ----------
    for i,(t,b,f) in enumerate([('BISTROT','#1f2f3a','#ffd98a'),('FLEURS','#f3c6d4','#8c2f55'),('CINÉMA','#b5202f','#fff3c0'),('FARMACIA','#1f8a5a','#ffffff'),('ESPRESSO','#4a2a22','#ffdca8'),('SURF SHOP','#1fa0b8','#fff6d0'),('TACOS','#ffb52e','#b5202f'),('MOTEL','#2a1e5c','#7ff5dc')]): sign((i%4)*512,14*U+(i//4)*128,512,128,t,b,f,f)
    # ---------- fila 15: ventanas y muros ----------
    im=interior(U,U,1,151); d=ImageDraw.Draw(im)                          # ventanal de marco negro
    d.rectangle([150,120,232,212],fill=op('#7a4a3a')); d.ellipse([170,92,206,128],fill=op('#5d8a5c')); put(frame(im,'#2c2836',[.5],[.3],12),0,15)
    im=interior(U,U,0,152); put(frame(im,'#2c2836',[.5],[.3],12),1,15)
    im=grad(U,U,'#5b94c9','#3f74a8'); d=ImageDraw.Draw(im)                # contraventana azul
    for s in(0,1):
        for i in range(15): y=14+i*16; d.rectangle([12+s*124,y,120+s*124,y+7],fill=op('#7db4e2')); d.rectangle([12+s*124,y+9,120+s*124,y+12],fill=op('#31608c'))
    d.rectangle([0,0,255,255],outline=op('#386a9c'),width=9); d.rectangle([124,0,132,255],fill=op('#386a9c')); put(im,2,15)
    im=noise(U,U,'#f6f2ee',16,6); d=ImageDraw.Draw(im)                    # tablas (claras: el color lo pone cada edificio)
    for j in range(16): y=j*16; c=mix((255,255,255),(214,206,206),random.random()); d.rectangle([0,y,255,y+12],fill=c+(255,)); d.rectangle([0,y+12,255,y+15],fill=(150,138,150,255)); d.line([0,y,255,y],fill=(255,255,255,255)); x=random.randint(10,245); d.line([x,y,x,y+12],fill=(182,170,178,255),width=2)
    put(im,3,15)
    im=Image.new('RGBA',(U,U),op('#fbfaf6')); d=ImageDraw.Draw(im)        # azulejo
    for i in range(4):
        for j in range(4):
            x,y=i*64,j*64; d.rectangle([x,y,x+63,y+63],outline=(206,204,212,255),width=2); k=(i+j)%2; c=(112,142,186,255) if k else (150,172,204,255)
            d.polygon([(x+32,y+8),(x+56,y+32),(x+32,y+56),(x+8,y+32)],fill=c); d.polygon([(x+32,y+18),(x+46,y+32),(x+32,y+46),(x+18,y+32)],fill=(244,240,232,255)); d.ellipse([x+26,y+26,x+38,y+38],fill=(206,164,96,255))
    put(im,4,15)
    im=Image.new('RGBA',(U,U),(196,186,190,255)); d=ImageDraw.Draw(im)    # ladrillo claro (también toma el color del edificio)
    for j in range(16):
        for i in range(-1,9): x=i*32+(j%2)*16; c=mix((255,255,255),(206,188,190),random.random()); d.rectangle([x+2,j*16+2,x+30,j*16+14],fill=c+(255,)); d.line([x+3,j*16+3,x+28,j*16+3],fill=(255,255,255,255))
    put(im,5,15)
    # mural de colores (2 x 1)
    im,d=base('#ff8fb1','#ffd98a'); r=random.Random(157)
    for i,(c,x,y,q) in enumerate([('#5fd6c8',90,210,120),('#8d5fe0',250,250,110),('#ff6f5a',420,230,130),('#ffd23f',330,60,52)]): d.ellipse([x-q,y-q,x+q,y+q],fill=op(c)); d.ellipse([x-q*.72,y-q*.72,x+q*.72,y+q*.72],fill=mix(hx(c),(255,255,255),.28)+(255,)); d.ellipse([x-q*.42,y-q*.42,x+q*.42,y+q*.42],fill=op(c))
    for k in range(7): a=-.3-k*.36; d.polygon([(150,256),(150+math.cos(a-.12)*210,256+math.sin(a-.12)*210),(150+math.cos(a+.12)*210,256+math.sin(a+.12)*210)],fill=op(['#2f8f6a','#3fb886'][k%2]))
    for k in range(6): x=300+k*34; d.line([x,256,x-20+k*8,150-10*(k%2)],fill=op('#2a1e5c'),width=8); d.ellipse([x-34+k*8,128-10*(k%2),x-6+k*8,156-10*(k%2)],fill=op('#fff4e0'))
    put(im,6,15)
