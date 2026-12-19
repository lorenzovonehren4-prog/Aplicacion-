# La colonia perdida — plan de producción (46 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–6.4 s | «¿Sabías que 115 colonos ingleses desaparecieron sin dejar rastro, y solo dejaron una palabra tallada?» |
| 6.4–14.0 s | «Era 1587. Ellos fundaron una colonia en la isla de Roanoke, en la actual Carolina del Norte.» |
| 14.0–17.4 s | «El gobernador John White volvió a Inglaterra a buscar ayuda.» |
| 17.4–21.7 s | «Tardó tres años en regresar, por una guerra entre España e Inglaterra.» |
| 21.7–27.8 s | «En 1590 llegó, y el pueblo estaba vacío. Las casas, desmontadas.» |
| 27.8–31.4 s | «En un poste encontró tallada una sola palabra: CROATOAN.» |
| 31.4–35.6 s | «Era el nombre de una isla cercana, y de un pueblo indígena de la zona.» |
| 35.6–41.8 s | «La tormenta impidió buscar. White nunca volvió a ver a su hija ni a su nieta, Virginia Dare.» |
| 41.8–46.3 s | «Nadie sabe qué les pasó. ¿Se mudaron, o los atacaron?» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m01_costa` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m01_costa` | plano general que se abre | — | — |
| 3 | `m01_mar` | tracking lateral | capitan | — |
| 4 | `m01_mar` | crash zoom | — | texto «3 AÑOS» |
| 5 | `m01_fuerte` | la cámara pasa por detrás del personaje | capitan | — |
| 6 | `m01_poste` | primer plano de detalle | — | texto «CROATOAN» |
| 7 | `m01_costa` | giro de cámara | indigena | — |
| 8 | `m01_mar` | dolly out de cierre | — | — |
| 9 | `m01_fuerte` | dolly in lento | — | — |

Título de entrada: ¿SABÍAS QUE...? / LA COLONIA PERDIDA. Cierre: ROANOKE / 1590.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m01_costa`: misty colonial coast of North Carolina in 1590 with a small wooden fort, grey sea
- `m01_fuerte`: abandoned wooden palisade settlement with empty houses and tall grass, eerie light
- `m01_poste`: wooden post with carved letters in a forest clearing, dusk
- `m01_mar`: old sailing ship on a stormy Atlantic sea at dusk

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- National Park Service: Fort Raleigh
- Britannica: Roanoke Colony
