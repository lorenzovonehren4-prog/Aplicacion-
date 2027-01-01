# Hornea la luz con Cycles y exporta la casa para la web. Lo ejecuta casa.py (usa sus variables).
from mathutils.bvhtree import BVHTree
MUESTRAS, MAPA, KL = opc('--muestras', 256), opc('--mapa', 2048), 5.0
me.uv_layers.new(name='lm'); me.uv_layers.active = me.uv_layers['lm']; me.uv_layers['uv'].active_render = True
bpy.context.view_layer.objects.active = arq; arq.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=rad(40), island_margin=.0014, area_weight=0, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')

# ---------- qué cuartos se alcanzan a ver desde cada uno (para no dibujar lo demás) ----------
VV, FF, QQ, PASA = [], [], [], []
for o in PROPS+LUM+[arq]:
    b0 = len(VV); VV += [tuple(v.co) for v in o.data.vertices]; cl = [M[m['clave']] for m in o.data.materials]; a = o.data.attributes['q'].data if o is arq else None; qi = None if a else IDX[o.name.rsplit('-', 1)[0]]
    for p in o.data.polygons: FF.append([b0+i for i in p.vertices]); QQ.append(a[p.index].value if a else qi); d = cl[p.material_index]; PASA.append(bool(d.get('a') or d.get('vidrio') or d.get('doble')))
ARC = [s for s in P['suelos'] if 'arco' in s]; arbol_ = BVHTree.FromPolygons(VV, FF); r2 = np.random.default_rng(3); ve = {}
for c in C:
    if not c['ir']: continue
    s = {c['id']}; pa = c.get('partes', [c['caja']]); pa = pa[:1] if c.get('ext') else pa; z0 = c['z'][0]
    for i in range(opc('--rayos', 26000)):
        b_ = pa[int(r2.integers(len(pa)))]; m = .45; z_ = z0+r2.uniform(1.1, 1.75)
        if c['id'] == 'jardin' and i % 3 == 0: g_ = ARC[int(r2.integers(len(ARC)))]; cx_, cy_, r0_, r1_, a0_, a1_ = g_['arco']; t_ = r2.uniform(); an, rr = rad(a0_+(a1_-a0_)*t_), r2.uniform(r0_+.2, r1_-.2); p = Vector((cx_+math.cos(an)*rr, cy_+math.sin(an)*rr, g_['z']+(g_.get('z2', g_['z'])-g_['z'])*t_+r2.uniform(1.1, 1.75)))
        else: p = Vector((r2.uniform(b_[0]+m, b_[2]-m), r2.uniform(b_[1]+m, b_[3]-m), z_))
        d = Vector(r2.normal(size=3)*[1, 1, .45]).normalized()
        for _ in range(8):
            h = arbol_.ray_cast(p, d)
            if h[0] is None: break
            s.add(C[QQ[h[2]]]['id'])
            if not PASA[h[2]]: break
            p = h[0]+d*.004
    ve[c['id']] = sorted(s)
ve['patio'] = sorted(set(ve['balcon']) | {'patio'}); [ve.__setitem__(c['id'], sorted(set(ve['barra']) | {c['id']})) for c in C if c['id'] not in ve]; di('se ve desde', {k: len(v) for k, v in ve.items()}, 'barra:', ve['barra'])

cy.samples = MUESTRAS; b = esc.render.bake; b.use_pass_direct = b.use_pass_indirect = True; b.use_pass_color = False
bpy.ops.object.select_all(action='DESELECT'); b.target = 'VERTEX_COLORS'
GEM = []   # cada pieza se hornea en una copia invisible con las orillas metidas hacia adentro: así no salen bordes negros donde una pieza toca a otra
for o in PROPS:
    me_ = o.data.copy(); h = o.copy(); h.data = me_; col.objects.link(h); GEM.append(h); n_ = len(me_.vertices); co = np.empty(n_*3, np.float32); me_.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.empty(n_*3, np.float32); me_.vertices.foreach_get('normal', no); no = no.reshape(-1, 3); ac, cn = np.zeros((n_, 3)), np.zeros(n_)
    ori = np.zeros(n_, bool); lados = {}
    for p in me_.polygons:
        v = list(p.vertices); np.add.at(ac, v, np.array(p.center)); np.add.at(cn, v, 1)
        for a_, b_ in zip(v, v[1:]+v[:1]): k_ = (min(a_, b_), max(a_, b_)); lados[k_] = lados.get(k_, 0)+1
    for k_, c_ in lados.items():
        if c_ == 1: ori[list(k_)] = True   # sólo se mueven las orillas sueltas
    d = ac/np.maximum(cn, 1)[:, None]-co; d -= no*(d*no).sum(1)[:, None]; d[~ori] = 0; me_.vertices.foreach_set('co', (co+np.clip(d*.5, -.05, .05)+no*.002).astype(np.float32).ravel()); me_.update()
    for r_ in ('diffuse', 'glossy', 'transmission', 'volume_scatter', 'shadow'): setattr(h, 'visible_'+r_, False)
    h.select_set(True)
bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = GEM[0]; bpy.ops.object.bake(type='DIFFUSE')
for o, h in zip(PROPS, GEM): a = np.empty(len(o.data.vertices)*4, np.float32); h.data.color_attributes['luz'].data.foreach_get('color', a); o.data.color_attributes['luz'].data.foreach_set('color', a); bpy.data.objects.remove(h)
di('muebles horneados')
img = bpy.data.images.new('lm', MAPA, MAPA, float_buffer=True, alpha=True); img.generated_color = (0, 0, 0, 0)
for m in me.materials: i = m.node_tree.nodes.new('ShaderNodeTexImage'); i.image = img; u = m.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map = 'lm'; m.node_tree.links.new(u.outputs[0], i.inputs[0]); m.node_tree.nodes.active = i
bpy.ops.object.select_all(action='DESELECT'); arq.select_set(True); bpy.context.view_layer.objects.active = arq; b.target = 'IMAGE_TEXTURES'; b.margin = 5; b.margin_type = 'EXTEND'; cy.samples = opc('--muestrasMapa', MUESTRAS)
if '--reusa' in A: di('se reusa el mapa de luz')   # sirve si no cambiaron ni los muros ni las luces
else: bpy.ops.object.bake(type='DIFFUSE'); di('mapa de luz horneado'); np.save(OUT+'/lm.npy', np.array(img.pixels[:], np.float32).reshape(MAPA, MAPA, 4))

# ---------- exportar ----------
grupos = {}; srgb = lambda x: np.where(x <= .0031308, x*12.92, 1.055*np.maximum(x, 1e-9)**(1/2.4)-.055)
def lee(d, prop, n, k, t=np.float32): a = np.empty(n*k, t); d.foreach_get(prop, a); return a.reshape(-1, k) if k > 1 else a
def saca(o, luzv):
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); lt = me.loop_triangles; nv_, nl_ = len(me.vertices), len(me.loops); vi, li, mi_, pi = lee(lt, 'vertices', n, 3, np.int32).ravel(), lee(lt, 'loops', n, 3, np.int32).ravel(), lee(lt, 'material_index', n, 1, np.int32), lee(lt, 'polygon_index', n, 1, np.int32)
    co, nl, uv = lee(me.vertices, 'co', nv_, 3), lee(me.corner_normals, 'vector', nl_, 3), lee(me.uv_layers['uv'].data, 'uv', nl_, 2); t = me.color_attributes['tinte']; ti = lee(t.data, 'color', nl_ if t.domain == 'CORNER' else nv_, 4)[li if t.domain == 'CORNER' else vi, :3]
    L = lee(me.color_attributes['luz'].data, 'color', nv_, 4)[vi, :3] if luzv == 'v' else lee(me.uv_layers['lm'].data, 'uv', nl_, 2)[li] if luzv == 'm' else np.zeros((n*3, 1), np.float32)
    Q = lee(me.attributes['q'].data, 'value', len(me.polygons), 1, np.int32)[pi] if o is arq else np.full(n, IDX[o.name.rsplit('-', 1)[0]])
    for q in np.unique(Q):
        for m in np.unique(mi_[Q == q]): s = np.repeat((Q == q) & (mi_ == m), 3); grupos.setdefault((int(q), me.materials[m]['clave'], luzv), []).append((co[vi[s]], nl[li[s]], uv[li[s]], ti[s], L[s]))
saca(arq, 'm'); [saca(o, 'v') for o in PROPS]; [saca(o, '') for o in LUM]; blob, mall = bytearray(), []
def mete(a):
    while len(blob) % 4: blob.append(0)
    i = len(blob); blob.extend(a.tobytes()); return i
