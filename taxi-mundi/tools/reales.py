# Carros realistas: convierte modelos libres (Objaverse, CC BY / CC0) al formato del juego.
#   python reales.py carro <clave> <carpeta glb> <salida.npz>     un carro: mide, limpia lo que no se ve, hornea sombra
#   python reales.py junta <carpeta npz> <carpeta glb> <salida.js>   hoja de texturas y paquete final (src/carros.js)
# Los glb son datos descargados: se ejecuta siempre con "python -I" desde otra carpeta.
# Ejes de trabajo: x derecha, y adelante, z arriba, metros. Al empaquetar pasan a los de three.js (x, z, -y).
import sys,re,json,math,hashlib,io,os,struct,base64,zlib,glob
import numpy as np
LISO,METAL,VIDRIO,STOP,FARO,PINTURA=0,80,120,180,200,240
# f: archivo  L: largo real  g: giro para que mire a +y  m: material -> papel  n: nombre para los créditos
FICHA={
 'bambino':dict(f='1fc5596c',L=3.45,g=-90,m={'Material_1407':'pintura','Material_1440':'pintura','Material_1476':'luz','bumpers__0':'cromo'}),
 'sedan':dict(f='7fd6e157',L=4.75,g=-90),
 'suv':dict(f='2866efdf',L=4.72,g=-90),
 'combi':dict(f='09d718c9',L=4.9,g=-90),
 'camioneta':dict(f='ca196284',L=5.1,g=-90),
 'diva':dict(f='a6840c4f',L=4.85,g=-90),
 'chispa':dict(f='d78bdfc3',L=4.05,g=-90,m={'Material_1309':'luz'}),
 'vittoria':dict(f='b2261c47',L=4.2,g=-90),
 'limo':dict(f='8509a7f8',L=5.1,g=-90,alarga=(-.62,1.5)),
 'rayo':dict(f='3ab97705',L=4.45,g=-90),
 'cometa':dict(f='0a20e49a',L=4.6,g=0,max=15000,cuerpo=15000,encima=1,m={'clearcoat':'pintura','car_body':'otro'}),
 'brisa':dict(f='22abe528',L=4.5,g=180,descapota=1,m={'headlight_glass':'luz','Chrome_lights':'cromo'}),
 'moto':dict(f='99a87f79',L=2.9,g=180,tri=1,tinta=1),
 'poli':dict(f='61766c1e',L=5.1,g=-90,dos=1),
 'bus':dict(f='14fe03d7',L=10.4,g=90,col={'standard2':(.62,.62,.60),'standard21':(.045,.055,.065),'seat':(.03,.055,.12),'wood':(.30,.29,.27)},max=16000,m={'material':'rueda','material_4':'rueda','standard':'pintura','1616862037160':'nada','standard111':'luz','standard1111':'luz','standard11111':'cromo','seat':'otro'}),
 'camion':dict(f='cbc508a5',L=7.5,g=90),
 'hatch':dict(f='055ff8a2',L=4.0,g=-90),
 'familiar':dict(f='aa0becb6',L=5.1,g=-90),
 'clasico':dict(f='5c17c582',L=4.4,g=-90),
}
def papel(mat,obj,F):
    m=mat.lower(); o=obj.lower(); e=F.get('m',{})
    if re.match(r'car_wheel',o): return 'rueda'
    if e.get(mat): return e[mat]
    if re.match(r'(head|stop|tail)_?light',o) and 'body' in m: return 'luz'
    if re.search(r'badge|logo|emblem|shadow|decal',m): return 'nada'
    if re.search(r'plate',m): return 'placa'
    if re.search(r'caliper',o): return 'nada'
    if re.search(r'rim(?!_?glass)|tire|tier|tyre|wheel|felg',m) and not re.search(r'trim|glass',m) or re.search(r'wheel(?!.?arch)|stamp_|tire|tyre|brake_?dis|brakes?_(f|r)[lr]',o) and not re.search(r'steering',o): return 'rueda'
    if re.search(r'brake',m): return 'rueda'
    if re.search(r'glass',m) and not re.search(r'light|lamp|rim|trim|frame',m): return 'vidrio'
    if re.search(r'light|lamp|led',m) and 'body' not in m: return 'luz'
    if re.search(r'body|paint|colou?r',m) and not re.search(r'rim|trim',m): return 'pintura'
    if re.search(r'chrome',m): return 'cromo'
    return 'otro'

