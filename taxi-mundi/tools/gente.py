# Gente de verdad: saca del glb de la multitud 12 personas caminando (12 cuadros), de pie, sentadas y manejando, y escribe src/gente.js.
# Uso: python -I gente.py <multitud.glb> <salida.js> [vista.jpg]     (modelo "Just People" de miguelangelo2k, CC BY 4.0)
import bpy,sys,math,io,re,zlib,base64,json,numpy as np
from PIL import Image
f,sal=sys.argv[1:3]; QUIEN=['Mnnlich000','Mnnlich003','Mnnlich004','Mnnlich005','Mnnlich006','Mnnlich007','Mnnlich010','Weiblich000','Weiblich001','Weiblich002','Weiblich006','Weiblich008']; NF=12; K=NF+3
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); sc=bpy.context.scene; lim=lambda s:s.encode('ascii','ignore').decode().replace(' ','')
AR=next(o for o in bpy.data.objects if o.type=='ARMATURE'); BN={lim(b.name):b for b in AR.pose.bones}
MA={}
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.polygons)==2717: MA[lim(o.data.materials[0].name).split('_')[1].replace('Skin','')]=o
def hueso(p,n): return next(b for k,b in BN.items() if re.match(p+n+r'(_\d+)?$',k))
def bajo(b): return {b.name}|{c.name for c in b.children_recursive}
M0=MA[QUIEN[0]].data; uv=np.array([d.uv[:] for d in M0.uv_layers[0].data]); L0=np.array([l.vertex_index for l in M0.loops]); P0=np.array([v.co[:] for v in M0.vertices])
_,sold=np.unique(np.round(P0/np.ptp(P0,0).max()*4000).astype(int),axis=0,return_inverse=True); sold=sold.ravel()[L0]           # puntos soldados
_,pri,idx=np.unique(np.column_stack([sold,np.round(uv*4096).astype(int)]),axis=0,return_index=True,return_inverse=True); idx=idx.ravel(); tri=idx.reshape(-1,3); V=len(pri); print('vértices',V,'triángulos',len(tri))
# orden amigable: los vértices en el orden en que se usan
orden=np.full(V,-1); c=0
for i in tri.ravel():
    if orden[i]<0: orden[i]=c; c+=1
inv=np.argsort(orden); tri=orden[tri]; pri=pri[inv]; sol=sold[pri]; UV=uv[pri]
def rot(ax,a): x,y,z=ax; c,s=math.cos(a),math.sin(a); C=1-c; return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def normales(P):
    F=np.cross(P[tri[:,1]]-P[tri[:,0]],P[tri[:,2]]-P[tri[:,0]]); N=np.zeros((sol.max()+1,3))
    for k in range(3): np.add.at(N,sol[tri[:,k]],F)
    N=N[sol]; return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
