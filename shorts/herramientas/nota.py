#!/usr/bin/env python3
"""Nota de arranque: qué % se quedaría a mirar, aprendido SOLO de los vídeos ya publicados en el canal.
  python3 herramientas/nota.py --aprende            # mide los publicados, ajusta y dice cuánto acierta con vídeos que no vio
  python3 herramientas/nota.py <ep> <ep>…           # nota de los que aún no se han subido
Mide los primeros 5 s (el feed decide ahí). Si «acierto» < 0,3 la nota no sirve para decidir."""
import sys,os,json,glob,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
MED='canal/medidas_arranque.json'; MOD='canal/modelo_arranque.json'; W,H,F=90,160,15
NOM=['luz primer cuadro','luz 0-1 s','color 0-1 s','contraste','detalle','movimiento 0-1 s','movimiento 1-5 s','cortes 0-5 s','primer corte','volumen 0-1 s','duración']
def mide(d):
    f=next((x for x in (f'{d}/{d}.mp4',*sorted(glob.glob(d+'/*.mp4'))) if os.path.exists(x)),None)
    if not f: return None
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1','-t','5','-i',f,'-vf',f'fps={F},scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3).astype(float)/255
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','1','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    g=v.mean(3); s=v.max(3)-v.min(3); df=np.abs(np.diff(g,axis=0)).mean((1,2)); u=F
    hist=np.array([np.histogram(x,16,(0,1))[0]/x.size for x in g]); ch=np.abs(np.diff(hist,axis=0)).sum(1); c=[i for i in range(len(df)) if df[i]>.07 and ch[i]>.25 and (i==0 or df[i]>1.8*df[i-1])]
    return [g[0].mean(),g[:u].mean(),s[:u].mean(),g[:u].std((1,2)).mean(),np.abs(np.diff(g[:u],axis=2)).mean(),df[:u].mean(),df[u:].mean(),len(c),(c[0]/F if c else 5),20*np.log10(np.sqrt((a**2).mean())+1e-5),dur]
def ajusta(X,y,l):
    m,s=X.mean(0),X.std(0)+1e-9; Z=(X-m)/s; w=np.linalg.solve(Z.T@Z+l*np.eye(Z.shape[1]),Z.T@(y-y.mean())); return m,s,w,y.mean()
pred=lambda M,X:((X-M[0])/M[1])@M[2]+M[3]
rang=lambda v:np.argsort(np.argsort(v)).astype(float)
rho=lambda a,b:float(np.corrcoef(rang(a),rang(b))[0,1])
def fuera(X,y,grupos,l):
    p=np.zeros(len(y))
    for g in set(grupos): t=np.array([q==g for q in grupos]); p[t]=pred(ajusta(X[~t],y[~t],l),X[t])
    return p
if __name__=='__main__':
    if '--aprende' in sys.argv:
        D=[x for x in json.load(open(sorted(glob.glob('canal/datos-*.json'),key=os.path.getmtime)[-1])) if os.path.isdir(x['carpeta']) and x['vistas']>=200]
        C=json.load(open(MED)) if os.path.exists(MED) else {}
        fal=[x['carpeta'] for x in D if x['carpeta'] not in C]
        with ThreadPoolExecutor(2) as P:
            for d,r in zip(fal,P.map(mide,fal)):
                if r: C[d]=[round(float(q),5) for q in r]
                json.dump(C,open(MED,'w'),indent=0)
        json.dump(C,open(MED,'w'),indent=0); D=[x for x in D if x['carpeta'] in C]
        X=np.array([C[x['carpeta']] for x in D]); y=np.array([x['se_quedan'] for x in D],float); ser=[x['carpeta'][0] for x in D]; nue=np.array([s in 'vwy' for s in ser])
        print(len(D),'vídeos;',nue.sum(),'del estilo nuevo')
        for l in (3,10,30,100):
            p=fuera(X,y,list(range(len(y))),l); q=fuera(X,y,ser,l)
            print(f'rigor {l:3}: acierto de orden {rho(p,y):.2f} · sólo entre antiguos {rho(p[~nue],y[~nue]):.2f} · sólo entre nuevos {rho(p[nue],y[nue]):.2f} · con series nunca vistas {rho(q,y):.2f} · error medio {np.abs(p-y).mean():.1f} (diciendo siempre la media: {np.abs(y-y.mean()).mean():.1f})')
        M=ajusta(X,y,30); p=fuera(X,y,list(range(len(y))),30); json.dump(dict(m=M[0].tolist(),s=M[1].tolist(),w=M[2].tolist(),b=M[3],acierto=min(rho(p[~nue],y[~nue]),rho(p[nue],y[nue]))),open(MOD,'w'))
        for n,w,r in sorted(zip(NOM,M[2],[rho(X[:,i],y) for i in range(X.shape[1])]),key=lambda t:-abs(t[2])): print(f'{n:20} relación {r:+.2f}  peso {w:+.2f}')
    else:
        m=json.load(open(MOD)); M=[np.array(m[k]) for k in 'msw']+[m['b']]
        R=[(float(pred(M,np.array([mide(d)]))[0]),d) for d in sys.argv[1:] if glob.glob(d+'/*.mp4')]
        for p,d in sorted(R,reverse=True): print(f'{p:5.1f} % se quedaría  {d}')
        if m['acierto']<.3: print('OJO: con vídeos parecidos entre sí el modelo casi no acierta; no decidir sólo con esto')
