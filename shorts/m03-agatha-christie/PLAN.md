# La escritora desaparecida — plan de producción (37 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–6.2 s | «¿Sabías que la reina del misterio, Agatha Christie, desapareció once días y nadie supo dónde estaba?» |
| 6.2–13.1 s | «Fue en diciembre de 1926. Su coche apareció abandonado, con las luces encendidas.» |
| 13.1–16.8 s | «La policía y miles de voluntarios la buscaron por todo el campo.» |
| 16.8–19.9 s | «Hasta Arthur Conan Doyle intentó ayudar con una médium.» |
| 19.9–23.5 s | «Once días después, la encontraron en un hotel de Harrogate.» |
| 23.5–26.9 s | «Se había registrado con el apellido de la amante de su marido.» |
| 26.9–31.7 s | «Ella dijo no recordar nada. Algunos médicos hablaron de amnesia.» |
| 31.7–36.7 s | «Nunca contó la verdad. Y ni siquiera en su autobiografía lo explicó.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m03_carretera` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m03_carretera` | plano general que se abre | — | — |
| 3 | `m03_campo` | tracking lateral | policia | — |
| 4 | `m03_campo` | la cámara pasa por detrás del personaje | erudito | — |
| 5 | `m03_hotel` | crash zoom | — | texto «11 DÍAS» |
| 6 | `m03_hotel` | primer plano de detalle | — | — |
| 7 | `m03_policia` | giro de cámara | cientifico | — |
| 8 | `m03_campo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA ESCRITORA DESAPARECIDA. Cierre: AGATHA / CHRISTIE.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m03_carretera`: abandoned vintage 1920s car at the edge of a foggy English chalk quarry at night
- `m03_hotel`: 1920s English spa hotel lobby with warm lights and potted palms
- `m03_policia`: 1920s English police station with maps and detectives, grey light
- `m03_campo`: English countryside with search party and dogs, misty morning

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Britannica: Agatha Christie
- The British Library: Agatha Christie
