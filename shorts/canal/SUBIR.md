# Subir a YouTube (workbench «rush» de Composio)
- **El cupo es compartido**: la conexión usa el proyecto de Google de Composio (8.000 subidas al día entre toda su gente, comprobado el 25-dic-2026). Se renueva a las 08:00Z (3:00 de Lima) y se agota pronto. Subir a las 3:01. Subidas y resto de llamadas tienen cupos distintos: si uno falla, probar el otro una vez.
- Un proyecto de Google propio daría cupo propio, pero Composio Connect podría no admitirlo (hay un borrador de su documentación que dice que siempre usa el suyo). No pedírselo al dueño sin confirmarlo antes.
- **No guardar en `/mnt/files`**: el 25-dic-2026 daba error de escritura. Usar `/home/user/vid`.
- Rutas de `proxy_execute` SIN `/youtube/v3`: `/videos`, `/playlistItems`.

```python
import requests,json,os
os.makedirs('/home/user/vid',exist_ok=True)
B='https://raw.githubusercontent.com/lorenzovonehren4-prog/Aplicacion-/claude/hopeful-lamport-uz29r3/shorts/'
def subir(d,nota='',hashtags='#historia #shorts',tags=('historia','shorts')):
    m=requests.get(B+f'{d}/meta.json',timeout=30).json(); v=requests.get(B+f'{d}/{d}.mp4',timeout=90)
    assert v.status_code==200 and len(v.content)>5e6
    p=f'/home/user/vid/{d}.mp4'
    with open(p,'wb') as f: f.write(v.content)
    desc='\n\n'.join(x for x in [m['gancho'],nota,'Fuentes:\n'+'\n'.join('· '+f for f in m['fuentes']),'Recreación animada.',hashtags] if x)
    u,e=upload_local_file(p)
    if e: return None,e
    u=u.get('data',u)
    return run_composio_tool('YOUTUBE_MULTIPART_UPLOAD_VIDEO',{'title':m['titulo'],'description':desc,'categoryId':'27','privacyStatus':'private','tags':list(tags),'videoFile':{'name':d+'.mp4','mimetype':'video/mp4','s3key':u['s3key']}})
def estado(vid,publicar=None):   # publicar='2026-12-26T15:00:00Z' programa; None lo hace público ya
    s={'embeddable':True,'publicStatsViewable':True,'license':'youtube','selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}
    s.update({'privacyStatus':'private','publishAt':publicar} if publicar else {'privacyStatus':'public'})
    return proxy_execute('PUT','/videos','youtube',query_params={'part':'status'},body={'id':vid,'status':s})
```
