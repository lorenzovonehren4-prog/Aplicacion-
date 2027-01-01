#!/usr/bin/env python3
"""Espectador exigente: Gemini (gratis) ve los 4 primeros segundos y dice si se queda o pasa. Idea de las skills «virality predictor».
  python3 herramientas/juez.py <ep|vídeo.mp4>…       nota 0-100 y qué falla
  python3 herramientas/juez.py --prueba              lo pasa por los publicados y compara con la gente real que se quedó
La clave se lee de /root/.config/watch/.env; no se escribe aquí."""
import sys,os,json,glob,base64,subprocess,time,urllib.request,urllib.error,numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
MOD=os.environ.get('MODELO_J','gemini-3.8-flash').split(','); G='canal/juez.json'
P='''Eres una persona de 25 a 44 años de Latinoamérica deslizando Shorts muy rápido, cansada y sin paciencia. Ves los fotogramas de los 4 primeros segundos de un short (uno cada medio segundo, de izquierda a derecha) y oyes su sonido. De cada 100 personas como tú, ¿cuántas se quedan y cuántas pasan al siguiente? En un canal normal se quedan entre 25 y 65. Usa todo ese rango y sé duro: casi todos los shorts se pasan.
Fíjate en: si en el primer fotograma se entiende qué pasa; si hay algo raro, peligro o una pregunta que necesitas resolver; si la primera frase engancha; si la imagen es clara y grande; si parece barato o repetido.
Responde sólo JSON: {"se_quedan": número, "entiendo_en": segundo en que entiendes de qué va (número), "curiosidad": 0-10, "imagen": 0-10, "frase": 0-10, "falla": "lo que más te haría pasar, en 12 palabras", "arreglo": "un cambio concreto del primer segundo, en 15 palabras"}'''
def fich(d): return d if d.endswith('.mp4') else next((x for x in (f'{d}/{d}.mp4',*sorted(glob.glob(d+'/*.mp4'))) if os.path.exists(x)),None)
def juzga(d):
    f=fich(d); R=lambda a:subprocess.run(['ffmpeg','-v','error','-threads','2',*a],capture_output=True).stdout
    im=R(['-t','4.5','-i',f,'-vf','fps=2,scale=216:-1,tile=9x1','-frames:v','1','-f','image2','-c:v','mjpeg','-q:v','4','-']); au=R(['-t','4','-i',f,'-vn','-ac','1','-b:a','48k','-f','mp3','-'])
    k=[l.split('=',1)[1].strip() for l in open('/root/.config/watch/.env') if l.startswith('GEMINI_API_KEY=')][0]; b=lambda m,x:{'inlineData':{'mimeType':m,'data':base64.b64encode(x).decode()}}
    c=json.dumps({'contents':[{'parts':[b('image/jpeg',im),b('audio/mp3',au),{'text':P}]}],'generationConfig':{'temperature':0,'responseMimeType':'application/json'}}).encode(); e=''
    for m in MOD:
        for n in range(3):
            try:
                r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',c,{'x-goog-api-key':k,'Content-Type':'application/json'})
                j=json.loads(json.loads(urllib.request.urlopen(r,timeout=60).read())['candidates'][0]['content']['parts'][-1]['text']); j=j[0] if isinstance(j,list) else j; return {**j,'modelo':m}
            except urllib.error.HTTPError as x:
                e=f'{x.code} '+x.read().decode()[:160].replace('\n',' ')
                if x.code!=503 and (x.code!=429 or n): break
                time.sleep(20 if x.code==429 else 5)
            except Exception as x: e=repr(x)[:160]
    return {'error':e}
rang=lambda v:np.array([(np.sum(v<x)+np.sum(v<=x))/2 for x in v])
rho=lambda a,b:float(np.corrcoef(rang(np.array(a,float)),rang(np.array(b,float)))[0,1])
if __name__=='__main__':
    if '--prueba' in sys.argv:
        D=[x for x in json.load(open(sorted(glob.glob('canal/datos-*.json'),key=os.path.getmtime)[-1])) if os.path.isdir(x['carpeta']) and x['vistas']>=200]; C=json.load(open(G)) if os.path.exists(G) else {}; mal=0
        for x in sorted(D,key=lambda x:(x['carpeta'][0] not in 'vwy',x['carpeta'])):
            d=x['carpeta']
            if d in C: continue
            j=juzga(d)
            if 'error' in j: print(d,j['error']); mal+=1
            else: C[d]=j; json.dump(C,open(G,'w'),ensure_ascii=False,indent=0)
            if mal>3: break
            time.sleep(3)
        D=[x for x in D if x['carpeta'] in C]
        for n,q in (('todos',D),('estilo nuevo',[x for x in D if x['carpeta'][0] in 'vwy']),('antiguos',[x for x in D if x['carpeta'][0] not in 'vwy'])):
            if len(q)>4: print(n,len(q),{k:round(rho([float(C[x['carpeta']].get(k,0)) for x in q],[x['se_quedan'] for x in q]),2) for k in ('se_quedan','entiendo_en','curiosidad','imagen','frase')})
    else:
        for d in sys.argv[1:]: print(d,json.dumps(juzga(d),ensure_ascii=False))
