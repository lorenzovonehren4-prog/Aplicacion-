# Junta las fotos del juego en src/fotos.js: materiales (32 capas), cuartos detrás de las ventanas (12) y cielos (4).
# Todo es CC0 de Poly Haven. Uso: python -I fotos.py <carpeta con mat/, in/ y *.hdr> <salida.js>
import sys,io,os,json,base64
import numpy as np
from PIL import Image
# nombre, archivo, modo (N = gris, el color lo pone el juego; F = color de la foto), saturación, brillo medio lineal (0 = el suyo)
MATS=[('revoque','painted_plaster_wall','N',0,.5),('reviejo','plaster_grey_04','N',0,.5),('sillar','marble_01','N',.35,.5),('ladrillo','red_brick','F',.82,.16),('ladblanco','white_sandstone_blocks_02','N',.15,.5),
('teja','clay_roof_tiles_02','F',.72,.15),('zinc','box_profile_metal_sheet','N',0,.5),('pizarra','grey_roof_tiles_02','F',.8,.12),('piedra','japanese_stone_wall','F',.7,.2),('pirca','rustic_stone_wall_02','F',.8,.2),
('tablas','weathered_planks','N',.25,.5),('loseta','rectangular_facade_tiles','N',0,.5),('concreto','concrete_wall_007','N',.3,.5),('asfalto','asphalt_02','F',.5,.052),('asfliso','asphalt_04','F',.5,.07),
('adoquin','cobblestone_floor_08','F',.75,.15),('vereda','concrete_pavement_02','F',.55,.27),('hexagono','hexagonal_concrete_paving','F',.55,.3),('pasto','leafy_grass','F',.8,.1),('tierra','brown_mud_dry','F',.8,.13),
('roca','rock_face_03','F',.42,.19),('rocamusgo','aerial_rocks_02','F',.62,.13),('arena','sand_01','F',.72,.42),('nieve','snow_02','F',.4,.72),('corteza','bark_brown_02','F',.6,.09),
('bloques','medieval_blocks_03','F',.75,.24),('rustico','sandstone_blocks_05','N',.45,.5),('granito','granite_tile','F',.6,.07),('losas','concrete_tiles_02','F',.5,.2),('adoquinillo','pavement_05','F',.6,.17),
('cesped','rocky_terrain_02','F',.78,.085),('pedregal','aerial_rocks_01','F',.7,.15)]
CUARTOS=['lythwood_room','hotel_room','reading_room','anniversary_lounge','kiara_interior','relax_inn_seaview_suite','lebombo','wooden_lounge','comfy_cafe','decor_shop','bush_restaurant','warm_restaurant_night']
# cielo: archivo, ancho, luz media que queda (lineal), saturación, tinte
CIELOS={'dia':('kloofendal_48d_partly_cloudy_puresky',4096,.52,.92,(1,1,1)),'atardecer':('kloppenheim_06_puresky',4096,.42,1.0,(1.10,1.,.90)),'noche':('qwantani_night_puresky',2048,.020,.6,(.62,.82,1.3)),'lluvia':('kloofendal_overcast_puresky',2048,.42,.5,(1,1,1))}
MAXC=2.2
L=np.array([.2126,.7152,.0722])
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
def webp(im,q,**k): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,**k); return len(b.getvalue()),'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def lee(f):
    b=open(f,'rb').read(); i=b.index(b'\n\n')+2; j=b.index(b'\n',i); _,H,_,W=b[i:j].split(); H,W=int(H),int(W); d=b[j+1:]; p=0; o=np.empty((H,W,4),'u1')
    for y in range(H):
        p+=4
        for c in range(4):
            r=bytearray()
            while len(r)<W:
                n=d[p]
                if n>128: r+=d[p+1:p+2]*(n-128); p+=2
                else: r+=d[p+1:p+1+n]; p+=1+n
            o[y,:,c]=np.frombuffer(bytes(r),'u1')
    return o[...,:3].astype('f4')*np.ldexp(1.,o[...,3:].astype(int)-136).astype('f4')
