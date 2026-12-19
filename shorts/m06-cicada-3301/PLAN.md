# El enigma cicada 3301 — plan de producción (35 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.1 s | «¿Sabías que, en 2012, una imagen en internet reclutó a los mejores descifradores del mundo?» |
| 5.1–9.5 s | «El 4 de enero apareció un mensaje en un foro: 'Buscamos personas muy inteligentes'.» |
| 9.5–13.5 s | «Dentro de la imagen había un texto oculto, y ese texto llevaba a otra pista.» |
| 13.5–17.7 s | «Siguieron pistas con criptografía, música, poemas y libros antiguos.» |
| 17.7–21.4 s | «Algunas pistas estaban en carteles pegados en ciudades de varios países.» |
| 21.4–25.4 s | «Una llevaba a un número de teléfono de Texas, que respondía con una voz grabada.» |
| 25.4–29.3 s | «Pocos llegaron hasta el final. Nadie sabe qué ocurrió después.» |
| 29.3–35.5 s | «Hasta hoy, nadie sabe quién estaba detrás. ¿Un servicio secreto? ¿Un juego?» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m06_imagen` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m06_oscuro` | plano general que se abre | — | texto «4 ENERO 2012» |
| 3 | `m06_imagen` | primer plano de detalle | — | — |
| 4 | `m06_mapa` | giro de cámara | — | — |
| 5 | `m06_poste` | tracking lateral | — | — |
| 6 | `m06_oscuro` | crash zoom | — | texto «LLAMADA» |
| 7 | `m06_mapa` | dolly in lento | — | — |
| 8 | `m06_imagen` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL ENIGMA CICADA 3301. Cierre: CICADA / 3301.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m06_oscuro`: dark room with glowing computer screens showing code, cyberpunk, green light
- `m06_imagen`: close-up of a black image with white text and strange symbols on a monitor
- `m06_mapa`: world map with glowing points connected by lines, dark blue
- `m06_poste`: street post with a paper flyer with a QR code at night

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Wired: Cicada 3301 puzzle
- Cicada 3301: archivo del enigma (dominio público en foros)
