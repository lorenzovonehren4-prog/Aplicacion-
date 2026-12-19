# La torre condenada — plan de producción (36 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.3 s | «¿Sabías que la Torre Eiffel se construyó para ser derribada a los 20 años?» |
| 4.3–9.0 s | «Se levantó en 1889 para la Exposición Universal de París.» |
| 9.0–12.9 s | «Muchos artistas la odiaban, y firmaron una carta de protesta.» |
| 12.9–18.6 s | «Su permiso era solo de veinte años. En 1909 podían desmontarla.» |
| 18.6–21.4 s | «Gustave Eiffel buscó una salvación en la ciencia.» |
| 21.4–25.6 s | «Hizo experimentos de meteorología, y la ofreció como antena de radio.» |
| 25.6–31.5 s | «Los militares recibieron mensajes a cientos de kilómetros. Ya era demasiado útil.» |
| 31.5–35.6 s | «Y así, una antena salvó al monumento más famoso de París.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n07_torre` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n07_torre` | plano general que se abre | — | texto «1889» |
| 3 | `n07_protesta` | tracking lateral | artista; parisino | — |
| 4 | `n07_torre` | crash zoom | — | texto «20 AÑOS» |
| 5 | `n07_lab` | la cámara pasa por detrás del personaje | ingeniero | — |
| 6 | `n07_radio` | dolly in lento | — | — |
| 7 | `n07_radio` | giro de cámara | — | — |
| 8 | `n07_torre` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA TORRE CONDENADA. Cierre: LA TORRE / EIFFEL.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n07_torre`: Eiffel Tower under construction in 1889 Paris, iron lattice, blue sky
- `n07_protesta`: Parisian artists in 1880s clothes protesting with a letter in a street, grey
- `n07_lab`: 1900s scientist laboratory at the top of an iron tower with instruments
- `n07_radio`: early radio antenna on top of the Eiffel Tower with sparks, dramatic sky

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Torre Eiffel (sitio oficial): historia
- Britannica: Eiffel Tower
