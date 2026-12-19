# El hombre de tollund — plan de producción (33 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.7 s | «¿Sabías que hace 2.400 años murió un hombre en Dinamarca, y su cara sigue intacta?» |
| 4.7–9.2 s | «Lo encontraron en 1950 dos campesinos que cortaban turba en un pantano.» |
| 9.2–12.3 s | «Pensaron que era un crimen reciente, porque parecía dormido.» |
| 12.3–15.4 s | «Pero tenía unos 2.400 años, de la Edad de Hierro.» |
| 15.4–20.8 s | «Llevaba una soga al cuello. Y su estómago aún tenía su última comida: unas gachas.» |
| 20.8–25.0 s | «El pantano, sin oxígeno y con mucho ácido, conservó su piel y su pelo.» |
| 25.0–27.7 s | «Muchos expertos creen que fue un sacrificio ritual.» |
| 27.7–32.7 s | «Hoy se exhibe en un museo de Dinamarca. Y su cara serena sigue mirándonos.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m08_museo` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m08_campo` | plano general que se abre | — | texto «1950» |
| 3 | `m08_turbera` | la cámara pasa por detrás del personaje | campesino; campesina | — |
| 4 | `m08_museo` | primer plano de detalle | — | texto «2.400 AÑOS» |
| 5 | `m08_museo` | crash zoom | — | — |
| 6 | `m08_turbera` | dolly in lento | — | — |
| 7 | `m08_pueblo` | giro de cámara | arqueologo | — |
| 8 | `m08_museo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL HOMBRE DE TOLLUND. Cierre: TOLLUND / 2.400 AÑOS.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m08_turbera`: misty Danish peat bog with wooden path at dawn, flat marsh, cold light
- `m08_museo`: museum display of an ancient bog body with a peaceful face, warm spotlight
- `m08_pueblo`: iron age wooden hut village in a grassy marsh, grey sky
- `m08_campo`: two farmers cutting peat in a bog in 1950, morning

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Museo de Silkeborg, Dinamarca: Hombre de Tollund
- Britannica: Tollund Man
