# El ojo del sahara — plan de producción (27 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.3 s | «¿Sabías que, desde el espacio, hay un enorme ojo en medio del desierto del Sahara?» |
| 4.3–6.8 s | «Se llama Estructura de Richat y está en Mauritania.» |
| 6.8–10.4 s | «Mide unos 40 kilómetros de ancho, y parece una diana gigante.» |
| 10.4–13.5 s | «Los primeros astronautas lo usaron como punto de referencia.» |
| 13.5–16.2 s | «Por su forma, internet dice que es la Atlántida.» |
| 16.2–19.6 s | «Pero los geólogos lo estudiaron: no hay ruinas ni restos de ciudad.» |
| 19.6–23.1 s | «Es una cúpula de rocas que subió, y que la erosión fue desgastando.» |
| 23.1–27.5 s | «Tiene cientos de millones de años. Mucho antes de cualquier ciudad.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m10_espacio` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m10_mapa` | plano general que se abre | — | — |
| 3 | `m10_espacio` | primer plano de detalle | — | texto «40 KM» |
| 4 | `m10_espacio` | dolly in lento | — | — |
| 5 | `m10_desierto` | crash zoom | — | texto «¿ATLÁNTIDA?» |
| 6 | `m10_roca` | giro de cámara | cientifico | — |
| 7 | `m10_roca` | tracking lateral | — | — |
| 8 | `m10_espacio` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL OJO DEL SAHARA. Cierre: EL OJO / DEL SAHARA.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m10_espacio`: view from orbit of a huge circular rock structure in the Sahara desert, concentric rings
- `m10_desierto`: sunbaked Saharan desert with dunes and rocky circular ridges, hot light
- `m10_roca`: close-up of layered eroded rocks in a desert, orange and brown
- `m10_mapa`: old map of Africa with a highlighted circle, parchment

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- NASA Earth Observatory: Richat Structure
- Britannica: Richat Structure
