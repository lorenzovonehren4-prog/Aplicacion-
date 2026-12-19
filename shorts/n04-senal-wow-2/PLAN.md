# La señal wow — plan de producción (30 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.0 s | «¿Sabías que un astrónomo escribió 'Wow' en un papel, tras captar una posible señal del espacio?» |
| 5.0–10.5 s | «Fue el 15 de agosto de 1977, con el radiotelescopio Big Ear, en Estados Unidos.» |
| 10.5–13.4 s | «La señal era 30 veces más fuerte que el ruido del fondo.» |
| 13.4–17.2 s | «Duró 72 segundos, el máximo que podía observar el telescopio.» |
| 17.2–21.0 s | «Jerry Ehman rodeó los datos con un bolígrafo rojo y escribió: 'Wow!'.» |
| 21.0–23.0 s | «Venía de la constelación de Sagitario.» |
| 23.0–26.1 s | «Nunca se volvió a detectar, a pesar de muchos intentos.» |
| 26.1–29.8 s | «¿Fue una señal alienígena? Hoy, nadie lo sabe.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n04_sala` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n04_telescopio` | plano general que se abre | — | texto «15 AGO. 1977» |
| 3 | `n04_sala` | primer plano de detalle | — | — |
| 4 | `n04_telescopio` | crash zoom | — | texto «72 SEG.» |
| 5 | `n04_boli` | dolly in lento | — | texto «WOW!» |
| 6 | `n04_cielo` | tracking lateral | — | — |
| 7 | `n04_cielo` | giro de cámara | cientifico | — |
| 8 | `n04_cielo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA SEÑAL WOW. Cierre: LA SEÑAL / WOW.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n04_telescopio`: giant radio telescope field in Ohio at night with stars, big dish, purple sky
- `n04_sala`: 1970s observatory room with printed computer paper full of numbers and letters
- `n04_cielo`: night sky with Sagittarius constellation and Milky Way, bright stars
- `n04_boli`: hand circling a code on printed paper with a red pen, close up

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Big Ear Radio Observatory: Wow! signal
- Britannica: Wow! signal
