# El secreto de los incas — plan de producción (35 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–6.4 s | «¿Sabías que los incas levantaron Machu Picchu sin ruedas, sin hierro, y los españoles nunca lo encontraron?» |
| 6.4–12.2 s | «Se construyó hacia 1450, a más de 2.400 metros de altura.» |
| 12.2–16.1 s | «Sus muros usan piedras tan bien talladas que no necesitan mortero.» |
| 16.1–20.3 s | «Tampoco usaron animales de carga con ruedas, ni herramientas de hierro.» |
| 20.3–23.3 s | «Pocos años después de su apogeo, fue abandonada.» |
| 23.3–27.6 s | «Y durante la conquista, los españoles nunca la hallaron ni la saquearon.» |
| 27.6–31.4 s | «En 1911, Hiram Bingham la dio a conocer al mundo.» |
| 31.4–34.5 s | «Hoy es una de las siete nuevas maravillas del mundo.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n01_ciudad` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n01_monte` | plano general que se abre | — | texto «2.430 M» |
| 3 | `n01_muro` | primer plano de detalle | — | — |
| 4 | `n01_muro` | giro de cámara | indigena | — |
| 5 | `n01_ciudad` | dolly in lento | — | — |
| 6 | `n01_monte` | crash zoom | — | texto «NUNCA» |
| 7 | `n01_explorador` | tracking lateral | explorador | — |
| 8 | `n01_ciudad` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL SECRETO DE LOS INCAS. Cierre: MACHU / PICCHU.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n01_ciudad`: Machu Picchu citadel at sunrise with misty green mountains, Peru
- `n01_muro`: close-up of tightly fitted Inca stone wall without mortar, warm light
- `n01_monte`: steep Andean mountain ridge with clouds below, dawn
- `n01_explorador`: explorer 1911 with a mule climbing a jungle trail in Peru, mist

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Ministerio de Cultura del Perú: Machu Picchu
- UNESCO: Historic Sanctuary of Machu Picchu
