# Lista los shorts más vistos de canales y búsquedas leyendo las páginas públicas de YouTube
import sys,re,json,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'Mozilla/5.0','Accept-Language':'es-ES,es'}
def get(u,b=None):
    r=urllib.request.Request(u,data=json.dumps(b).encode() if b else None,headers={**H,**({'Content-Type':'application/json'} if b else {})})
    return urllib.request.urlopen(r,timeout=25).read().decode()
def walk(o):
    if isinstance(o,dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
def num(s):
    m=re.search(r'(\d[\d.,]*)\s*(mil(?:lones|lón)?|M|K)?\s*(?:de )?visualiz',s)
    if not m: return 0
    n=m[1]; u=m[2] or ''
    if not u: return float(re.sub(r'[.,]','',n))
    return float(n.replace('.','').replace(',','.'))*(1e6 if u.startswith('mill') or u=='M' else 1e3)
def shorts(o):
    R={}
    for d in walk(o):
        if 'shortsLockupViewModel' in d:
            x=d['shortsLockupViewModel']; a=x.get('accessibilityText',''); i=re.search(r'"videoId": "([\w-]{11})"',json.dumps(x))
            t=(x.get('overlayMetadata',{}).get('primaryText',{}) or {}).get('content') or a
            if i: R[i[1]]=(num(a),t)
    return R
def canal(c):
    h=get(f'https://www.youtube.com/{c}/shorts'); d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)[1])
    key=re.search(r'"INNERTUBE_API_KEY":"([^"]+)"',h)[1]; ver=re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"',h)[1]
    R=shorts(d); tok=None
    for x in walk(d):
        if 'chipViewModel' in x and x['chipViewModel'].get('text')=='Populares': tok=re.search(r'"token": "([^"]+)"',json.dumps(x))[1]
    n=0
    while tok and n<2:
        j=json.loads(get(f'https://www.youtube.com/youtubei/v1/browse?key={key}',{'context':{'client':{'clientName':'WEB','clientVersion':ver,'hl':'es','gl':'ES'}},'continuation':tok}))
        R.update(shorts(j)); n+=1; tok=None
        for x in walk(j):
            if 'continuationItemRenderer' in x: tok=re.search(r'"token": "([^"]+)"',json.dumps(x))[1]
    sub=re.search(r'"([\d.,]+\s*(?:M|K|mil)?\s*(?:de )?suscriptores)"',h)
    return c,(sub[1] if sub else '?'),sorted(((v,i,t) for i,(v,t) in R.items()),reverse=True)
def busca(q):
    h=get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q)); d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)[1])
    return q,'',sorted(((v,i,t) for i,(v,t) in shorts(d).items()),reverse=True)
def seguro(f,a):
    try: return f(a)
    except Exception as e: return a,repr(e)[:120],[]
if __name__=='__main__':
    A=sys.argv[1:]
    with ThreadPoolExecutor(6) as p: O=list(p.map(lambda a:seguro(canal if a.startswith('@') else busca,a),A))
    for c,s,L in O:
        print(f'\n## {urllib.parse.unquote(c)} | {s} | {len(L)}')
        for v,i,t in L[:14]: print(f'{v/1e6:7.2f}M {i} {t[:90]}')
