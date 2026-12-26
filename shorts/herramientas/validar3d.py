import sys,re,os
sys.path.insert(0,os.path.dirname(__file__))
from gen3d import objs,gente
src='\n'.join(open(os.path.join(os.path.dirname(__file__),'..','motor',m)).read() for m in ('auto3d.js','objetos.js','animales.js','historia.js'))
for f in sys.argv[1:]:
    L=[]; exec(open(f).read(),{'EP':lambda *a:L.append(a)}); bad=set()
    base=src
    for a in L:
        pp=os.path.join(os.path.dirname(__file__),'props',a[0]+'.js'); src=base+(open(pp).read() if os.path.exists(pp) else '')
        for x in a[5]:
            st=x[1].split(':')[0]
            if not re.search(r'^\s+'+st+r'\(g[^)]*\)\{',src,re.M): bad.add('set '+st)
            for o in objs(x[3]):
                if not re.search(r'(^|[\s,{])'+o[0]+r'(\(|:|,| \})',src,re.M): bad.add('obj '+o[0])
            for g in gente(x[4]):
                if not re.search(r'[\s{]'+g[0]+r':\{',src): bad.add('pers '+g[0])
    src=base
    print(os.path.basename(f),len(L),bad or 'ok')
