# Arma src/modelos.js con todos los modelos, el trim sheet y el relieve real de Machu Picchu.
# Uso: python exporta.py <atlas.png> <carpeta con teselas terrarium z12> <salida.js>
import sys,time,io,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import zlib; from autos2 import *; from hitos import *; from servicio import *; from tokio import *; from campo import *; from ciudad2 import NUEVOS; from piezas import PIEZAS
from PIL import Image
atlas,tes,sal=sys.argv[1:4]; O={}; t0=time.time(); tot=[0,0]
def pon(n,m,ao=3.,rayos=32,suelo=True,mete=.05,**x):
    o=cerrar(m,ao,rayos,suelo,mete=mete); O[n]=paquete(n,*o); O[n].update(x); tot[0]+=len(o[0]); tot[1]+=len(o[1])//3
for k,(E,w) in AUTOS.items():
    x=dict(L=E['L'],W=E['W'],R=E['R'],yf=E['yf'],yr=E['yr'],ru=w,**({'tri':1} if E.get('tri') else {}))
    for q in(1,0): pon(f'{k}_{q}',ensamblar(E,q),.9,48 if q else 16,**x)
for i in range(4):
    for q in(1,0): pon(f'rueda{i}_{q}',rueda(.35,.25,i,q),.3,24 if q else 0,False)
for q in(1,0): pon(f'bus_{q}',bus(q),1.5,24,L=11,W=2.5,R=.48,yf=3.4,yr=-3.4,ru=1)
for q in(1,0): pon(f'camion_{q}',camion(q),1.2,40 if q else 16,L=7.5,W=2.24,R=.48,yf=2.75,yr=-2.35,ru=1)
pon('letrero',letrero_taxi(),.3,0); pon('sirena',sirena(),.3,0); pon('robot',robot(),.5,32)
for i,f in enumerate(PIEZAS): pon(f'pieza{i}',f(),.3,0,False)
for n,fn,c in(('mi',miami,5),('pa',paris,4),('ro',roma,4),('an',andes,3),('to',torre,3)):
    for v in range(c):
        for q in(1,0): m,w,d,h=fn(v,q); pon(f'{n}{v}_{q}',m,5,32 if q else 20,True,.9,w=w,d=d,h=h)
for v,n in enumerate(('tk0','tk1','tk2','tk3','tk4','tk5')):
    for q in(1,0): m,w,d,h=tokio(v,q); pon(f'{n}_{q}',m,5,32 if q else 20,True,.9,w=w,d=d,h=h)
for n,fn in NUEVOS.items():
    for q in(1,0): m,w,d,h=fn(q); pon(f'{n}_{q}',m,5,32 if q else 20,True,.9,w=w,d=d,h=h)
for q in(1,0):
    for v in range(3): pon(f'palma{v}_{q}',palma(v,q),2,20)
    for t,c in(('platano',2),('pino',2),('cipres',2),('abeto',2),('arbusto',2)):
        for v in range(c): pon(f'{t}{v}_{q}',arbol(t,v,q),3 if t!='arbusto' else 1,20,mete=.3)
    for t in('miami','paris','roma','via'): pon(f'farol_{t}_{q}',farol(t,q),1,16)
    for k,f in HITOS.items(): pon(f'{k}_{q}',f(q),8 if k not in('meta','obelisco') else 3,28,True,.8)
for q in(1,0):
    for v in range(2): pon(f'cerezo{v}_{q}',cerezo(v,q),3,20,mete=.3)
    pon(f'farol_tokio_{q}',farol_tokio(q),1,16); pon(f'granja_{q}',granja(q),4,24,True,.5); pon(f'molino_{q}',molino(q),3,16,True,.3)
    for k,f in(('torre_tokio',torre_tokio),('pagoda',pagoda),('torii',torii)): pon(f'{k}_{q}',f(q),8 if k!='torii' else 3,28,True,.8)
