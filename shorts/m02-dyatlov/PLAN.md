# El paso dyatlov — plan de producción (34 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.5 s | «¿Sabías que nueve excursionistas huyeron de su tienda en plena noche, descalzos, a 30 grados bajo cero?» |
| 5.5–10.4 s | «Fue en febrero de 1959, en los montes Urales, en la Unión Soviética.» |
| 10.4–13.1 s | «Eran estudiantes y exploradores con mucha experiencia.» |
| 13.1–16.3 s | «Cuando los encontraron, la tienda estaba rasgada desde dentro.» |
| 16.3–20.2 s | «Las huellas mostraban que salieron sin zapatos, y se alejaron hacia el bosque.» |
| 20.2–24.8 s | «Murieron por el frío y por heridas graves. Y eso alimentó mil teorías.» |
| 24.8–28.9 s | «En 2019, una nueva investigación rusa concluyó que fue un alud de nieve.» |
| 28.9–32.7 s | «Muchos investigadores aceptan hoy esa explicación, aunque otros la discuten.» |
| 32.7–34.5 s | «¿Tú qué crees que los hizo huir?» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `m02_tienda` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `m02_montana` | plano general que se abre | — | — |
| 3 | `m02_montana` | la cámara pasa por detrás del personaje | explorador; cientifica | — |
| 4 | `m02_tienda` | crash zoom | — | texto «RASGADA» |
| 5 | `m02_bosque` | tracking lateral | — | — |
| 6 | `m02_bosque` | dolly in lento | — | — |
| 7 | `m02_cumbre` | primer plano de detalle | — | texto «ALUD» |
| 8 | `m02_cumbre` | giro de cámara | cientifico | — |
| 9 | `m02_tienda` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL PASO DYATLOV. Cierre: DYATLOV / 1959.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `m02_montana`: snowy Ural mountain slope at night with a lone orange tent, blizzard
- `m02_tienda`: orange tent torn open from inside in deep snow, night, flashlight glow
- `m02_bosque`: dark pine forest in snow with footprints leading away, moonlight
- `m02_cumbre`: bleak snowy mountain pass at dawn, wind blowing snow

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Fiscalía de Rusia (2019): conclusiones sobre el paso Dyatlov
- Britannica: Dyatlov Pass incident