def lin2s(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
# ---------------------------------------------------------------- lectura
def lee(ruta,F):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=ruta)
    for a in bpy.data.objects:
        if a.animation_data: a.animation_data_clear()
    bpy.context.view_layer.update(); MT={}; lim=[]; P=[];N=[];U=[];K=[]
    def mate(m,obj):                              # F['col'] cambia el color de un material del original
        k=(m.name if m else '-',papel(m.name if m else '-',obj,F))
        if k in MT: return MT[k]
        d=dict(n=k[0],p=k[1],c=(.5,.5,.5),me=0.,ro=.5,al=1.,im=None)
        b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m and m.node_tree else None
        if b:
            d['c']=F.get('col',{}).get(k[0],tuple(b.inputs['Base Color'].default_value)[:3]); d['me']=b.inputs['Metallic'].default_value; d['ro']=b.inputs['Roughness'].default_value; d['al']=b.inputs['Alpha'].default_value
            q=[l.from_node for l in b.inputs['Base Color'].links]; v=set()
            while q:
                n=q.pop()
                if n in v: continue
                v.add(n)
                if n.type=='TEX_IMAGE' and n.image and n.image.packed_file: d['im']=hashlib.md5(n.image.packed_file.data).hexdigest()[:10]; break
                for i in n.inputs: q+=[l.from_node for l in i.links]
        d['i']=len(lim); lim.append(d); MT[k]=d; return d
    for o in bpy.data.objects:
        if o.type!='MESH' or not len(o.data.polygons): continue
        me=o.data; me.calc_loop_triangles(); nt=len(me.loop_triangles); M=np.array(o.matrix_world); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        tv=np.empty(nt*3,int); me.loop_triangles.foreach_get('vertices',tv); tl=np.empty(nt*3,int); me.loop_triangles.foreach_get('loops',tl); tm=np.empty(nt,int); me.loop_triangles.foreach_get('material_index',tm)
        cn=np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)@np.linalg.inv(M[:3,:3]); cn/=np.maximum(np.linalg.norm(cn,axis=1,keepdims=True),1e-9)
        if me.uv_layers: uv=np.empty(len(me.loops)*2); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
        else: uv=np.zeros((len(me.loops),2))
        ids=np.array([mate(s.material,o.name)['i'] for s in o.material_slots] or [mate(None,o.name)['i']])
        P.append(co[tv].reshape(-1,3,3)); N.append(cn[tl].reshape(-1,3,3)); U.append(uv[tl].reshape(-1,3,2)); K.append(ids[np.clip(tm,0,len(ids)-1)])
    return [np.concatenate(x) for x in(P,N,U,K)],lim
def gira(P,g):
    a=math.radians(g); c,s=math.cos(a),math.sin(a); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); return P@R.T
def corrige(P,N):                                 # el orden de los puntos debe coincidir con la normal
    f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); mal=(f*N.sum(1)).sum(1)<0; return mal
# ---------------------------------------------------------------- texturas repetidas: corta cada triángulo en los bordes de la hoja
def corta(P,N,U,K,fo):
    """fo: foto (256x256x3) de cada material o None. Devuelve también el color liso de los triángulos sin dibujo (o -1)."""
    sp=[];sn=[];su=[];sk=[]; liso=np.full((len(P),3),-1.); W=np.array([(a/7,b/7,1-(a+b)/7) for a in range(8) for b in range(8-a)])
    U=U-np.floor(U.mean(1)+1e-6)[:,None]; ok=((U>-.004)&(U<1.004)).all((1,2)); rep=np.ptp(U,1).max(1)
    for i in np.where(~ok)[0]:
        im=fo.get(int(K[i]))
        if im is None: U[i]=.5; ok[i]=True; continue
        w=(W@U[i])%1; c=im[np.clip(((1-w[:,1])*255).astype(int),0,255),np.clip((w[:,0]*255).astype(int),0,255)]
        if c.std(0).max()<.055 or rep[i]>7: liso[i]=c.mean(0); U[i]=.5; ok[i]=True; continue
        pol=[np.concatenate([P[i,j],N[i,j],U[i,j]]) for j in range(3)]; pols=[pol]
        for ax in(6,7):
            nue=[]
            for po in pols:
                a=min(v[ax] for v in po); b=max(v[ax] for v in po)
                for c in range(math.floor(a+1e-6),math.ceil(b-1e-6)):
                    q=po
                    for val,sg in((c,1),(c+1,-1)):
                        r=[]
                        for j in range(len(q)):
                            A,B=q[j],q[(j+1)%len(q)]; da=(A[ax]-val)*sg; db=(B[ax]-val)*sg
                            if da>=0: r.append(A)
                            if (da>0)!=(db>0) and abs(da-db)>1e-9: r.append(A+(B-A)*(da/(da-db)))
                        q=r
                        if len(q)<3: break
                    if len(q)>=3: q=[v.copy() for v in q]; [v.__setitem__(ax,v[ax]-c) for v in q]; nue.append(q)
            pols=nue
        for q in pols:
            for j in range(1,len(q)-1): t=np.stack([q[0],q[j],q[j+1]]); sp.append(t[:,:3]); sn.append(t[:,3:6]); su.append(t[:,6:]); sk.append(K[i])
    if sp: P=np.concatenate([P[ok],sp]); N=np.concatenate([N[ok],sn]); U=np.concatenate([U[ok],su]); K=np.concatenate([K[ok],sk]); liso=np.concatenate([liso[ok],np.full((len(sp),3),-1.)])
    return P,N,np.clip(U,0,1),K,liso
# ---------------------------------------------------------------- rayos
def arbol(P):
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    V=[Vector(v) for v in P.reshape(-1,3)]; return BVHTree.FromPolygons(V,[(i,i+1,i+2) for i in range(0,len(V),3)],all_triangles=True)
def rumbos(n,bajo,medio=None):
    from mathutils import Vector
    R=[]
    for i in range(n):
        z=bajo+(1-bajo)*((i*.6180339+.31)%1); a=i*2.399963; s=math.sqrt(max(0,1-z*z)); v=Vector((s*math.cos(a),s*math.sin(a),z))
        if medio is None or v.x>medio: R.append(v)
    return R