nt = nv = 0
for (q, m, l), L in sorted(grupos.items()):
    p, n, u, t, e = (np.concatenate([x[i] for x in L]) for i in range(5))
    p = p[:, [0, 2, 1]]*[1, 1, -1]; n = n[:, [0, 2, 1]]*[1, 1, -1]; lo = p.min(0); es = np.maximum(p.max(0)-lo, 1e-3); u = u-np.floor(u.min(0)); eu = max(float(u.max()), 1e-3)
    pq, nq, uq, tq = np.round((p-lo)/es*65535).astype(np.uint16), np.round(n*127).astype(np.int8), np.round(u/eu*65535).astype(np.uint16), np.round(np.clip(srgb(t), 0, 1)*255).astype(np.uint8)
    if not M[m].get('t') and not M[m].get('n'): uq[:] = 0
    eq = np.round(np.clip(e/KL, 0, 1)**(1/2.2)*255).astype(np.uint8) if l == 'v' else np.round(np.clip(e, 0, 1)*65535).astype(np.uint16) if l == 'm' else np.zeros((len(p), 1), np.uint8); fila = [pq, nq.astype(int)//3, uq, tq, eq.astype(int)//3 if l == 'v' else eq]
    _, pri, inv = np.unique(np.hstack([f.astype(np.int32) for f in fila]), axis=0, return_index=True, return_inverse=True); k = len(pri); ix = inv.ravel(); _, prim = np.unique(ix, return_index=True); ord_ = np.argsort(prim); orden = np.empty(k, int); orden[ord_] = np.arange(k); ix = orden[ix]; pri = pri[ord_]
    g = dict(q=C[q]['id'], m=m, l=l, n=k, i=len(ix), lo=[round(float(x), 4) for x in lo], es=[round(float(x), 5) for x in es], eu=round(eu, 5), g=int(k > 65535)); cuatro = lambda a, t: np.hstack([a[pri], np.zeros((k, 1), t)])
    g['p'] = mete(cuatro(pq, np.uint16)); g['nn'] = mete(cuatro(nq, np.int8))
    if uq.any(): g['u'] = mete(uq[pri])
    if tq.min() < 255: g['t'] = mete(cuatro(tq, np.uint8))
    if l: g['e'] = mete(cuatro(eq, np.uint8) if l == 'v' else eq[pri])
    g['x'] = mete(ix.astype(np.uint32 if g['g'] else np.uint16)); mall.append(g); nt += len(ix)//3; nv += k
co_ = zlib.compressobj(9, zlib.DEFLATED, -15); z = co_.compress(bytes(blob))+co_.flush(); open(OUT+'/casa.bin', 'wb').write(z)
mat, LIM = {}, dict(vitrinas=1792, periodicos=1500, licores=1400, frasco=1024, flecos=1024, duelas=1024, hojaPuerta=1200, muro=512)
for m in sorted({g['m'] for g in mall}):
    d = M[m]; r = {'r': round(d.get('r', .85), 2), **{s: d[s] for s in ('k', 'c', 'vidrio', 'doble', 'a', 'v', 'e2', 'b', 'foto') if s in d}}
    if 'e' in d: r['e'] = d.get('ev', d['e'])
    for s in ('t', 'n'):
        if not d.get(s): continue
        r[s] = nom = os.path.splitext(os.path.basename(d[s]))[0]; im = Image.open(d[s]); im = im.convert('RGBA' if d.get('a') and s == 't' else 'RGB'); lim = 900 if m.startswith('mascara') else LIM.get(nom, 512); g = max(im.size)
        if g > lim: im = im.resize([round(x*lim/g) for x in im.size], Image.LANCZOS)
        if im.mode == 'RGBA': a = np.array(im); fo = a[..., 3] < 24; a[fo, :3] = a[a[..., 3] > 200][:, :3].mean(0); im = Image.fromarray(a)
        im.save(f'{OUT}/t-{nom}.webp', quality=80 if s == 't' else 72, method=6, **(dict(exact=True) if im.mode == 'RGBA' else {}))
    mat[m] = r
json.dump(dict(mallas=mall, materiales=mat, halos=[[round(float(x), 2) for x in h] for h in HALOS], kl=KL, ve=ve), open(OUT+'/casa.json', 'w'), separators=(',', ':'))
di('exportado:', nt, 'triángulos', nv, 'vértices', len(z)//1024, 'KB', len(mall), 'mallas')
