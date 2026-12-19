# El ejército fantasma — plan de producción (32 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.1 s | «¿Sabías que, antes del Día D, los aliados engañaron a Hitler con un ejército de tanques inflables?» |
| 5.1–8.1 s | «Se llamó Operación Fortitude, y era un plan de engaño.» |
| 8.1–11.4 s | «En Inglaterra pusieron tanques y camiones hechos de goma y madera.» |
| 11.4–15.2 s | «Los llamaron 'First US Army Group', un ejército que no existía.» |
| 15.2–18.9 s | «Y fingieron radiomensajes falsos, para que los alemanes los escucharan.» |
| 18.9–22.7 s | «Los alemanes creyeron que el ataque llegaría a Calais, y no a Normandía.» |
| 22.7–26.5 s | «Cuando llegaron los aliados a Normandía, Hitler aún esperaba otro ataque.» |
| 26.5–31.7 s | «Y retuvo tropas valiosas lejos de la playa. Un engaño que salvó muchas vidas.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n08_campo` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n08_mapa` | plano general que se abre | — | — |
| 3 | `n08_campo` | primer plano de detalle | — | texto «INFLABLES» |
| 4 | `n08_mapa` | giro de cámara | aliado | texto «NO EXISTÍA» |
| 5 | `n08_radio` | tracking lateral | aliado | — |
| 6 | `n08_mapa` | crash zoom | — | texto «CALAIS» |
| 7 | `n08_playa` | dolly in lento | — | — |
| 8 | `n08_playa` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL EJÉRCITO FANTASMA. Cierre: OPERACIÓN / FORTITUDE.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n08_campo`: English field in 1944 with rows of inflatable tanks and trucks, cloudy, overhead
- `n08_radio`: 1940s radio operator in a hut with headphones and a big transmitter, dim light
- `n08_playa`: D-Day Normandy coast at dawn with landing boats, grey sea
- `n08_mapa`: 1944 war room table with a map of the English Channel and arrows

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Archivos Nacionales del Reino Unido: Operation Fortitude
- Britannica: Operation Fortitude
