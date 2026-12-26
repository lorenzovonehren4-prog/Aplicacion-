# Cambia escenas de fichas ya escritas sin tocar el texto: python3 herramientas/cambia.py cambios.json
# cambios: { "ep": { "3": {"set":"campo:dia","cam":"cara,lado","obj":"…","gente":"…","big":"…","ex":"…"} } }
import sys,json,ast,glob,os,re
R=os.path.dirname(__file__)+'/fichas3d/'; K=['t','set','cam','obj','gente','big','ex']
C=json.load(open(sys.argv[1])); hechos=set()
for f in sorted(glob.glob(R+'*.py')):
    L=open(f).read().split('\n'); ep=None; n=0; toca=False
    for i,l in enumerate(L):
        m=re.match(r"EP\('([^']+)'",l)
        if m: ep,n=m[1],0; continue
        if ep and re.match(r'\s?\("',l):
            k=str(n); n+=1
            if k in C.get(ep,{}):
                x=list(ast.literal_eval(l.strip().rstrip(','))); x+=['']*(7-len(x))
                for a,b in C[ep][k].items(): x[K.index(a)]=b
                if not x[6]: x=x[:6]
                L[i]='("'+x[0]+'",'+','.join("'"+z+"'" for z in x[1:])+'),'; toca=True; hechos.add((ep,k))
    if toca: open(f,'w').write('\n'.join(L)); print(os.path.basename(f))
falta={(e,k) for e in C for k in C[e]}-hechos; print(len(hechos),'escenas', 'FALTAN' if falta else '', falta or '')
