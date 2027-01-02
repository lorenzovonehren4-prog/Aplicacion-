# Taller de modelos en Blender (bpy): piezas, sombra horneada en los vértices y empaquetado en pocos bits.
# Ejes de Blender: x derecha, y adelante, z arriba. Al exportar pasan a los de three.js (x, z, -y).
import bpy, bmesh, math, random, base64, json
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
# Códigos de material (canal alfa del color): los lee el sombreador del juego
LISO,HOJA,METAL,VIDRIO,VENTANA,STOP,NEON,PINTURA=0,40,80,120,160,180,200,240
BLANCO=(.5/8,1-7.5/8)
FILAS=16                                            # filas de la hoja de texturas; las coordenadas se escriben como si fueran 8 y se encogen al empaquetar
def hoja(u): return (u[0],1-(1-u[1])*8/FILAS)
def hx(c):
    c=c.lstrip('#'); return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))
def serio(c):
    """Baja los tonos pastel y morados del primer diseño a colores de calle; rojos, amarillos y verdes oscuros se respetan."""
    import colorsys
    h,s,v=colorsys.rgb_to_hsv(*c)
    if .66<h<.97 and s<.75: s*=.10 if v>.5 else .08; h=.08                # morados y rosas: gris cálido
    elif .40<h<=.66: s*=.45 if v>.45 else .7                              # celestes y turquesas
    elif .17<h<=.40: s*=.75
    elif s<.5: s*=.55                                                     # cremas
    else: s*=.84
    if v>.8 and s<.35: v*=.86
    return colorsys.hsv_to_rgb(h,s,v)