def visibles(P,bv,R,dist=14):
    """Por triángulo: 0 no se ve, 1 se ve de frente, 2 sólo por detrás."""
    from mathutils import Vector
    out=np.zeros(len(P),int); rc=bv.ray_cast; pesos=[(1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8)]
    f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); ar=np.linalg.norm(f,axis=1)/2; f/=np.maximum(ar*2,1e-12)[:,None]
    for i in range(len(P)):
        if ar[i]<1e-9: continue
        n=Vector(f[i]); ps=[Vector(P[i].T@np.array(w)) for w in(pesos+[(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)] if ar[i]>.01 else pesos)]; at=0
        for p in ps:
            a=p+n*.002; b=p-n*.002
            for r in R:
                if r.dot(n)>.02:
                    if rc(a,r,dist)[0] is None: out[i]=1; break
                elif not at and rc(b,r,dist)[0] is None: at=1
            if out[i]: break
        if not out[i] and at: out[i]=2
    return out
def sombra(P,N,bv,n=36,dist=.9,hunde=.22):
    """Luz que llega a cada esquina (0 a 1)."""
    from mathutils import Vector
    R=rumbos(n,.02); c=P.mean(1,keepdims=True); Q=P+(c-P)*hunde; out=np.ones(P.shape[:2]); memo={}; rc=bv.ray_cast
    for i in range(len(P)):
        for j in range(3):
            nn=N[i,j]; k=(tuple(np.round(Q[i,j]*400).astype(int)),tuple(np.round(nn*8).astype(int)))
            a=memo.get(k)
            if a is None:
                w=Vector(nn); u=w.orthogonal().normalized(); v=w.cross(u); o=Vector(Q[i,j])+w*.006; oc=0
                for r in R:
                    h=rc(o,u*r.x+v*r.y+w*r.z,dist)
                    if h[0] is not None: oc+=1-.7*h[3]/dist
                a=memo[k]=1-oc/n
            out[i,j]=a
    k=np.round(P.reshape(-1,3)*500).astype(int); kn=np.round(N.reshape(-1,3)*6).astype(int); _,inv=np.unique(np.concatenate([k,kn],1),axis=0,return_inverse=True); inv=inv.ravel(); s=np.bincount(inv,out.ravel()); m=np.bincount(inv); return (s/m)[inv].reshape(out.shape)
# ---------------------------------------------------------------- reducir triángulos con Blender
def reduce(P,N,U,K,meta,ang=40):
    import bpy
    if len(P)<=meta: return P,N,U,K
    k=np.round(P.reshape(-1,3)*2000).astype(int); _,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.ravel().reshape(-1,3); V=P.reshape(-1,3)[ix]
    b=(inv[:,0]!=inv[:,1])&(inv[:,1]!=inv[:,2])&(inv[:,0]!=inv[:,2]); inv=inv[b]; U=U[b]; K=K[b]
    me=bpy.data.meshes.new('r'); me.from_pydata(V.tolist(),[],inv.tolist()); ul=me.uv_layers.new(); ul.data.foreach_set('uv',U.reshape(-1)) if len(me.loops)==len(U)*3 else None
    for _ in range(int(K.max())+1): me.materials.append(None)
    me.polygons.foreach_set('material_index',K.astype(int)); me.update(); ob=bpy.data.objects.new('r',me); bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=meta/len(inv); m.use_collapse_triangulate=True
    e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); q=e.to_mesh(); q.calc_loop_triangles(); nt=len(q.loop_triangles); co=np.empty(len(q.vertices)*3); q.vertices.foreach_get('co',co); co=co.reshape(-1,3); tv=np.empty(nt*3,int); q.loop_triangles.foreach_get('vertices',tv); tl=np.empty(nt*3,int); q.loop_triangles.foreach_get('loops',tl); tm=np.empty(nt,int); q.loop_triangles.foreach_get('material_index',tm); uv=np.empty(len(q.loops)*2); q.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
    P2=co[tv].reshape(-1,3,3); U2=uv[tl].reshape(-1,3,2); e.to_mesh_clear(); bpy.data.objects.remove(ob,do_unlink=True); return P2,suaves(P2,ang),U2,tm
