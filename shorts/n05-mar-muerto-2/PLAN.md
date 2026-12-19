# El lago imposible — plan de producción (30 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.2 s | «¿Sabías que existe un lago donde es imposible hundirse, aunque quieras?» |
| 4.2–8.0 s | «Es el Mar Muerto, entre Israel, Jordania y Palestina.» |
| 8.0–12.1 s | «Su orilla está a unos 430 metros bajo el nivel del mar.» |
| 12.1–14.6 s | «Es el punto de tierra más bajo del planeta.» |
| 14.6–18.1 s | «Y su agua tiene casi diez veces más sal que el mar normal.» |
| 18.1–22.6 s | «Con tanta sal, el agua es más densa y empuja a las personas hacia arriba.» |
| 22.6–26.7 s | «Pero por eso casi no vive nada dentro. De ahí su nombre.» |
| 26.7–29.7 s | «Y hoy se encoge cerca de un metro cada año.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n05_flota` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n05_lago` | plano general que se abre | — | — |
| 3 | `n05_lago` | primer plano de detalle | — | texto «-430 M» |
| 4 | `n05_lago` | dolly in lento | — | — |
| 5 | `n05_sal` | crash zoom | — | texto «10 VECES MÁS SAL» |
| 6 | `n05_flota` | tracking lateral | — | — |
| 7 | `n05_sal` | giro de cámara | — | — |
| 8 | `n05_seco` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL LAGO IMPOSIBLE. Cierre: EL MAR / MUERTO.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n05_lago`: Dead Sea at sunrise with salt crystals on the shore, turquoise water, hills
- `n05_flota`: person floating easily on the Dead Sea reading a newspaper, bright sun
- `n05_sal`: close-up of white salt crystals on rocks at a lake, harsh sun
- `n05_seco`: dry cracked shore of a shrinking lake with old jetty, desert hills

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Britannica: Dead Sea
- Naciones Unidas / EcoPeace: Dead Sea decline
