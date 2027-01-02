# Rehace motor/materiales.js con texturas CC0 de Poly Haven ya bajadas (1k jpg: <nombre>_Diffuse.jpg y <nombre>_nor_gl.jpg, desde api.polyhaven.com/files/<nombre>).
# Uso: python3 herramientas/materiales.py <carpeta con los jpg>/ motor/materiales.js
import sys,io,base64,json
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
D=sys.argv.pop(1)
# nombre: (archivo, px, contraste, croma)
T=dict(tablas=('laminate_floor_02',640,1.15,.5),tablon=('weathered_brown_planks',640,.8,.35),ladrillo=('red_brick_03',640,.9,.6),piedra=('medieval_blocks_03',640,.95,.35),
 losas=('large_floor_tiles_02',640,.85,.3),marmol=('marble_01',640,1.2,.6),adoquin=('cobblestone_floor_08',768,.95,.5),lajas=('stone_tiles_02',640,.9,.3),yeso=('white_plaster_02',512,.55,.3),
 nieve=('snow_01',640,.45,.0),arena=('aerial_beach_01',768,1.5,.6),hierba=('leafy_grass',768,.75,.55),tierra=('gravelly_sand',640,.85,.5),asfalto=('asphalt_02',640,.7,.2),roca=('rock_face',640,.7,.35),veta=('wood_table_worn',512,.9,.3),tela=('denmin_fabric_02',384,.5,.0))
out={}; tot=0
for n,(f,px,k,cr) in T.items():
    a=np.asarray(Image.open(D+f+'_Diffuse.jpg').convert('RGB').resize((px,px),3)).astype(float)/255; a=a**2.2
    l=a@[.2126,.7152,.0722]; 
    b=gaussian_filter(l,px/7,mode='wrap'); d=l/np.maximum(b,1e-3)
    d=np.clip(d,.02,None)**k; d/=d.mean()
    c=a/np.maximum(l,1e-3)[...,None]; c=c/np.maximum(c.mean((0,1)),1e-3); c=1+(np.clip(c,.3,3)-1)*cr
    o=np.clip(d[...,None]*c*.5,0,1)**(1/2.2)
    L=[]
    for im,q,s in ((Image.fromarray((o*255).astype('uint8')),82,px),(Image.open(D+f+'_nor_gl.jpg').convert('RGB').resize((min(px,512),)*2,3),84,0)):
        z=io.BytesIO(); im.save(z,'JPEG',quality=q); L.append('data:image/jpeg;base64,'+base64.b64encode(z.getvalue()).decode())
    out[n]=L; t=sum(map(len,L)); tot+=t; print(n,t//1024,'KB',round(float(np.percentile(d,2)),2),round(float(np.percentile(d,98)),2))
open(sys.argv[1],'w').write('// Materiales reales (Poly Haven, CC0): [detalle neutro, relieve]. Se hace con herramientas/materiales.py; no editar a mano.\nwindow.MATERIALES='+json.dumps(out)+';\n'); print(tot//1024,'KB')