def suaves(P,ang=40):
    f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); fn=f/np.maximum(np.linalg.norm(f,axis=1,keepdims=True),1e-12); k=np.round(P.reshape(-1,3)*2000).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); ca=math.cos(math.radians(ang)); ve=[[] for _ in range(inv.max()+1)]
    for c,i in enumerate(inv): ve[i].append(c//3)
    N=np.zeros((len(P)*3,3))
    for c,i in enumerate(inv):
        t=ve[i]; g=fn[t]@fn[c//3]>ca; n=f[t][g].sum(0); l=np.linalg.norm(n); N[c]=n/l if l>1e-12 else fn[c//3]
    return N.reshape(-1,3,3)
# ---------------------------------------------------------------- convertible
def corta_plano(q,ax,val,sg):
    r=[]
    for j in range(len(q)):
        A,B=q[j],q[(j+1)%len(q)]; da=(A[ax]-val)*sg; db=(B[ax]-val)*sg
        if da>=0: r.append(A)
        if (da>0)!=(db>0) and abs(da-db)>1e-9: r.append(A+(B-A)*(da/(da-db)))
    return r
def descapota(P,N,U,K,pa,MT,zb=.90,yh=.06,yt=-1.30):
    """Quita el techo desde el marco del parabrisas (yh) hasta la maletera (yt), forra las puertas por dentro y pone la capota doblada."""
    sP=[];sN=[];sU=[];sK=[]; bordes=[]; base=max(m['i'] for m in MT)+1
    MT.append(dict(n='cuero',p='otro',c=(.16,.075,.035),me=0.,ro=.45,al=1.,im=None,i=base)); MT.append(dict(n='lona',p='otro',c=(.012,.012,.014),me=0.,ro=.9,al=1.,im=None,i=base+1))
    for i in range(len(P)):
        p=pa[K[i]]; z=P[i]
        if p=='rueda' or z[:,2].max()<=zb or z[:,1].min()>=yh or z[:,1].max()<yt-.55: sP.append(P[i]);sN.append(N[i]);sU.append(U[i]);sK.append(K[i]); continue
        q=[np.concatenate([P[i,j],N[i,j],U[i,j]]) for j in range(3)]; trozos=[]
        f=corta_plano(q,1,yh,1); trozos.append(f); at=corta_plano(q,1,yh,-1)
        if len(at)>=3:
            lim=lambda y: zb if y>yt else 9
            if np.mean([v[1] for v in at])<yt:
                if min(v[2] for v in at)<zb+.03 and abs(np.mean([v[4] for v in at]))<.9:
                    b=corta_plano(at,2,zb+.03,-1)
                    if len(b)>=3: trozos.append(b)
            else:
                b=corta_plano(at,2,zb,-1); trozos.append(b); e=[v for v in b if abs(v[2]-zb)<1e-4]
                if len(e)==2 and p=='pintura': bordes.append((e[0][:3],e[1][:3]))
        for t in trozos:
            for j in range(1,len(t)-1): w=np.stack([t[0],t[j],t[j+1]]); sP.append(w[:,:3]); sN.append(w[:,3:6]); sU.append(w[:,6:]); sK.append(K[i])
    P,N,U,K=np.array(sP),np.array(sN),np.array(sU),np.array(sK); eP=[];eK=[]
    def cara(a,b,c,d,k): eP.extend([np.array([a,b,c]),np.array([a,c,d])]); eK.extend([k,k])
    # forro de las puertas: la misma chapa, 7 cm hacia adentro y al revés
    c=P.mean(1); f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); f/=np.maximum(np.linalg.norm(f,axis=1),1e-9)[:,None]; g=(pa[np.minimum(K,len(pa)-1)]=='pintura')&(np.abs(c[:,0])>.5)&(np.abs(f[:,0])>.6)&(f[:,0]*c[:,0]>0)&(c[:,1]<.75)&(c[:,1]>yt)&(c[:,2]>.28)
    for t in P[g]: q=t[::-1].copy(); q[:,0]-=np.sign(q[:,0])*.075; eP.append(q); eK.append(base)
    for a,b in bordes:                             # filo de la puerta
        if abs(a[0])<.45: continue
        s=np.sign(a[0]); d=np.array([-.075*s,0,0]); q=(a,b,b+d,a+d); n=np.cross(q[1]-q[0],q[2]-q[0]); q=q if n[2]>0 else q[::-1]; cara(*q,base)
    # capota doblada: perfil redondo de lado a lado
    an=.66; nx=14; pr=[(yt+.34,zb-.10),(yt+.36,zb+.02),(yt+.30,zb+.085),(yt+.16,zb+.115),(yt+.0,zb+.10),(yt-.12,zb+.05),(yt-.20,zb-.03)]
    def pun(i,j):
        t=i/nx*2-1; x=an*t; c_=1-abs(t)**6*.55; y,z=pr[j]; return np.array([x,y-(abs(t)**4)*.02+.10*abs(t)**3*(1 if j<3 else .3),zb-.06+(z-zb+.06)*c_])
    for i in range(nx):
        for j in range(len(pr)-1): cara(pun(i,j),pun(i+1,j),pun(i+1,j+1),pun(i,j+1),base+1)
    # asientos de cuero: dos butacas adelante y una banca atrás, hechos por secciones
    def tira(S,k,tapa=1):
        for a,b in zip(S,S[1:]):
            for j in range(len(a)-1): cara(a[j],b[j],b[j+1],a[j+1],k)
        for s,g in((S[0],1),(S[-1],-1)):
            if tapa:
                c=s.mean(0)
                for j in range(len(s)-1): eP.append(np.array([c,s[j],s[j+1]] if g>0 else [c,s[j+1],s[j]])); eK.append(k)
    anc=[(-1,0),(-1,.72),(-.94,1.),(-.74,.93),(-.46,.70),(0,.66),(.46,.70),(.74,.93),(.94,1.),(1,.72),(1,0)]
    def asiento(x,y,z,w,al,lar,k=base):
        h=.19; tira([np.array([(x+u*w*e,y+f*lar,z+v*h*t) for u,v in anc][::-1]) for f,t,e in((-.5,.92,1),(.1,.96,1),(.38,1.,1),(.48,.86,.97),(.5,.5,.94))],k)
        c,s=np.cos(.24),np.sin(.24); pt=lambda u,d,l: (x+u,y-lar*.5+d*c-l*s-.02,z+.10+l*c+d*s)
        tira([np.array([pt(u*w*e,v*.17*t,l*al) for u,v in anc]) for l,t,e in((0,.95,1),(.25,1.,1),(.62,.92,.96),(.9,.78,.84),(.985,.55,.76),(1.,.25,.70))],k)
        return pt
    for x in(-.37,.37):
        pt=asiento(x,.02,.19,.245,.60,.52); tira([np.array([pt(u*.13*e,.02+v*.11*t,l) for u,v in((-1,0),(-1,.7),(-.8,1),(0,1.06),(.8,1),(1,.7),(1,0),(0,-.25),(-1,0))]) for l,t,e in((.625,.6,.86),(.645,1,1),(.755,1,1),(.79,.55,.84))],base)
        for u in(-.05,.05): tira([np.array([pt(u+.007*np.cos(a),.05+.007*np.sin(a),l) for a in np.arange(0,6.3,2.0944)][::-1]) for l in(.57,.64)],base+1,0)
    asiento(0,-.70,.24,.60,.47,.42)
    eP=np.array(eP); eN=suaves(eP,50); print('  descapotado: forro y capota',len(eP)); return np.concatenate([P,eP]),np.concatenate([N,eN]),np.concatenate([U,np.full((len(eP),3,2),.5)]),np.concatenate([K,np.array(eK)])
# ---------------------------------------------------------------- un carro
def imagenes(ruta):
    from PIL import Image
    b=open(ruta,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bi=b[28+n:]; D={}; tx=j.get('textures',[])
    def dato(i): v=j['bufferViews'][j['images'][i]['bufferView']]; return bi[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
    for m in j.get('materials',[]):
        p=m.get('pbrMetallicRoughness',{}); q=p.get('baseColorTexture') or m.get('extensions',{}).get('KHR_materials_pbrSpecularGlossiness',{}).get('diffuseTexture'); r=p.get('metallicRoughnessTexture')
        if not q: continue
        d=dato(tx[q['index']]['source']); h=hashlib.md5(d).hexdigest()[:10]
        if h not in D: D[h]=dict(c=d,mr=dato(tx[r['index']]['source']) if r else None,me=p.get('metallicFactor',1),ro=p.get('roughnessFactor',1),n=m.get('name'))
    return D
def carro(k,dirg,sal):
    from PIL import Image
    F=FICHA[k]; ruta=f"{dirg}/{F['f']}.glb"; (P,N,U,K),MT=lee(ruta,F); pa=np.array([m['p'] for m in MT]); P=gira(P,F['g']); N=gira(N,F['g']); b=pa[K]!='nada'; P,N,U,K=P[b],N[b],U[b],K[b]
    esR=pa[K]=='rueda'; cu=P[~esR].reshape(-1,3); es=F['L']/(cu[:,1].max()-cu[:,1].min()); P=P*es; cu=P[~esR].reshape(-1,3); piso=P[esR].reshape(-1,3)[:,2].min() if esR.any() else cu[:,2].min()
    P-=np.array([(cu[:,0].max()+cu[:,0].min())/2,(cu[:,1].max()+cu[:,1].min())/2,piso]); mal=corrige(P,N); P[mal]=P[mal][:,::-1]; N[mal]=N[mal][:,::-1]; U[mal]=U[mal][:,::-1]
    if F.get('encima'):                            # la laca repite la chapa: se queda la laca (pintura)
        from mathutils import Vector
        bl=arbol(P[pa[K]=='pintura']); f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); f/=np.maximum(np.linalg.norm(f,axis=1),1e-12)[:,None]; cc=P.mean(1); g=np.array([pa[k_]!='otro' or not any(bl.ray_cast(Vector(c_-n_*.004),Vector(n_),.03)[0] is not None for n_ in(f_,)) for k_,c_,f_ in zip(K,cc,f)]); P,N,U,K=P[g],N[g],U[g],K[g]; print('  sin chapa repetida',len(P))
    if F.get('tri'):                               # las ruedas vienen pegadas al resto: piezas sueltas redondas que tocan el piso
        q=np.round(P.reshape(-1,3)*1000).astype(int); _,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.ravel().reshape(-1,3); pa_=np.arange(inv.max()+1)
        def raiz(i):
            while pa_[i]!=i: pa_[i]=pa_[pa_[i]]; i=pa_[i]
            return i
        for a_,b_,c_ in inv: ra=raiz(a_); pa_[raiz(b_)]=ra; pa_[raiz(c_)]=ra
        gr=np.array([raiz(i) for i in inv[:,0]]); caj={}
        for h in np.unique(gr): v=P[gr==h].reshape(-1,3); caj[h]=(v.min(0),v.max(0))
        rd=[(a_,b_) for a_,b_ in caj.values() if a_[2]<.06 and b_[2]-a_[2]>.3 and abs((b_[1]-a_[1])/(b_[2]-a_[2])-1)<.12 and b_[0]-a_[0]<.3]; print('  ruedas sueltas',len(rd)); nr=len(MT); MT.append({**MT[0],'p':'rueda','i':nr}); pa=np.append(pa,'rueda')
        for h,(a_,b_) in caj.items():
            if any((a_>=x_-.02).all() and (b_<=y_+.02).all() for x_,y_ in rd): K[gr==h]=nr
    if F.get('alarga'):                            # limusina: se estira por la mitad de la puerta de atrás
        ym,D=F['alarga']; v=P.reshape(-1,3); v[v[:,1]<ym,1]-=D; v[:,1]+=D/2; P=v.reshape(-1,3,3); F={**F,'L':F['L']+D}
    if F.get('descapota'): P,N,U,K=descapota(P,N,U,K,pa,MT); pa=np.array([m['p'] for m in MT])
    esR=pa[K]=='rueda'; c=P.mean(1); info={}
    # ruedas: cuatro grupos; el radio sale del alto del grupo
    R=[]
    for sy in(1,-1):
        g=esR&(c[:,1]*sy>0)&((c[:,0]>0)|bool(F.get('tri') and sy>0))
        if not g.any(): R.append(None); continue
        q=P[g].reshape(-1,3); R.append(dict(x=(q[:,0].max()+q[:,0].min())/2,y=(q[:,1].max()+q[:,1].min())/2,r=(q[:,2].max()-q[:,2].min())/2,w=q[:,0].max()-q[:,0].min(),z=(q[:,2].max()+q[:,2].min())/2,g=g))
    a,t=R
    print(k,'escala',round(es,4),'ancho',round(np.ptp(P[~esR].reshape(-1,3)[:,0]),2),'alto',round(P.reshape(-1,3)[:,2].max(),2),'tri',len(P),'ruedas',[{z:round(float(v),3) for z,v in w.items() if z!='g'} if w else None for w in R],flush=True)
    q=P[~esR].reshape(-1,3); q=q[(q[:,2]>.25)&(q[:,2]<.75)]; info.update(**({'tri':1} if F.get('tri') else {}),ru='_'+k,L=F['L'],W=round(float(np.percentile(np.abs(q[:,0]),99.5)*2),3),R=round(float(a['z']),3),Rt=round(float(t['z']),3),yf=round(float(a['y']),3),yr=round(float(t['y']),3),rx=round(float(a['x']),3),rt=round(float(t['x']),3))
    im={h:np.asarray(Image.open(io.BytesIO(d['c'])).convert('RGB').resize((256,256)),float)/255 for h,d in imagenes(ruta).items()}
    fo={m['i']:im.get(m['im']) for m in MT}
    def muestra(u,i):                              # color de la foto en el centro de cada triángulo (sRGB)
        q=u.mean(1)%1; return i[np.clip(((1-q[:,1])*255).astype(int),0,255),np.clip((q[:,0]*255).astype(int),0,255)]
    def pinta(P,U,K,liso=None):                               # color y código por triángulo, y qué foto usa
        C=np.ones((len(P),3)); A=np.zeros(len(P),int); I=np.full(len(P),-1); y=P.mean(1)[:,1]
        for m in MT:
            g=K==m['i']
            if not g.any(): continue
            p=m['p']; co=lin2s(np.array(m['c']))
            if m['im'] in im and p!='vidrio': I[g]=list(im).index(m['im']); ss=muestra(U[g],im[m['im']])
            else: C[g]=co; ss=np.tile(co,(g.sum(),1))
            if p=='pintura':
                A[g]=PINTURA
                if m['im'] not in im: C[g]=1
                elif F.get('dos'): C[g]=np.where(ss.mean(1)>.45,1,.02)[:,None]; I[g]=-1
                else:                              # una sola foto para todo: sólo lo blanco es pintura
                    bl=(ss.mean(1)>.55)&(np.ptp(ss,1)<.14); q=np.full(g.sum(),PINTURA); q[~bl]=LISO; A[g]=q; cc=C[g]; ii=I[g]; cc[bl]=1; ii[bl]=-1; C[g]=cc; I[g]=ii
            elif F.get('tinta') and m['im'] in im and p=='otro':
                am=(ss[:,0]>.75)&(ss[:,1]>.5)&(ss[:,2]<.3); q=np.zeros(g.sum(),int); q[am]=PINTURA; A[g]=q; cc=C[g]; ii=I[g]; cc[am]=1; ii[am]=-1; C[g]=cc; I[g]=ii
            elif p=='vidrio': A[g]=VIDRIO; C[g]=(.1,.12,.13)
            elif p=='cromo': A[g]=METAL; C[g]=np.maximum(C[g],.62) if m['im'] not in im else 1
            elif p=='luz':
                r,ve,az=ss[:,0],ss[:,1],ss[:,2]; rojo=(r>.16)&(r>1.9*np.maximum(ve,az)); amb=(r>.2)&(r>1.25*ve)&(ve>1.5*az)&~rojo; br=(ss.min(1)>.14)&~rojo&~amb
                q=np.zeros(g.sum(),int); q[rojo&(y[g]<0)]=STOP; q[br&(y[g]>0)]=FARO; A[g]=q
            elif p=='placa': A[g]=LISO
            elif m['im'] not in im and m['me']>.6 and m['ro']<.45 and co.mean()>.3: A[g]=METAL
        if liso is not None: g=liso[:,0]>=0; C[g]=liso[g]; I[g]=-1
        return C,A,I
    # lo que se ve desde afuera (por las ventanas también)
    vid=pa[K]=='vidrio'; cue=~esR; bv=arbol(P[cue&~vid]); ok=np.where(cue)[0]; v=visibles(P[ok],bv,rumbos(70,-.16)); al=v==2; i=ok[al]; P[i]=P[i][:,::-1]; N[i]=-N[i][:,::-1]; U[i]=U[i][:,::-1]; ok=ok[v>0]; print('  cuerpo',cue.sum(),'->',len(ok),flush=True)
    res={}
    def guarda(n,P,N,U,K,bv=None,ry=36,di=.9):
        P,N,U,K,li=corta(P,N,U,K,fo); C,A,I=pinta(P,U,K,li); ao=sombra(P,N,bv,ry,di) if bv else np.ones((len(P),3)); res.update({n+'_P':P,n+'_N':N,n+'_U':U,n+'_C':C,n+'_A':A,n+'_I':I,n+'_ao':ao})
    todo=arbol(np.concatenate([P[ok][~vid[ok]],P[esR],np.array([[[-9,-9,-.01],[9,-9,-.01],[9,9,-.01]],[[-9,-9,-.01],[9,9,-.01],[-9,9,-.01]]])]))
    o1=ok[~vid[ok]]; p,n,u,kk=P[o1],N[o1],U[o1],K[o1]
    bo=pa[kk]=='pintura'
    if F.get('cuerpo') and len(p)>F['cuerpo']: r=reduce(p,n,u,kk,F['cuerpo'],55); p,n,u,kk=r; print('  todo reducido a',len(p))
    elif len(p)>F.get('max',13000):
        r=reduce(p[~bo],n[~bo],u[~bo],kk[~bo],max(3000,F.get('max',13000)-bo.sum())); p,n,u,kk=[np.concatenate([x[bo],y]) for x,y in zip((p,n,u,kk),r)]; print('  reducido a',len(p),flush=True)
    guarda('1',p,n,u,kk,todo); print('  cerca',len(res['1_P']),flush=True); o2=ok[vid[ok]]; guarda('v',P[o2],N[o2],U[o2],K[o2])
    # de lejos: sin interior y con vidrio opaco
    v=visibles(P[ok],arbol(P[ok]),rumbos(40,-.05)); oo=ok[v>0]; q=reduce(P[oo],N[oo],U[oo],K[oo],1500); guarda('0',*q,todo,20); print('  lejos',len(oo),'->',len(q[0]),len(res['0_P']),flush=True)
    # rueda derecha de adelante, centrada, de radio 0.35
    w=t if a['w']>t['w']*1.2 and not F.get('tri') else a      # si las de adelante vienen dobladas, se usa la de atrás
    g=np.where(w['g'])[0]; rp=(P[g]-np.array([w['x'],w['y'],w['z']]))*.35/w['r']; br=arbol(rp); v=visibles(rp,br,rumbos(150,-1,.12)); al=v==2; rn=N[g].copy(); ru=U[g].copy(); rp[al]=rp[al][:,::-1]; rn[al]=-rn[al][:,::-1]; ru[al]=ru[al][:,::-1]; s=v>0; rp,rn,ru,rk=rp[s],rn[s],ru[s],K[g][s]
    if len(rp)>1500: rp,rn,ru,rk=reduce(rp,rn,ru,rk,1500)
    guarda('r1',rp,rn,ru,rk,arbol(rp),24,.25); q=reduce(rp,rn,ru,rk,170,55); guarda('r0',*q); print('  rueda',len(g),'->',len(rp),'/',len(q[0]),flush=True)
    # medidas para letrero, alerón y luces
    C,A,I=pinta(P[ok],U[ok],K[ok]); Q=P[ok].mean(1); V=P[ok].reshape(-1,3); te=V[np.abs(V[:,0])<.35]; alto=te[:,2].max(); yy=te[te[:,2]>alto-.03][:,1]; info['te']=[0,round(float(alto),3),round(float(-yy.mean()),3)]
    lo=V[(V[:,1]<-F['L']/2+.42)&(np.abs(V[:,0])<.7)]; info['co']=[0,round(float(lo[:,2].max()),3),round(F['L']/2-.3,3)]
    for nom,cod in(('fa',FARO),('pi',STOP)):
        g=(A==cod)&(Q[:,0]>0)
        if g.any(): z=Q[g]; w=np.linalg.norm(np.cross(P[ok][g][:,1]-P[ok][g][:,0],P[ok][g][:,2]-P[ok][g][:,0]),axis=1); z=(z*w[:,None]).sum(0)/w.sum(); info[nom]=[round(float(z[0]),3),round(float(z[2]),3),round(float(-z[1]),3)]
        else: print('  sin',nom)
    print('  ',info,flush=True); np.savez_compressed(sal,info=json.dumps(info),fotos=json.dumps(list(im)),mats=json.dumps([[m['n'],m['p'],m['im']] for m in MT]),**res)
# ---------------------------------------------------------------- hoja de texturas y paquete
LADO=8                                              # celdas de 512 por lado
def placas():
    """Placas propias (letras al azar), en la misma cuadrícula de la foto original."""
    from PIL import Image,ImageDraw,ImageFont
    import random
    r=random.Random(4); W,H=1024,1024; im=Image.new('RGB',(W,H),'#e9ebea'); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44); cw,ch=W/6,H/12
    for j in range(12):
        for i in range(6):
            x,y=i*cw,j*ch; d.rectangle((x+3,y+5,x+cw-4,y+ch-6),outline='#39424d',width=3); s=''.join(r.choice('ABCDFGHJKLMNPRSTVXZ') for _ in range(3))+' '+''.join(r.choice('0123456789') for _ in range(3)); b=d.textbbox((0,0),s,font=f); e=(cw-26)/(b[2]-b[0]); t=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(t).text((-b[0],-b[1]),s,font=f,fill=255); t=t.resize((int(cw-26),int(ch*.56))); im.paste((28,34,44),(int(x+13),int(y+ch*.22)),t)
    return im.transpose(Image.FLIP_TOP_BOTTOM)
def retoca(h,im):
    """Tapa letras de marcas y quita colores fuertes en las fotos que lo necesitan."""
    from PIL import Image,ImageDraw
    W,H=im.size; d=ImageDraw.Draw(im); k=h[:6]
    if k=='20b76b': d.rectangle((.215*W,.62*H,.40*W,.68*H),fill=(232,170,20))
    elif k=='ac7b5f':
        for x,y,a,b in((.145,.145,.235,.24),(0,.14,.065,.21)): d.rectangle((x*W,y*H,a*W,b*H),fill=(205,207,206))
    elif k=='934ec7': a=np.asarray(im,float); l=a.mean(2,keepdims=True); im=Image.fromarray(np.clip(l*.95+(a-l)*.06,0,255).astype('u1'))
    return im
def paquete(P,N,U,C,A):
    """Mismo formato que base.paquete: posición 16 bits, normal 8, uv 16, color 8; junta los vértices iguales."""
    p=P.reshape(-1,3); n=N.reshape(-1,3); u=U.reshape(-1,2); c=C.reshape(-1,3); a=np.repeat(A,3); lo,hi=p.min(0),p.max(0); e=np.maximum(hi-lo,1e-5)
    Q=np.concatenate([np.round((p-lo)/e*65535),np.round(n*127),np.round(np.clip(u,0,1)*65535),np.round(np.clip(c,0,1)*255),a[:,None]],1).astype(int); V,inv=np.unique(Q,axis=0,return_inverse=True); inv=inv.ravel()
    # orden de aparición: mejor para la memoria de la tarjeta
    pr=np.full(len(V),len(inv)); np.minimum.at(pr,inv,np.arange(len(inv))); o=np.argsort(pr); r=np.empty(len(V),int); r[o]=np.arange(len(V)); V=V[o]; ix=r[inv]; T=ix.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    m=len(V); pq=np.zeros((m,4),'<u2'); pq[:,0]=V[:,0]; pq[:,1]=V[:,2]; pq[:,2]=65535-V[:,1]; nq=np.zeros((m,4),'i1'); nq[:,0]=V[:,3]; nq[:,1]=V[:,5]; nq[:,2]=-V[:,4]
    F=[pq.view('u1').reshape(m,8),nq.view('u1').reshape(m,4),V[:,6:8].astype('<u2').view('u1').reshape(m,4),V[:,8:12].astype('u1')]; t='<u2' if m<65536 else '<u4'; i=T.ravel().astype(t)
    b=b''.join(np.diff(np.ascontiguousarray(f),axis=0,prepend=np.zeros((1,f.shape[1]),'u1')).T.tobytes() for f in F)+np.diff(i,prepend=np.zeros(1,t)).astype(t).tobytes()
    return {'n':m,'i':len(i),'lo':[round(float(lo[0]),4),round(float(lo[2]),4),round(float(-hi[1]),4)],'e':[round(float(e[0]),4),round(float(e[2]),4),round(float(e[1]),4)]},b
def junta(dn,dg,sal):
    from PIL import Image
    O={};B=[];celda={};hoja=Image.new('RGBA',(LADO*512,LADO*512),(128,128,128,90)); FO={}; tot=0
    N={os.path.basename(f)[:-4]:np.load(f) for f in sorted(glob.glob(dn+'/*.npz'))}; N={k:N[k] for k in FICHA if k in N}
    for k in N: FO.update({h:d for h,d in imagenes(f"{dg}/{FICHA[k]['f']}.glb").items() if h not in FO})
    def pon(h):
        if h in celda: return celda[h]
        c=len(celda); assert c<LADO*LADO,'hoja llena'; d=FO[h]; im=Image.open(io.BytesIO(d['c'])).convert('RGB'); pl=re.search('plate',(d['n'] or '').lower()); im=placas() if pl else im
        im=retoca(h,im).resize((512,512),Image.LANCZOS); g=np.full((512,512),.10)
        if d['mr'] is not None and not pl: q=np.asarray(Image.open(io.BytesIO(d['mr'])).convert('RGB').resize((512,512)),float)/255; me,ro=q[...,2]*d['me'],q[...,1]*d['ro']; g=me*(1-.75*ro)+(1-me)*.16*(1-ro)
        elif re.search('light',(d['n'] or '').lower()): g=np.full((512,512),.22)
        A=Image.fromarray(np.clip(70+185*g,70,255).astype('u1')); im.putalpha(A); hoja.paste(im,(c%LADO*512,c//LADO*512)); celda[h]=c; return c
    for k,z in N.items():
        info=json.loads(str(z['info'])); fo=json.loads(str(z['fotos']))
        for n,nom in(('1',k+'_1'),('v',k+'_v'),('0',k+'_0'),('r1','rueda_'+k+'_1'),('r0','rueda_'+k+'_0')):
            P,NN,U,C,A,I,ao=[z[f'{n}_{x}'] for x in('P','N','U','C','A','I','ao')]
            if not len(P): continue
            V=np.empty_like(U); V[:]=(.5/LADO/8,.5/LADO/8)     # sin foto: rincón blanco reservado
            for i in np.unique(I):
                g=I==i
                if i<0: V[g]=((LADO-.03)/LADO,.03/LADO); continue
                c=pon(fo[i]); u=np.clip(U[g],.003,.997); V[g,:,0]=(c%LADO+u[...,0])/LADO; V[g,:,1]=1-(c//LADO+1-u[...,1])/LADO
            f=np.where(A==PINTURA,.3,.85)[:,None]; s=1-(1-ao)*f; T=np.array([.30,.32,.36]); col=C[:,None,:]*(T+(1-T)*s[...,None]); m,b=paquete(P,NN,V,col,A); O[nom]=m; B.append(b); tot+=m['i']//3
            if nom in(k+'_1',k+'_0'): m.update(info)
    hoja.paste((255,255,255,90),(LADO*512-32,LADO*512-32,LADO*512,LADO*512)); bf=io.BytesIO(); hoja.save(bf,'WEBP',quality=84,alpha_quality=80,method=5,exact=True); O['_atlas']='data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode(); O['_b']=base64.b64encode(zlib.compress(b''.join(B),9)).decode()
    s='/* Generado por tools/reales.py: no editar a mano. */\nwindow.CARROS3D='+json.dumps(O,separators=(',',':'))+';\n'; open(sal,'w').write(s); print(len(O)-2,'modelos',tot,'triángulos; fotos',len(celda),'hoja',round(len(bf.getvalue())/1e6,2),'MB; total',round(len(s)/1e6,2),'MB')
if __name__=='__main__':
    if sys.argv[1]=='carro': carro(*sys.argv[2:5])
    else: junta(*sys.argv[2:5])
