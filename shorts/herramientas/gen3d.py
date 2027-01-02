# Genera carpetas de episodios 3D (motor/auto3d.js). Uso desde shorts/: python3 herramientas/gen3d.py herramientas/fichas3d/<tanda>.py
# Ficha: EP(id, titulo, sub, titulo_youtube, fuentes, [ (texto, 'set:luz', 'cam1,cam2', objetos, personajes, rótulo, extras), ... ])
#   objetos:    'nombre x z [escala] [@altura] [>dx,dy,dz]; ...'
#   personajes: 'tipo x z [giro en grados] [cara] [gesto]; ...'      extras: 'shake'
import json,os,sys,re
SH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
CARAS={'normal','alarma','duda','alivio','sorpresa','enojo','burla','risa','triste','miedo'}
# lee 'MAPA=lon,lat,Nombre>lon,lat,Nombre*France,Italy' (países que se pintan, con su nombre en inglés de motor/mundo.js)
def mapa(ex):
    m=re.search(r'MAPA=(.*)',ex)
    if not m: return None
    p,_,c=m[1].partition('*'); L=[x.split(',') for x in p.split('>')]
    return {'puntos':[[float(a[0]),float(a[1]),a[2].strip() if len(a)>2 else ''] for a in L],'paises':[x.strip() for x in c.split(',') if x.strip()]}
# caras según lo que se narra, para las fichas escritas antes de tener las nuevas: (palabras, cara de la ficha, cara nueva)
MATIZ=[(r'\b(se burl|burla|se r[ií]e\b|se ríen\b|se rio\b|se rió\b|se rieron\b|se reían?\b|ríen\b|risa|carcajad)','alivio','risa'),(r'\b(furios|enfad|enoj|indign|insult|amenaz)','alarma','enojo'),(r'\b(miedo|terror|pánico|aterr(?!iz)|horror)','alarma','miedo'),(r'\b(llor|triste|muri[óe]|muere|mueren|entierr)','duda','triste')]
def matiza(texto,gg):
    for rx,de,a in MATIZ:
        if re.search(rx,texto.lower()):
            for x in gg:
                if x[4]==de: x[4]=a
    return gg
LISTA=[]; NS={}
ERAS={'antigua':'v01 v02 v03 v10 v11 v26 v28 v41','medieval':'v07 v12','japon':'v21','moderna':'v04 v06 v13 v20 v25 v34 v36 v42 v45 v47','xix':'v08 v15 v22 v24 v31 v32 v35 v38 v39 v40 v43 v44 v46'}
ALEGRES='v03 v05 v16 v17 v22 v27 v32 v34 v35 v38 v39 v40 v45 v48 v50'.split()
def era(d):
    n=d[:3]
    if n in NS.get('ERA',{}): return NS['ERA'][n]
    return next((k for k,v in ERAS.items() if n in v.split()),'xx')
def EP(d,titulo,sub,yt,fuentes,esc): LISTA.append((d,titulo,sub,yt,fuentes,esc))
def objs(s):
    r=[]
    for it in filter(None,(x.strip() for x in s.split(';'))):
        a=it.split(); n,x,z=a[0],float(a[1]),float(a[2]); e=1; y=0; mv=None
        for t in a[3:]:
            if t[0]=='@': y=float(t[1:])
            elif t[0]=='>': mv=[float(v) for v in t[1:].split(',')]
            else: e=float(t)
        r.append([n,x,y,z,e,mv])
    return r
def gente(s):
    r=[]
    for it in filter(None,(x.strip() for x in s.split(';'))):
        a=it.split(); n,x,z=a[0],float(a[1]),float(a[2]); ry=0; cara='normal'; g=''; y=0; mv=None; via=None
        for t in a[3:]:
            if re.fullmatch(r'-?\d+',t): ry=int(t)
            elif t[0]=='@': y=float(t[1:])
            elif t[0]=='>': mv=[float(v) for v in t[1:].split(',')]
            elif t[0]=='#': via=t[1:]
            elif t in CARAS: cara=t
            else: g=t
        r.append([n,x,z,round(ry*3.14159/180,3),cara,g]+([y,mv,via] if y or mv or via else []))
    return r