def celda(c,r,w=1,h=1,m=.004): return (c/8+m,1-(r+h)/8+m,(c+w)/8-m,1-r/8-m)      # u0,v0,u1,v1
class M:
    """Malla en construcción: caras con color, código y uv por esquina."""
    def __init__(s): s.F=[]                       # (puntos, color, código, uvs, ángulo suave o 0, ao)
    def f(s,p,col,code=LISO,uv=None,sm=0,ao=1):
        c=col if isinstance(col,tuple) else hx(col)
        if code not in(NEON,STOP) and (uv is None or min(c)<.97): c=serio(c)
        s.F.append(([Vector(q) for q in p],c,code,uv or [BLANCO]*len(p),sm,ao))
    def quad(s,a,b,c,d,col='#ffffff',code=LISO,cel=None,sm=0,ao=1,rep=None):       # a,b abajo; c,d arriba (antihorario visto de frente)
        uv=None
        if cel: u0,v0,u1,v1=cel; uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
        s.f([a,b,c,d],col,code,uv,sm,ao)
    def box(s,x0,y0,z0,x1,y1,z1,col='#ffffff',code=LISO,skip='',cel=None,top=None):
        P=lambda i,j,k:(x1 if i else x0,y1 if j else y0,z1 if k else z0)
        Q={'-y':[(0,0,0),(1,0,0),(1,0,1),(0,0,1)],'+x':[(1,0,0),(1,1,0),(1,1,1),(1,0,1)],'+y':[(1,1,0),(0,1,0),(0,1,1),(1,1,1)],'-x':[(0,1,0),(0,0,0),(0,0,1),(0,1,1)],'+z':[(0,0,1),(1,0,1),(1,1,1),(0,1,1)],'-z':[(0,1,0),(1,1,0),(1,0,0),(0,0,0)]}
        for k,q in Q.items():
            if k in skip.split(): continue
            c=top if (k=='+z' and top) else col; s.quad(*[P(*a) for a in q],c,code,cel)
    def cyl(s,c,r,h,n=12,col='#ffffff',code=LISO,r2=None,axis='z',cap=True,sm=50,cel=None,base=True):
        r2=r if r2 is None else r2; c=Vector(c)
        ax={'z':(Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))),'x':(Vector((0,1,0)),Vector((0,0,1)),Vector((1,0,0))),'y':(Vector((0,0,1)),Vector((1,0,0)),Vector((0,1,0)))}[axis]
        pt=lambda a,rr,k:c+ax[0]*math.cos(a)*rr+ax[1]*math.sin(a)*rr+ax[2]*k
        A=[i/n*math.tau for i in range(n+1)]
        for i in range(n):
            uv=cel and (cel[0]+(cel[2]-cel[0])*i/n,cel[1],cel[0]+(cel[2]-cel[0])*(i+1)/n,cel[3])
            if r2>1e-4: s.quad(pt(A[i],r,0),pt(A[i+1],r,0),pt(A[i+1],r2,h),pt(A[i],r2,h),col,code,uv,sm)
            else: s.f([pt(A[i],r,0),pt(A[i+1],r,0),pt(0,0,h)],col,code,None,sm)
        if cap and r2>1e-4: s.f([pt(a,r2,h) for a in A[:-1]],col,code)
        if cap and base: s.f([pt(a,r,0) for a in reversed(A[:-1])],col,code)
    def esfera(s,c,r,n=10,m=6,col='#ffffff',code=LISO,z0=-1,z1=1,esc=(1,1,1),sm=80):
        c=Vector(c); a0=math.asin(z0); a1=math.asin(z1)
        P=lambda i,j:c+Vector((math.cos(a0+(a1-a0)*j/m)*math.cos(i/n*math.tau)*r*esc[0],math.cos(a0+(a1-a0)*j/m)*math.sin(i/n*math.tau)*r*esc[1],math.sin(a0+(a1-a0)*j/m)*r*esc[2]))
        for j in range(m):
            for i in range(n):
                q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]
                if j==0 and z0<=-1: q=[q[0],q[2],q[3]]
                elif j==m-1 and z1>=1: q=q[:3]
                s.f(q,col,code,None,sm)
    def viga(s,a,b,w,col,code=LISO,n=4,w2=None,ao=1):
        a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); w2=w2 or w
        R=lambda p,i,ww:p+(u*math.cos((i+.5)/n*math.tau)+v*math.sin((i+.5)/n*math.tau))*ww*.707
        for i in range(n): s.quad(R(a,i,w),R(a,i+1,w),R(b,i+1,w2),R(b,i,w2),col,code,None,60 if n>4 else 0,ao)
    def tubo(s,pts,r,col,code=LISO,n=6,ao=1):
        for a,b in zip(pts,pts[1:]): s.viga(a,b,r*1.414,col,code,n,ao=ao)
    def add(s,o,mat=None,col=None):
        for p,c,k,uv,sm,ao in o.F:
            q=[mat@v for v in p] if mat else [v.copy() for v in p]
            if mat and mat.determinant()<0: q=q[::-1]; uv=uv[::-1]
            s.F.append((q,c,k,uv,sm,ao))
        return s
    def espejo(s):                                # refleja en x lo que ya hay
        o=M(); o.F=list(s.F); s.add(o,Matrix.Scale(-1,4,(1,0,0)))
    def malla(s,verts,faces,mats,sm=45):          # mats: por cara (color, código)
        for f,m in zip(faces,mats): s.f([verts[i] for i in f],m[0],m[1],None,sm)
    def bvh(s):
        V=[];P=[]
        for p,*_ in s.F: P.append(list(range(len(V),len(V)+len(p)))); V+=p
        return BVHTree.FromPolygons(V,P)

CORTEZA=(.25/8,1-7.5/8)                             # punto de la hoja que el sombreador cambia por corteza de foto
def corteza(m):
    m.F=[(p,c,k,[CORTEZA]*len(p) if k==LISO and uv[0]==BLANCO else uv,sm,ao) for p,c,k,uv,sm,ao in m.F]; return m
def T(x=0,y=0,z=0,rz=0,sc=1): return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(sc,4)
def evaluar(ob):
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg); me=e.to_mesh()
    V=[v.co.copy() for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]; K=[p.material_index for p in me.polygons]; e.to_mesh_clear(); return V,F,K
