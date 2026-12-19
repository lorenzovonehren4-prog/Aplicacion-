# La biblia del diablo — plan de producción (42 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.0 s | «¿Sabías que existe un libro tan enorme que dicen que lo escribió el diablo en una sola noche?» |
| 5.0–11.1 s | «Se llama Codex Gigas. Mide casi un metro de alto y pesa unos 75 kilos.» |
| 11.1–16.4 s | «Tiene 624 páginas, hechas con piel de unos 160 animales.» |
| 16.4–20.6 s | «Lo escribió un monje en un monasterio de Bohemia, en el siglo XIII.» |
| 20.6–23.9 s | «La leyenda dice que lo castigaron a morir emparedado vivo.» |
| 23.9–28.6 s | «Y que, para salvarse, pidió ayuda al diablo para terminarlo en una noche.» |
| 28.6–32.4 s | «Por eso, en una página, hay un dibujo gigante del diablo.» |
| 32.4–37.9 s | «En realidad, un solo escriba pudo tardar años. La letra es muy uniforme.» |
| 37.9–41.8 s | «Hoy lo guarda la Biblioteca Nacional de Suecia, en Estocolmo.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m05_diablo` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m05_biblioteca` | plano general que se abre | — | texto «75 KILOS» |
| 3 | `m05_diablo` | primer plano de detalle | — | — |
| 4 | `m05_monasterio` | la cámara pasa por detrás del personaje | erudito | — |
| 5 | `m05_monasterio` | crash zoom | — | texto «CASTIGO» |
| 6 | `m05_vela` | dolly in lento | — | — |
| 7 | `m05_diablo` | giro de cámara | — | — |
| 8 | `m05_biblioteca` | tracking lateral | cientifico | — |
| 9 | `m05_biblioteca` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA BIBLIA DEL DIABLO. Cierre: CODEX / GIGAS.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m05_monasterio`: medieval stone monastery scriptorium with candles and a monk writing, night
- `m05_diablo`: large illustrated medieval manuscript page showing a big devil figure, parchment
- `m05_biblioteca`: grand baroque library hall with old books, warm light
- `m05_vela`: single candle illuminating an open giant medieval book in the dark

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Biblioteca Nacional de Suecia: Codex Gigas
- Britannica: Codex Gigas
