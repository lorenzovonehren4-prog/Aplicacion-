# El ejército que sobró — plan de producción (45 s, 9:16)

Narración del dueño del canal, usada tal cual (una toma por frase). Se genera con `AUTO` en `motor/motor.js` a partir de `escenas.js`.

## Narración
| Tiempo | Frase |
| --- | --- |
| 0.0–5.9 s | «¿Sabías que, según se cuenta, un ejército fue a la guerra y volvió con más soldados de los que salió?» |
| 5.9–11.4 s | «En 1866, Liechtenstein tenía un ejército de unos 80 hombres.» |
| 11.4–16.4 s | «Había guerra en Europa, y los mandaron a vigilar un paso de montaña junto a Italia.» |
| 16.4–19.6 s | «Esperaban cañones, emboscadas, el caos.» |
| 19.6–24.9 s | «Pero lo que llegó fue... nada. Ni una batalla. Ni un herido.» |
| 24.9–28.6 s | «Semanas de montaña, de vino, y de mirar el horizonte.» |
| 28.6–35.0 s | «Al volver, el comandante los contó en la puerta del castillo: 79, 80, 81.» |
| 35.0–39.2 s | «Según la leyenda, un oficial amigo se había unido a la marcha de vuelta.» |
| 39.2–45.5 s | «Dos años después, Liechtenstein disolvió su ejército para siempre. Hoy aún no tiene.» |

## Storyboard
| # | Fondo | Cámara | Personajes | Elementos |
| --- | --- | --- | --- | --- |
| 1 | `p01_soldados` | travelling que pasa por detrás de un objeto en primer plano | — | — |
| 2 | `p01_castillo` | plano general que se abre | — | texto «80 HOMBRES» |
| 3 | `p01_paso` | tracking lateral | aliado | — |
| 4 | `p01_paso` | crash zoom | — | texto «¿EL CAOS?» |
| 5 | `p01_tienda` | dolly in lento | aliado | — |
| 6 | `p01_tienda` | giro de cámara | aliado | — |
| 7 | `p01_castillo` | primer plano de detalle | — | texto «81» |
| 8 | `p01_soldados` | la cámara pasa por detrás del personaje | capitan | — |
| 9 | `p01_castillo` | dolly out de cierre | — | — |

Título de entrada: ¿SABÍAS QUE...? / EL EJÉRCITO QUE SOBRÓ. Cierre: LIECHTENSTEIN / 1866.
Tipografía: Anton (títulos) y Montserrat ExtraBold (subtítulos, dos líneas como máximo, palabra activa en amarillo).

## Fondos (SD-Turbo, `motor/fondos.py`, sin personas ni texto)
- `p01_paso`: quiet Alpine mountain pass in summer with green meadows and a stone border post, 1866
- `p01_soldados`: eighty 19th century soldiers in blue uniforms marching in a mountain valley, sunny
- `p01_tienda`: soldiers relaxing with wine at a mountain hut, summer evening, peaceful
- `p01_castillo`: Vaduz castle in Liechtenstein on a hill, blue sky, mountains

## Audio
Voz Piper `es_MX-claude-high` (velocidad 0,86). Música y efectos en `pista.json` (colchón, ostinato, percusión, reloj final; golpes en cada giro).

## Fuentes (listadas; pendientes de contrastar una a una)
- Britannica: Liechtenstein, historia
- Gobierno de Liechtenstein: historia militar (anécdota de 1866, no confirmada del todo)
