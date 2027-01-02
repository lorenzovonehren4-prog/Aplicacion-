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

## Por qué no se publicó del 29-dic-2026 al 1-ene-2027 (y cómo evitarlo)

- A las 3:01 la sesión chocó con el **límite de uso de Claude**: el semanal el 29, 30 y 31, y el de 5 horas el 1 de enero. No fue YouTube. El 1-ene a las 10:17 el cupo compartido de subidas ya estaba agotado.
- **2-ene-2027, otra vez:** a las 3:01 y 3:36 el límite de 5 horas de Claude estaba agotado por trabajar en el motor hasta las 2:45 de Lima. A las 10:16 el cupo de YouTube ya no quedaba. **Desde las 22:00 de Lima no hacer nada pesado, aunque llegue un «continúa»:** explicárselo al dueño y dejar sólo las grabaciones en marcha.
- Se añadió un **segundo intento a las 3:36** de Lima (tarea programada aparte).
- **No trabajar fuerte entre las 22:00 y las 3:01 de Lima**, y guardar uso semanal para las subidas: van antes que investigar o mejorar.
- Subir **4 al día** aunque se publiquen 3: así se junta un colchón de días ya programados.
- **1-ene-2027, 17:25 de Lima:** el dueño pidió publicar ya; cupo de subidas agotado (429) y el de lectura también. Se le volvieron a mandar y28, y01 e y22 con sus textos para subirlos a mano. Sin cupo, las últimas subidas se ven en `https://www.youtube.com/feeds/videos.xml?channel_id=UCkJr7fTG3SLU5fni87KZfeg`.
- Si el cupo está agotado, el dueño puede subir a mano desde su teléfono. El 1-ene-2027 se le ofrecieron y28, y01 e y22: **mirar las últimas subidas del canal antes de subirlos**, por si ya lo hizo.

## Portadas (pedidas por el dueño el 27-dic-2026)

Cada vídeo terminado tiene `<episodio>/portada.jpg` en la rama. Ponerla justo después de subir y programar el vídeo:

```python
def portada(d,vid): return run_composio_tool('YOUTUBE_UPDATE_THUMBNAIL',{'videoId':vid,'thumbnailUrl':B+f'{d}/portada.jpg'})
```

- Primero las subidas; las portadas con el cupo que sobre. Si falla por cupo, apuntarlo aquí y ponerla al día siguiente.
- **El canal sigue SIN verificar (27-dic-2026, 9:58 de Lima):** da 403 «el canal no está verificado»; el dueño lo intentó en youtube.com/verify y YouTube no pudo enviarle el código. Lo reintentará el 28-dic o con otro número. El 28-dic, tras las 4 subidas, probar con UNA sola; si da «no verificado», parar y esperar a que él avise; si entra, poner todas las pendientes y mirar que `snippet.thumbnails` haya cambiado (no se sabe aún si los Shorts la aceptan). Si vuelve a salir «no verificado», decírselo.
- **Límite de subidas del canal** (distinto del cupo compartido): el 27-dic-2026 entraron 4 y la quinta dio «You have reached your daily video upload limit… wait 24 hours». Contar con 4 al día.
- Si un vídeo nuevo no tiene portada: añadir su escena a `herramientas/portadas.json` y `node herramientas/portada.mjs <episodio>`.
- **Pendientes de portada** (ya subidos): y23-sismo-dragones `_3773ces5Pw`, y16-dengue-balde `Z3su2yAoHNw`, y21-dodge `eu9m7zRoFLg`, y18-corte-luz `8B9IvdcW6H8`, y17-dengue-fiebre `PWOqu0NLLDw`, y26-aceite-mar `zzUGS278Uuw`, y20-huaico `HICgymIXvPo`, y27-rizo `Nkah0FBQu5Q`, y30-sal `Wv-sb6poIRY`, y19-luz-equilibrio `0iW6lVTLVWM`.

## Intercalar (1-ene-2027)

Los `y` retienen mejor que los `v` (ver LABORATORIO, «La caída del segundo 4»). No gastar todos los `y` seguidos: desde el 5-ene-2027, cada día 1 `y` y 2 entre `v` y `w`, hasta que haya más `y`.

## Orden de los v (experimento del arranque, ver LABORATORIO.md)

Después de los y, alternando con y sin portada en movimiento: v43 v12 v11 v14 v13 v16 v15 v18 v17 v20 v19 v23 v22 v25 v24 v27 v26 v30 v28 v32 v31 v35 v34 v39 v36 v44 v46 v47. No cambiar el orden ni ponerles más cambios a unos que a otros.

## Pregunta en la descripción

Si el episodio está en `canal/preguntas.json`, su vídeo no hace pregunta al final: ponla en la descripción, justo después del gancho (parámetro `nota` de `subir`).

## Ajustes del canal (el dueño mandó el 27-dic-2026 un reel de lindenchasteen, «5 YouTube settings»)

El 28-dic, después de subidas y portadas y sólo si sobra cupo: leer `GET /channels?part=brandingSettings,status&mine=true` y, si falta algo, `PUT /channels` devolviendo TODO el `brandingSettings` leído (lo que no se manda se borra) con:
- `country`: PE (el país real del dueño; no poner Estados Unidos, como sale en el reel).
- `keywords`: historia, curiosidades históricas, historia universal, historia del Perú, shorts de historia (efecto pequeño).
- `status.selfDeclaredMadeForKids`: false (en cada vídeo ya se pone al subirlo).
Volver a leer para confirmarlo. No se pueden cambiar por la API: doblaje automático, mejoras de calidad y clips; los cambia el dueño en YouTube Studio.