for k,m in props_tokio().items(): pon(k,m,1.2,24,True,.12)
for k,m in props_campo().items(): pon(k,m,1.,16,True,.1)
pon('aspas',aspas(),1.,0,False)
m=M()
for i in range(6):
    o=M(); c=celda(2+i,12,m=.0015); o.box(-.62,-.03,-.62,.62,.03,.62,'#fff8ee',LISO,skip='-y +y'); o.quad((-.62,-.03,-.62),(.62,-.03,-.62),(.62,-.03,.62),(-.62,-.03,.62),'#ffffff',VENTANA,c,ao=0); o.quad((.62,.03,-.62),(-.62,.03,-.62),(-.62,.03,.62),(.62,.03,.62),'#ffffff',VENTANA,c,ao=0); pon(f'postal{i}',o,.3,0,False)
for i in range(2): pon(f'roca{i}',roca(i),1,20)
for k,m in props().items(): pon(k,m,1.5,24,True,.15)
for v in range(4): pon(f'persona{v}',persona(v),.5,24)
for v in range(4):
    for q in(1,0): pon(f"casa{v+1 if v else ''}_{q}",casa(q,v),4,40 if q else 20,True,.8,w=27.4,d=16,h=8.6)
for q in(1,0): pon(f'gasolinera_{q}',gasolinera(q),4,40 if q else 20,True,.8,w=24,d=16,h=7); pon(f'taller_{q}',taller(q),4,40 if q else 20,True,.8,w=18,d=16,h=8)
pon('habitaculo',habitaculo(),.35,40,False); pon('aguja',aguja(),.05,8,False); pon('habtecho',habtecho(),.35,24,False); pon('timon',timon(),.2,16,False)
for k in range(3): pon(f'aleron{k}',aleron(k),.5,0,False)
for k in range(4): pon(f'techo{k}',techo(k),.5,16,False)
a,b,c=rueda_gigante(1); pon('gran_soporte',a,5,20); pon('gran_aro',b,1,0,False); pon('gran_cabina',c,1,16,False)
im=Image.open(atlas); 
bf=io.BytesIO(); im.save(bf,'WEBP',quality=86,alpha_quality=90,method=6); O['_atlas']='data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode()
# relieve: 3x3 teselas alrededor de la ciudadela, normalizado a 0..255
T3=np.concatenate([np.concatenate([np.array(Image.open(f'{tes}/{x}_{y}.png').convert('RGB'),float) for x in(0,1,2)],1) for y in(0,1,2)],0)
H=T3[...,0]*256+T3[...,1]+T3[...,2]/256-32768; H=H[140:620,140:620]; im=Image.fromarray(H.astype('float32')).resize((128,128),Image.BOX); H=np.array(im); print('relieve real',round(H.min()),'a',round(H.max()),'m'); H=(H-H.min())/(H.max()-H.min())
O['_relieve']=base64.b64encode((H*255).astype('u1').tobytes()).decode()
# todos los modelos en un solo bloque: cada byte en su propia fila, guardando sólo la diferencia con el anterior, y comprimido (casi 5 veces menos)
def junta(o):
    b=np.frombuffer(base64.b64decode(o.pop('b')),'u1'); n=o['n']; a=b[:n*20]; f=[]; p=0
    for st in(8,4,4,4): q=a[p:p+n*st].reshape(n,st); p+=n*st; f.append(np.diff(q,axis=0,prepend=np.zeros((1,st),'u1')).T.tobytes())
    t='<u2' if n<65536 else '<u4'; i=np.frombuffer(b[n*20:].tobytes(),t); return b''.join(f)+np.diff(i,prepend=np.zeros(1,t)).astype(t).tobytes()
O['_b']=base64.b64encode(zlib.compress(b''.join(junta(O[k]) for k in O if k[0]!='_'),9)).decode()
s='/* Generado por tools/exporta.py: no editar a mano. */\nwindow.MODELOS='+json.dumps(O,separators=(',',':'))+';\n'; open(sal,'w').write(s)
print(len(O),'modelos',tot[0],'vértices',tot[1],'triángulos',round(len(s)/1e6,2),'MB',round(time.time()-t0),'s')
