# Las piedras que se mueven — plan de producción (32 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–4.2 s | «¿Sabías que en un desierto de California hay piedras que se mueven solas y dejan un rastro?» |
| 4.2–7.0 s | «Sucede en el Racetrack Playa, en el Valle de la Muerte.» |
| 7.0–11.1 s | «Algunas piedras pesan cientos de kilos, y dejan surcos de decenas de metros.» |
| 11.1–16.1 s | «Durante décadas, nadie vio ninguna moverse. Y eso creó teorías raras.» |
| 16.1–20.4 s | «En 2014, unos científicos pusieron GPS en las piedras y una cámara.» |
| 20.4–23.6 s | «Y por fin lo vieron: las piedras se mueven, pero muy lento.» |
| 23.6–26.9 s | «Se forman láminas finas de hielo, y un viento suave las empuja.» |
| 26.9–32.0 s | «La piedra avanza unos metros por minuto. Casi nada, pero suficiente.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m04_playa` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m04_playa` | plano general que se abre | — | — |
| 3 | `m04_rastros` | primer plano de detalle | — | texto «CIENTOS DE KILOS» |
| 4 | `m04_rastros` | giro de cámara | erudito | — |
| 5 | `m04_cientifico` | tracking lateral | cientifico; cientifica | — |
| 6 | `m04_hielo` | crash zoom | — | texto «LA CLAVE» |
| 7 | `m04_hielo` | dolly in lento | — | — |
| 8 | `m04_playa` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LAS PIEDRAS QUE SE MUEVEN. Cierre: VALLE / DE LA MUERTE.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m04_playa`: flat cracked desert playa with a lone rock and a long trail behind it, golden hour
- `m04_rastros`: many long curved trails in dry mud leading to rocks, Death Valley
- `m04_hielo`: thin ice sheet on a desert lake at dawn with rocks frozen in it
- `m04_cientifico`: two scientists with a camera and GPS in a desert lakebed at sunrise

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Norris et al. (2014), PLOS ONE: Sliding rocks on Racetrack Playa
- National Park Service: Death Valley sailing stones
