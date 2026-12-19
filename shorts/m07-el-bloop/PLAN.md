# El sonido bloop — plan de producción (42 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–8.3 s | «¿Sabías que, en 1997, unos micrófonos submarinos captaron un sonido tan fuerte que creyeron que venía de un monstruo?» |
| 8.3–14.4 s | «Se llamó 'Bloop'. Lo grabó la agencia de Estados Unidos NOAA, en el Pacífico.» |
| 14.4–17.6 s | «Se oyó en sensores separados por miles de kilómetros.» |
| 17.6–22.1 s | «Parecía el sonido de un animal gigante, mucho mayor que una ballena azul.» |
| 22.1–25.8 s | «Y mucha gente pensó en criaturas desconocidas del fondo del mar.» |
| 25.8–30.8 s | «Pero los científicos ya tenían una pista: el sonido tenía forma de grieta de hielo.» |
| 30.8–36.3 s | «En 2012, NOAA confirmó: el Bloop lo hizo un enorme iceberg al romperse.» |
| 36.3–41.9 s | «No era ningún monstruo. Pero sigue siendo uno de los sonidos más raros del mar.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m07_oceano` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m07_barco` | plano general que se abre | — | — |
| 3 | `m07_radar` | primer plano de detalle | — | texto «MILES DE KM» |
| 4 | `m07_oceano` | crash zoom | — | texto «¿MONSTRUO?» |
| 5 | `m07_oceano` | dolly in lento | — | — |
| 6 | `m07_radar` | giro de cámara | cientifica | — |
| 7 | `m07_hielo` | tracking lateral | — | texto «UN ICEBERG» |
| 8 | `m07_oceano` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL SONIDO BLOOP. Cierre: EL BLOOP / 1997.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m07_oceano`: deep dark ocean with sonar waves rippling, eerie blue light
- `m07_barco`: research ship at sea at night with antennas, calm waves
- `m07_radar`: sonar screen with a big glowing waveform, dark lab
- `m07_hielo`: giant glacier breaking into the sea, Antarctica, cold blue light

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- NOAA: What is the Bloop?
- NOAA PMEL Acoustics Program