def achica(a,w,h): return np.stack([np.asarray(Image.fromarray(a[...,c].astype('f4'),'F').resize((w,h),Image.BOX if a.shape[1]%w==0 else Image.LANCZOS)) for c in range(a.shape[2])],2)
def materiales(D):
    hoja=Image.new('RGB',(4096,2048)); alt=Image.new('L',(4096,2048)); med=[]
    for i,(n,f,m,s,v) in enumerate(MATS):
        a=lin(np.asarray(Image.open(f'{D}/mat/{f}_diff.jpg').convert('RGB'),float)/255); a=achica(a,512,512); g=(a@L)[...,None]; a=np.clip(g+(a-g)*s,0,None)
        # manchas grandes fuera: que no se note la repetición
        b=np.asarray(Image.fromarray((a@L).astype('f4'),'F').resize((8,8),Image.BOX).resize((512,512),Image.BICUBIC)); b=np.clip(b/b.mean(),.5,2); q=max(8,0)
        pad=np.asarray(Image.fromarray(np.tile((a@L).astype('f4'),(3,3)),'F').resize((24,24),Image.BOX).resize((1536,1536),Image.BICUBIC))[512:1024,512:1024]; a=a/(np.clip(pad/pad.mean(),.5,2)[...,None]**.7)
        a*=v/(a@L).mean(); z=np.percentile(a,99.7)
        if z>.95: a=np.where(a>.7,.7+(a-.7)*(.25/(max(a.max(),.96)-.7)),a)
        hoja.paste(Image.fromarray((np.clip(srgb(a),0,1)*255+.5).astype('u1')),(i%8*512,i//8*512)); med.append([round(float(x),4) for x in a.mean((0,1))])
        d=np.asarray(Image.open(f'{D}/mat/{f}_disp.jpg').convert('L').resize((512,512),Image.LANCZOS),float); lo,hi=np.percentile(d,1),np.percentile(d,99); alt.paste(Image.fromarray((np.clip((d-lo)/max(hi-lo,1),0,1)*255).astype('u1')),(i%8*512,i//8*512))
    return hoja,alt,med
def cuartos(D):
    o=Image.new('RGB',(4096,1536))
    for i,f in enumerate(CUARTOS):
        a=lee(f'{D}/in/{f}.hdr'); l=a@L; a=a/np.median(l)*.2; g=(a@L)[...,None]; a=g+(a-g)*.85; a=a*(1+a/6)/(1+a); o.paste(Image.fromarray((np.clip(srgb(a),0,1)*255).astype('u1')).resize((1024,512),Image.LANCZOS),(i%4*1024,i//4*512))
    return o
def cielo(D,f,w,k,sat,tin):
    a=lee(f'{D}/{f}.hdr'); H,W,_=a.shape; l=a@L; y,x=np.unravel_index(l.argmax(),l.shape); a=a[:H//2]; h=H//2; el=(np.arange(h)+.5)/h*np.pi/2; cs=np.cos(el)*np.sin(el)
    a=np.minimum(a,np.percentile(a@L,99.3)*1.0) if k<.1 else a
    a=a*np.array(tin); g=(a@L)[...,None]; a=np.clip(g+(a-g)*sat,0,None); t=np.minimum(a,np.median(a@L)*7); irr=(t.mean(1)*cs[:,None]).sum(0)/cs.sum(); a=a*(k/(irr@L)); t=np.minimum(a,np.median(a@L)*7)
    irr=(t.mean(1)*cs[:,None]).sum(0)/cs.sum(); top=MAXC*(k/.52 if k<.1 else 1); b=np.clip(a/top,0,None); b=np.where(b>.8,.8+.2*(1-np.exp(-(b-.8)/.2)),b); b=achica(b,w,w//4)**(1/2.2)
    ban=lambda e0,e1:[round(float(v),4) for v in t[int(h*(1-e1/90)):int(h*(1-e0/90))].mean((0,1))]
    return Image.fromarray((np.clip(b,0,1)*255+np.random.default_rng(1).random(b.shape)).clip(0,255).astype('u1')),dict(az=round((x+.5)/W,4),el=round(90-180*(y+.5)/H,1),max=round(top,4),irr=[round(float(v),4) for v in irr],cen=ban(60,90),med=ban(18,35),hor=ban(1,7))
if __name__=='__main__':
    D,S=sys.argv[1:3]; o={}; h,al,med=materiales(D); n,o['mat']=webp(h,82); print('materiales',n); n,o['alt']=webp(al,68); print('alturas',n); o['nom']=[m[0] for m in MATS]; o['med']=med
    c=cuartos(D); n,o['cuartos']=webp(c,76); print('cuartos',n); o['cielos']={}
    for k,v in CIELOS.items(): im,d=cielo(D,*v); n,d['im']=webp(im,84); print(k,n,{a:b for a,b in d.items() if a!='im'}); o['cielos'][k]=d; os.environ.get('VER') and im.save(f'{D}/ver_{k}.png')
    if os.environ.get('VER'): h.resize((2048,1024)).save(f'{D}/ver_mat.jpg'); al.resize((2048,1024)).save(f'{D}/ver_alt.jpg')
    open(S,'w').write('/* Fotos del juego (Poly Haven, CC0). Sale de tools/fotos.py: no editar a mano. */\nwindow.FOTOS='+json.dumps(o,separators=(',',':'))+';\n'); print('total',round(os.path.getsize(S)/1e6,2),'MB')
