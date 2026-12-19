# El libro escondido — plan de producción (34 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.1 s | «¿Sabías que el libro impreso más antiguo del mundo estuvo escondido en una cueva durante casi 900 años?» |
| 5.1–9.8 s | «Es el Sutra del Diamante, impreso en China el 11 de mayo del año 868.» |
| 9.8–13.9 s | «Se hizo con bloques de madera tallados, casi 600 años antes de Gutenberg.» |
| 13.9–17.1 s | «Alguien selló la cueva de Dunhuang, con miles de manuscritos dentro.» |
| 17.1–21.5 s | «Y allí se quedó olvidada hasta que, en 1900, el monje Wang Yuanlu la abrió.» |
| 21.5–26.2 s | «En 1907, el explorador Aurel Stein compró el rollo y se lo llevó a Londres.» |
| 26.2–29.7 s | «Hoy lo guarda la Biblioteca Británica, y se puede ver digitalizado.» |
| 29.7–33.6 s | «Un libro de hace 1.100 años, que sobrevivió escondido bajo la arena.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `n02_cueva` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `n02_rollo` | primer plano de detalle | — | texto «868» |
| 3 | `n02_rollo` | dolly in lento | — | — |
| 4 | `n02_cueva` | plano general que se abre | — | — |
| 5 | `n02_monje` | la cámara pasa por detrás del personaje | chino | texto «1900» |
| 6 | `n02_cueva` | crash zoom | — | — |
| 7 | `n02_museo` | giro de cámara | — | — |
| 8 | `n02_rollo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL LIBRO ESCONDIDO. Cierre: EL LIBRO / MÁS ANTIGUO.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `n02_cueva`: hidden Buddhist cave library with stacks of scrolls, Dunhuang, golden dust
- `n02_rollo`: long ancient printed scroll with Chinese text and a Buddha illustration, warm light
- `n02_monje`: old Chinese Taoist monk with a lantern in a desert cave, night
- `n02_museo`: modern museum display case with a long ancient scroll, soft spotlight

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Biblioteca Británica: The Diamond Sutra
- Britannica: Diamond Sutra
