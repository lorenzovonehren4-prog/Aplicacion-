#!/usr/bin/env python3
"""Mide cómo está editado un vídeo: cortes, plano más largo, primer corte, tramos quietos y silencios.
  python3 herramientas/mide_estilo.py <vídeo.mp4|episodio>… [--json salida.json]
Sirve para los nuestros y para cualquier referencia que esté en disco. Mira a 10 fotogramas por segundo y 90 px de ancho."""
import sys,os,json,subprocess,re
import numpy as np
from concurrent.futures import ThreadPoolExecutor
FPS=10; W,H=90,160
def mide(p):
    f=p if p.endswith('.mp4') else f'{p.rstrip("/")}/{os.path.basename(p.rstrip("/"))}.mp4'
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f,'-vf',f'fps={FPS},scale={W}:{H}:flags=area,format=rgb24','-f','rawvideo','-'],capture_output=True)
    if r.returncode: return dict(v=f,error=r.stderr.decode()[-120:])
    a=np.frombuffer(r.stdout,np.uint8).reshape(-1,H,W,3).astype(np.int16); n=len(a); d=n/FPS
    z=a[:,int(H*.2):int(H*.7)]                       # sin rótulo ni subtítulo: sólo la escena
    m=np.abs(np.diff(z,axis=0)).mean((1,2,3))        # movimiento entre fotogramas
    hs=np.stack([np.histogramdd(x.reshape(-1,3),bins=(6,6,6),range=[(0,256)]*3)[0].ravel() for x in z]); hs/=hs.sum(1,keepdims=True)
    h=np.abs(np.diff(hs,axis=0)).sum(1)/2             # cambio de colores
    c=[i for i in range(len(m)) if (h[i]>.42 or (h[i]>.25 and m[i]>22)) and h[i]==h[max(0,i-3):i+4].max()]
    t=[0]+[(i+1)/FPS for i in c]+[d]; P=np.diff(t); q=[]; k=0
    lento=m<1.1                                       # imagen casi congelada
    while k<len(lento):
        if lento[k]:
            j=k
            while j<len(lento) and lento[j]: j+=1
            if j-k>=FPS*1.2: q.append((round(k/FPS,1),round(j/FPS,1)))
            k=j
        else: k+=1
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','silencedetect=-34dB:d=0.45','-f','null','-'],capture_output=True,text=True).stderr
    i=int(np.argmax(P))
    return dict(v=os.path.basename(f)[:-4],dur=round(d,1),planos=len(P),medio=round(d/len(P),2),largo=round(float(P[i]),1),largo_en=round(t[i],1),primer=round(t[1],1) if len(t)>2 else None,mov=round(float(np.median(m)),1),quieto=q,sil=len(re.findall('silence_start',e)),cortes=t[1:-1])
if __name__=='__main__':
    A=sys.argv[1:]; J=None
    if '--json' in A: k=A.index('--json'); J=A[k+1]; A=A[:k]+A[k+2:]
    with ThreadPoolExecutor(max(1,min(4,os.cpu_count() or 1))) as ex: R=list(ex.map(mide,A))
    print(f"{'vídeo':24} dur planos  s/plano  más largo (en)  1.er corte  mov  quieto")
    for r in R:
        if 'error' in r: print(r['v'],'ERROR',r['error']); continue
        print(f"{r['v'][:24]:24} {r['dur']:4} {r['planos']:4}   {r['medio']:5}   {r['largo']:5} ({r['largo_en']})   {str(r['primer']):>5}   {r['mov']:5}  {r['quieto'] or ''}")
    if J: json.dump(R,open(J,'w'),ensure_ascii=False)
