# Los fareros desaparecidos — plan de producción (33 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.2 s | «¿Sabías que tres fareros desaparecieron de un faro en una isla, y dejaron la mesa puesta?» |
| 5.2–9.5 s | «Fue en diciembre de 1900, en las islas Flannan, en Escocia.» |
| 9.5–13.6 s | «El barco de relevo llegó días después, y nadie salió a recibirlo.» |
| 13.6–17.7 s | «Dentro, la comida estaba en la mesa, y una silla, caída.» |
| 17.7–20.3 s | «Los tres hombres no estaban en ninguna parte.» |
| 20.3–24.1 s | «El libro del faro hablaba de tormentas... pero sin más detalles.» |
| 24.1–28.2 s | «La explicación más aceptada es que una ola enorme los arrastró al mar.» |
| 28.2–33.1 s | «Pero nunca se encontraron sus cuerpos. Y el misterio sigue vivo.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m09_faro` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m09_faro` | plano general que se abre | — | texto «DIC. 1900» |
| 3 | `m09_barco` | tracking lateral | marinero | — |
| 4 | `m09_interior` | primer plano de detalle | — | — |
| 5 | `m09_interior` | crash zoom | — | texto «NO ESTABAN» |
| 6 | `m09_mar` | giro de cámara | — | — |
| 7 | `m09_mar` | dolly in lento | — | — |
| 8 | `m09_faro` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LOS FAREROS DESAPARECIDOS. Cierre: FLANNAN / 1900.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m09_faro`: remote Scottish lighthouse on a rocky island under a stormy sky, big waves
- `m09_interior`: empty lighthouse kitchen with a set table and an overturned chair, dim light
- `m09_mar`: huge storm waves crashing on cliffs at night
- `m09_barco`: small relief ship approaching a rocky island in grey weather

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Northern Lighthouse Board: Flannan Isles
- Britannica: Flannan Isles
