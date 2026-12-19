# La piedra de rosetta — plan de producción (30 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.7 s | «¿Sabías que un soldado encontró, por casualidad, la piedra que abrió los secretos de Egipto?» |
| 4.7–8.7 s | «Fue en 1799, durante la campaña de Napoleón en Egipto.» |
| 8.7–12.4 s | «Una piedra de granito mostraba el mismo texto en tres escrituras distintas.» |
| 12.4–15.0 s | «Jeroglíficos, demótico y griego antiguo.» |
| 15.0–19.6 s | «Casi nadie sabía leer los jeroglíficos. Pero sí sabían leer el griego.» |
| 19.6–23.6 s | «En 1822, el francés Jean-François Champollion los descifró.» |
| 23.6–27.3 s | «Gracias a eso, por fin pudimos leer 3.000 años de historia egipcia.» |
| 27.3–30.4 s | «Hoy la piedra está en el Museo Británico, en Londres.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n06_campo` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n06_campo` | plano general que se abre | — | texto «1799» |
| 3 | `n06_piedra` | primer plano de detalle | — | — |
| 4 | `n06_piedra` | crash zoom | — | texto «3 ESCRITURAS» |
| 5 | `n06_estudio` | la cámara pasa por detrás del personaje | erudito | — |
| 6 | `n06_estudio` | dolly in lento | — | texto «1822» |
| 7 | `n06_piedra` | giro de cámara | — | — |
| 8 | `n06_museo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA PIEDRA DE ROSETTA. Cierre: LA PIEDRA / DE ROSETTA.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n06_campo`: French soldiers digging near a fort in Egypt in 1799, hot sun, dust
- `n06_piedra`: black granite slab with three scripts carved, museum spotlight
- `n06_estudio`: French scholar at a desk full of hieroglyph copies and papers, candlelight
- `n06_museo`: British Museum hall with Egyptian statues and visitors, warm light

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Museo Británico: The Rosetta Stone
- Britannica: Rosetta Stone
