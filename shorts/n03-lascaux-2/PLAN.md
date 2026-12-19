# La cueva del perro — plan de producción (39 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–6.7 s | «¿Sabías que cuatro adolescentes descubrieron por casualidad una cueva con pinturas de 17.000 años?» |
| 6.7–12.8 s | «Fue en 1940, en Francia. Perseguían a un perro que cayó por un agujero.» |
| 12.8–17.1 s | «Bajaron con una linterna y vieron toros y caballos pintados en las paredes.» |
| 17.1–22.6 s | «Los toros llegan a medir cinco metros. Y los pintaron con pigmentos naturales.» |
| 22.6–27.4 s | «Miles de personas la visitaron. Su aliento trajo moho y manchas.» |
| 27.4–32.3 s | «En 1963 la cerraron para siempre, para proteger las pinturas.» |
| 32.3–36.2 s | «Y hoy puedes visitar una réplica exacta, construida al lado.» |
| 36.2–39.1 s | «Así sobrevivió el arte más viejo de Francia.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n03_cueva` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n03_campo` | plano general que se abre | — | texto «1940» |
| 3 | `n03_nino` | la cámara pasa por detrás del personaje | estudiante; estudiante | — |
| 4 | `n03_cueva` | primer plano de detalle | — | texto «5 METROS» |
| 5 | `n03_cueva` | crash zoom | — | texto «MOHO» |
| 6 | `n03_campo` | dolly in lento | — | — |
| 7 | `n03_replica` | giro de cámara | — | — |
| 8 | `n03_cueva` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA CUEVA DEL PERRO. Cierre: LASCAUX / 1940.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n03_cueva`: prehistoric cave wall with painted bulls and horses, torch light, ochre and black
- `n03_campo`: French forest with a hole between tree roots, 1940, summer
- `n03_nino`: four teenage boys with a dog looking into a dark hole with a torch, 1940
- `n03_replica`: modern replica cave display with visitors and lights, museum

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Ministerio de Cultura de Francia: Grotte de Lascaux
- UNESCO: Prehistoric Sites and Decorated Caves of the Vézère Valley