# prueba del 27-dic-2026 (LABORATORIO): éstos empiezan sin el rótulo grande de título; el resto, con él
SINTITULO=set('w18 w20 w22 w24 w26 w28 w30 w33 w34 w37 w38 w41 w42 w45 w46 w49 w50 w52 w54 w56 w58 w60'.split())
STOP=set('el la los las un una unos unas de del que en y a se su sus por con al lo le les no si más pero como cuando este esta ese esa son fue era ser ha han hay muy ya o e ni desde hasta sobre entre sin para porque donde quien cual sabías'.split())
def generar(path):
    NS['EP']=EP; exec(open(path).read(),NS); ALEGRES.extend(NS.get('ALEGRE','').split())
    for d,titulo,sub,yt,fuentes,esc in LISTA:
        if d.split('-')[0] in NS.get('VUELTA','').split(): esc=list(esc); u,z=esc[-1],esc[0]; esc[-1]=(u[0],z[1],z[2],z[3],z[4],u[5])   # el final repite la imagen del principio
        D=os.path.join(SH,d); os.makedirs(D,exist_ok=True)
        guion=[{'id':f's{i}','t':x[0],'gap':.25 if i in(0,len(esc)-1) else .2} for i,x in enumerate(esc)]
        guion[-1]['gap']=.12
        # dirección de audio escrita en la ficha: VOCES={'y21':'MMPN…'} (una letra por frase), PAUSAS={'y21':{4:.7}} (segundos tras esa frase, 0 = la primera), SONIDOS={'y21':{4:[('cerilla','llama')]}} (palabra de la frase, muestra de motor/muestras)
        k=d.split('-')[0]; VO=NS.get('VOCES',{}).get(k,''); PA=NS.get('PAUSAS',{}).get(k,{}); SO=NS.get('SONIDOS',{}).get(k)
        if VO and len(VO)!=len(esc): sys.exit(f'VOCES {k}: {len(VO)} letras para {len(esc)} frases')
        for i,g in enumerate(guion):
            if VO: g['v']=VO[i]
            if i in PA: g['pausa']=PA[i]
            if SO is not None: g['son']=[list(z) for z in SO.get(i,[])]
        try:
            old={o['id']:o for o in json.load(open(D+'/guion.json'))}
            for g in guion:
                if g['id'] in old and old[g['id']]['t']==g['t'] and 'dur' in old[g['id']]: g.update(dur=old[g['id']]['dur'], gap=old[g['id']].get('gap', g['gap']), **{k:old[g['id']][k] for k in ('voz','pal') if k in old[g['id']]})
        except Exception: pass
        for g in guion:
            if 'pausa' in g and 'pal' not in g: g['gap']=g['pausa']
        json.dump(guion,open(D+'/guion.json','w'),ensure_ascii=False,indent=1)
        hot=[]; escenas=[]
        for i,x in enumerate(esc):
            texto,sl,cam,ob,ge,big=x[:6]; ex=x[6] if len(x)>6 else ''
            st,luz=sl.split(':'); c=cam.split(',')
            escenas.append({'set':st,'luz':luz,'cam':[c[0],c[-1]],'obj':objs(ob),'gente':matiza(texto,gente(ge)),'big':big,'shake':'shake' in ex,**({'mapa':mapa(ex)} if mapa(ex) else {})})
            for w in re.findall(r'\w+',(big or '').split('~')[0].replace('<br>',' ')):
                if w.lower() not in STOP and len(w)>2: hot.append(w.lower())
            pal=[w for w in re.findall(r'\w+',texto.lower()) if w not in STOP and len(w)>4]
            hot+= sorted(pal,key=len,reverse=True)[:2]
        ep={**({'vuelta':1} if d.split('-')[0] in NS.get('VUELTA','').split() else {}),**({'estilo':'tinta'} if not re.match(r'v(0\d|10)-',d) else {}),**({'barrido':1} if d[0] in 'vw' and not re.match(r'v(0\d|10)-',d) else {}),**({'modo':'ingenio'} if d[:3] in NS.get('INGENIO','').split() else {}),**({} if os.path.exists(D+'/voz/.sola') and '"aire"' not in open(D+'/ep.js').read() else {'aire':1}),**({'contador':NS['CONTADOR'][d.split('-')[0]]} if d.split('-')[0] in NS.get('CONTADOR',{}) else {}),'era':era(d),'titulo':titulo,'sintitulo':d.split('-')[0] in SINTITULO,'sub':sub,'hot':'|'.join(sorted(set(hot))),**({'ab':[z.strip() for z in esc[-1][6][3:].split('|')]} if len(esc[-1])>6 and esc[-1][6].startswith('AB=') else {}),'escenas':escenas}
        AR=json.load(open(SH+'/herramientas/arranques.json')).get(d)   # primera escena rehecha a mano (lo imposible ya en marcha); `prim` = objeto del primer plano
        if AR: ep['escenas'][0].update(AR)
        open(D+'/ep.js','w').write('window.EP='+json.dumps(ep,ensure_ascii=False)+';\n')
        open(D+'/escena.html','w').write('<!doctype html><html lang="es"><head><meta charset="utf-8"></head><body>'+''.join(f'<script src="{s}"></script>' for s in ['../motor/three.min.js','../motor/tres.js','../motor/mundo.js','../motor/mascota.js','../motor/materiales.js','../motor/mate.js','../motor/cine.js','../motor/plano.js','../motor/objetos.js','../motor/cuartos.js','../motor/lugares.js','../motor/cortes.js','../motor/animales.js','../motor/historia.js','../motor/tinta.js','../motor/atmosfera.js','../motor/paisaje.js','ep.js',*([f'../herramientas/props/{d}.js'] if os.path.exists(os.path.join(SH,'herramientas/props',d+'.js')) else []),*(['abre.js','../motor/portada.js'] if os.path.exists(D+'/abre.js') else []),'../motor/auto3d.js'])+'</body></html>')
        n=len(esc)
        cues=[['T:s0','riser',.5],[f'T:s{n-1}','bell',.4,{'f':196}],[f'E:s{n-1}','boom',.6]]+[[f'T:s{i}','whoosh',.25] for i in range(1,n)]
        for i,x in enumerate(esc):
            if len(x)>6 and 'shake' in x[6]: cues.append([f'T:s{i}','boom',.7])
        cues.append([f'T:s{n//2}','sting',.5]); cues.append([f'T:s{n-3}','heartbeat',.45])
        AMB=[]
        for i,x in enumerate(esc):   # ambiente sonoro según el decorado
            st,luz=x[1].split(':'); hasta=f'T:s{i+1}' if i+1<n else 'END'; T0=f'T:s{i}' if i else 0
            if 'fuego' in x[3]: AMB.append([T0,hasta,'fire',{'gain':1.1}])
            if luz=='tormenta' and st not in('interior','bunker','cueva'): AMB.append([T0,hasta,'storm',{'gain':1.0}])
            k={'mar':'sea','playa':'sea','hielo':'wind','nieve':'wind','antartida':'wind','montana':'wind','desierto':'wind','ciudad':'crowd','calle_nueva':'city','interior':'room','luna':'room','espacio':'room','cueva':'room'}.get(st)
            if k: AMB.append([T0,hasta,k,{'gain':.9}])
            if 'camina' in x[4] or 'corre' in x[4]: AMB.append([T0,hasta,'march',{'gain':.5}])
            for o,f,vv in (('explosion','cannon',.8),('canon','cannon',.55),('cohete','rocket',.6),('ola','cannon',.6),('nube','thunder',.5),('reloj','bell',.4)):
                if o in x[3]: cues.append([f'T:s{i}',f,vv]); break
        key=['re','mi','la','sol','do'][sum(map(ord,d))%5]
        json.dump({'duck':.72,'bed':.75,'reverb':.2,'plan':AMB+[[0,'END','pad',{'chord':[.5,.63,.75] if d[:3] in ALEGRES else [.5,.6,.9],'key':key}],['T:s1',f'T:s{n//2}','ostinato',{'bpm':100,'amp':.045,'key':key}],[f'T:s{n//2}',f'T:s{n-1}','drums',{'bpm':116,'pat':'BtbtBtbb'}],[f'T:s{n//2}','END','drone',{'gain':.3}]],'cues':cues},open(D+'/pista.json','w'))
        json.dump({'titulo':yt,'fuentes':fuentes,'gancho':esc[0][0]},open(D+'/meta.json','w'),ensure_ascii=False,indent=1)
    return [x[0] for x in LISTA]
if __name__=='__main__': print(' '.join(generar(sys.argv[1])))