OUT=np.zeros((len(QUIEN)*K,V,4),'u2'); LO=np.array([-1.1,-.15,-1.1]); E=np.array([2.2,2.35,2.2]); ver=[]; HZ=['LThigh','RThigh','LCalf','RCalf','LUpperArm','RUpperArm','LForeArm','RForeArm','Becken','Kopf']
for q,p in enumerate(QUIEN):
    o=MA[p]; l=np.array([x.vertex_index for x in o.data.loops])[pri]; B={n:hueso(p,n) for n in HZ}; gn={g.index:g.name for g in o.vertex_groups}; W={}
    for n in HZ:
        s=bajo(B[n]); w=np.zeros(len(o.data.vertices)); t=np.zeros(len(w))
        for v in o.data.vertices:
            for g in v.groups:
                t[v.index]+=g.weight
                if gn[g.group] in s: w[v.index]+=g.weight
        W[n]=(w/np.maximum(t,1e-6))[l]
    PP=[];JJ=[]
    for k in range(NF):
        x=20+22*k/NF; sc.frame_set(int(x),subframe=x-int(x)); dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',a); m=np.array(e.matrix_world); a=a.reshape(-1,3)@m[:3,:3].T+m[:3,3]; e.to_mesh_clear(); mw=AR.matrix_world; PP.append(a[l]); JJ.append({n:np.array(mw@B[n].head) for n in HZ})
    PP=np.array(PP); der=np.mean([j['RThigh']-j['LThigh'] for j in JJ],0); der[2]=0; der/=np.linalg.norm(der); ade=np.cross([0,0,1],der); R=np.array([der,[0,0,1],-ade]); esc=1.70/3.42      # x derecha, y arriba, -z adelante
    for k in range(NF): c=JJ[k]['Becken'].copy(); c[2]=0; PP[k]=(PP[k]-c)@R.T*esc; JJ[k]={n:R@(v-c)*esc for n,v in JJ[k].items()}
    PP[:,:,1]-=np.sort(PP[:,:,1].reshape(-1))[40]
    med=[abs(JJ[k]['LCalf'][2]-JJ[k]['RCalf'][2]) for k in range(NF)]; k0=int(np.argmin(med[:NF//2])); k1=(k0+NF//2)%NF; pie=(PP[k0]+PP[k1])/2; J={n:(JJ[k0][n]+JJ[k1][n])/2 for n in HZ}
    def gira(P,J,n,ax,a,hijos=()):
        r=rot(ax,a); c=J[n]; w=W[n][:,None]; P=P+w*((P-c)@r.T-(P-c)); return P,{k:(r@(v-c)+c if k in hijos else v) for k,v in J.items()}
    def sienta(vol):
        P,j=pie.copy(),dict(J)
        for s,g in(('L',-1),('R',1)):
            P,j=gira(P,j,s+'Calf',(1,0,0),math.radians(-58 if vol else -72)); P,j=gira(P,j,s+'Thigh',(1,0,0),math.radians(80),(s+'Calf',)); P,j=gira(P,j,s+'Thigh',(0,1,0),math.radians(-6*g),(s+'Calf',))
            P,j=gira(P,j,s+'ForeArm',(1,0,0),math.radians(46 if vol else 62)); P,j=gira(P,j,s+'UpperArm',(1,0,0),math.radians(44 if vol else 16),(s+'ForeArm',)); P,j=gira(P,j,s+'UpperArm',(0,1,0),math.radians((7 if vol else 14)*g),(s+'ForeArm',))
        t=rot((1,0,0),math.radians(-9)); c=j['Becken']; P=(P-c)@t.T; return P           # origen: la cadera
    filas=[*PP,pie,sienta(0)+[0,1,0],sienta(1)+[0,1,0]]
    for k,P in enumerate(filas):
        N=normales(P); n=N/np.abs(N).sum(1,keepdims=True); oct_=np.where(n[:,1:2]<0,(1-np.abs(n[:,[2,0]]))*np.where(n[:,[0,2]]>=0,1,-1),n[:,[0,2]]); oc=np.clip(np.round((oct_*.5+.5)*255),0,255).astype(int)
        OUT[q*K+k,:,:3]=np.clip(np.round((P-LO)/E*65535),0,65535); OUT[q*K+k,:,3]=oc[:,0]*256+oc[:,1]
    print(p,'alto',round(float(np.ptp(pie[:,1])),2),'sentado',[round(float(x),2) for x in np.ptp(filas[-1],axis=0)],'paso',round(max(med),2)); ver.append((filas,))
H=Image.new('RGB',(1024,768))
for q,p in enumerate(QUIEN):
    im=next(x.image for x in MA[p].data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'); a=np.array(im.pixels[:]).reshape(im.size[1],im.size[0],-1)[::-1,:,:3]; g=a.mean(2,keepdims=True); m=(np.ptp(a,axis=2,keepdims=True)>.45)&(a[...,:1]<a[...,1:].max(2,keepdims=True)*1.3); a=np.where(m,g+(a-g)*.55,a); H.paste(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((256,256)),(q%4*256,q//4*256))
b=io.BytesIO(); H.save(b,'WEBP',quality=84,method=6)
o16=np.concatenate([OUT.reshape(len(QUIEN),K,V,4)[:,:1],np.diff(OUT.reshape(len(QUIEN),K,V,4).astype('i4'),axis=1)],1).astype('u2').transpose(3,0,1,2).copy()
by=o16.view('u1').reshape(-1,2).T.tobytes()+np.diff(tri.ravel(),prepend=0).astype('<i2').tobytes()+np.round(UV*65535).clip(0,65535).astype('<u2').T.tobytes()
G=dict(V=V,T=len(tri),P=len(QUIEN),K=K,lo=LO.tolist(),e=E.tolist(),b=base64.b64encode(zlib.compress(by,9)).decode(),im='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
s='/* Generado por tools/gente.py: no editar a mano. */\nwindow.GENTE='+json.dumps(G,separators=(',',':'))+';\n'; open(sal,'w').write(s); print(round(len(s)/1e6,2),'MB')
if len(sys.argv)>3: np.savez(sys.argv[3],tri=tri,UV=UV,P=np.array([v[0] for v in ver]),H=np.array(H))