def objeto(V,F,K=None,name='o'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    for i in range(8): me.materials.append(None)
    if K:
        for p,k in zip(me.polygons,K): p.material_index=k
    return ob
def limpiar():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
def subdividir(V,F,K,lev,cortes=(),pliegues=None):
    """Superficie de subdivisión + cortes booleanos (cada corte es otro objeto)."""
    ob=objeto(V,F,K)
    if lev: m=ob.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=lev
    for c in cortes: b=ob.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=c; b.solver='EXACT'
    return evaluar(ob)

# ---------- cierre: triángulos, normales, sombra horneada, paquete ----------
def _hemis(n):
    r=random.Random(3); out=[]
    for i in range(n):
        u=(i+.5)/n; a=i*2.399963; s=math.sqrt(u); out.append((s*math.cos(a),s*math.sin(a),math.sqrt(1-u)))
    return out
def cerrar(m,ao_d=3.,rayos=40,suelo=True,fuerza=.75,tinte=(.30,.32,.36),mete=.05):
    tri=[]                                         # (p0,p1,p2),(uv),col,code,sm,ao,nf
    for p,c,k,uv,sm,ao in m.F:
        n=Vector((0,0,0))
        for i in range(len(p)): n+=p[i].cross(p[(i+1)%len(p)])
        if n.length<1e-10: continue
        nf=n.normalized(); ar=n.length/2
        for i in range(1,len(p)-1): tri.append(((p[0],p[i],p[i+1]),(uv[0],uv[i],uv[i+1]),c,k,sm,ao,nf,ar))
    key=lambda v:(round(v.x,3),round(v.y,3),round(v.z,3)); adj={}
    for t in tri:
        if t[4] and not isinstance(t[4],Vector):
            for v in t[0]: adj.setdefault(key(v),[]).append((t[6],t[7],t[4]))
    V=[];P=[]
    for t in tri: P.append((len(V),len(V)+1,len(V)+2)); V+=t[0]
    if suelo:
        zm=min(v.z for v in V); g=max(max(abs(v.x),abs(v.y)) for v in V)*1.5+2; b=len(V); V+=[Vector((-g,-g,zm-.01)),Vector((g,-g,zm-.01)),Vector((g,g,zm-.01)),Vector((-g,g,zm-.01))]; P+=[(b,b+1,b+2),(b,b+2,b+3)]
    bv=BVHTree.FromPolygons(V,P); H=_hemis(rayos); cache={}; verts={}; out=[]; idx=[]
    for t in tri:
        cen=(t[0][0]+t[0][1]+t[0][2])/3
        for v,uv in zip(t[0],t[1]):
            kv=key(v); n=t[6]
            if isinstance(t[4],Vector): n=(v-t[4]).normalized()
            elif t[4]:
                n=Vector((0,0,0)); ca=math.cos(math.radians(t[4]))
                for nn,ar,_ in adj[kv]:
                    if nn.dot(t[6])>ca: n+=nn*ar
                n=n.normalized() if n.length>1e-9 else t[6]
            nq=(round(n.x*16),round(n.y*16),round(n.z*16)); a=1.
            if t[5] and rayos:
                ck=(kv,nq); a=cache.get(ck)
                if a is None:
                    dc=(cen-v).length; o=v+(cen-v)*max(.04,min(.3,mete/max(dc,1e-4)))+n*.012; u=n.orthogonal().normalized(); w=n.cross(u); occ=0
                    for h in H:
                        r=bv.ray_cast(o,u*h[0]+w*h[1]+n*h[2],ao_d)
                        if r[0] is not None: occ+=1-.6*(r[3]/ao_d)
                    a=1-occ/len(H); cache[ck]=a
            a=1-(1-a)*fuerza*t[5]; c=[t[2][i]*(tinte[i]+(1-tinte[i])*a) for i in range(3)]
            q=(kv,nq,(round(uv[0],4),round(uv[1],4)),tuple(round(x*255) for x in c),t[3]); i=verts.get(q)
            if i is None: i=verts[q]=len(out); out.append((v,n,uv,c,t[3]))
            idx.append(i)
    return out,idx
def paquete(nombre,out,idx):
    """Cuantización: posición en 16 bits, normal en 8, uv en 16, color en 8."""
    P=np.array([(v.x,v.z,-v.y) for v,*_ in out],float); N=np.array([(n.x,n.z,-n.y) for _,n,*_ in out],float); UV=np.array([hoja(u) for _,_,u,_,_ in out]); C=np.array([list(c)+[k/255] for *_,c,k in out])
    lo,hi=P.min(0),P.max(0); e=np.maximum(hi-lo,1e-5)
    pq=np.zeros((len(P),4),'<u2'); pq[:,:3]=np.round((P-lo)/e*65535); nq=np.zeros((len(P),4),'i1'); nq[:,:3]=np.round(N*127)
    buf=pq.tobytes()+nq.tobytes()+np.round(np.clip(UV,0,1)*65535).astype('<u2').tobytes()+np.round(np.clip(C,0,1)*255).astype('u1').tobytes()
    ix=np.array(idx,'<u2' if len(P)<65536 else '<u4'); buf+=ix.tobytes()
    return {'n':len(P),'i':len(idx),'lo':[round(float(x),4) for x in lo],'e':[round(float(x),4) for x in e],'b':base64.b64encode(buf).decode()}

def foto(mallas,ruta,cam,mira,lente=45,res=(900,560),atlas=None,sol=(40,0,35),mundo='#f3b6cf'):
    """Vista previa con Cycles para revisar los modelos."""
    limpiar(); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='Standard'
    mt=bpy.data.materials.new('v'); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.45
    at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='c'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; nt.links.new(at.outputs[0],mx.inputs['A'])
    if atlas: im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(atlas); nt.links.new(im.outputs[0],mx.inputs['B']); nt.links.new(im.outputs[1],b.inputs['Alpha'])
    else: mx.inputs['B'].default_value=(1,1,1,1)
    nt.links.new([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Base Color'])
    lin=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    for (out,idx),mat in mallas:
        me=bpy.data.meshes.new('m'); me.from_pydata([tuple(v) for v,*_ in out],[],[idx[i:i+3] for i in range(0,len(idx),3)]); me.materials.append(mt)
        uvl=me.uv_layers.new(); cl=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
        li=[l.vertex_index for l in me.loops]; me.uv_layers[0].data.foreach_set('uv',[a for i in li for a in hoja(out[i][2])]); me.color_attributes['c'].data.foreach_set('color',[a for i in li for a in [lin(x) for x in out[i][3]]+[1]])
        me.update(); me.attributes.new('custom_normal','FLOAT_VECTOR','POINT').data.foreach_set('vector',[a for _,n,*_ in out for a in n]); ob=bpy.data.objects.new('m',me); ob.matrix_world=mat; sc.collection.objects.link(ob)
    me=bpy.data.meshes.new('g'); me.from_pydata([(-400,-400,-.02),(400,-400,-.02),(400,400,-.02),(-400,400,-.02)],[],[(0,1,2,3)]); gm=bpy.data.materials.new('g'); gm.use_nodes=True; gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.18,.13,.2,1); gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.3; me.materials.append(gm); sc.collection.objects.link(bpy.data.objects.new('g',me))
    w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*[lin(x) for x in hx(mundo)],1); w.node_tree.nodes['Background'].inputs[1].default_value=.9; sc.world=w
    l=bpy.data.lights.new('s','SUN'); l.energy=3; l.color=(1,.86,.72); l.angle=.1; lo=bpy.data.objects.new('s',l); lo.rotation_euler=[math.radians(a) for a in sol]; sc.collection.objects.link(lo)
    c=bpy.data.cameras.new('c'); c.lens=lente; c.clip_end=3000; co=bpy.data.objects.new('c',c); co.location=cam; co.rotation_euler=(Vector(mira)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(co); sc.camera=co
    sc.render.filepath=ruta; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True); limpiar()
