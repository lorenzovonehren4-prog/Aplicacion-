---
license: cc0-1.0
pretty_name: SFXMint CC0 Sound Effects
language:
- en
tags:
- sound-effects
- game-audio
- sfx
- cc0
- ai-generated
size_categories:
- 1K<n<10K
configs:
- config_name: sample
  data_files:
  - split: train
    path: sample/*
  default: true
---

# SFXMint CC0 Sound Effects

7,335 sound effects for games, apps and videos from [SFXMint](https://sfxmint.com), released under CC0 1.0: free for any use, commercial included, no attribution needed.

- **`sample`**: 294 MP3 files, a few from each category, with the same metadata. Play them in the viewer above.
- **`catalog.csv`**: metadata for the whole library. Each row links to the sound's page (listen, see similar sounds) and to its MP3 and WAV file on sfxmint.com.

Browse and search the full library at **[sfxmint.com](https://sfxmint.com)**. For code and AI agents there is a JSON API ([https://sfxmint.com/for-ai](https://sfxmint.com/for-ai)), an MCP server and the [`sfxmint`](https://www.npmjs.com/package/sfxmint) npm package.

## How the sounds were made

Every sound is AI-generated. 7,280 were made with Stability AI's Stable Audio 3 models (medium and small-sfx); the other 55 were synthesized or assembled from generated sounds in code. Shipping a game on Steam or itch.io with these sounds means disclosing AI-generated content ([how](https://sfxmint.com/guides/steam-ai-disclosure-sound-effects)). Listen before you use a sound.

Powered by Stability AI.

## Columns

| Column | Meaning |
|---|---|
| `id` | Stable sound id; also the file name on sfxmint.com |
| `title`, `description` | The name and one-sentence description shown on the sound's page |
| `category`, `tags` | Library category; tags joined with a vertical bar |
| `duration_s`, `loopable` | Length in seconds; whether the file is made to loop |
| `model` | What generated or assembled the sound |
| `sample_rate`, `channels` | Of the WAV file |
| `page_url` | The sound's page |
| `mp3_url`, `wav_url` | File downloads (free, no account, within a daily allowance per network) |
| `mp3_sha256`, `wav_sha256` | Hashes of the files at those URLs |

## Categories

| Category | Sounds |
|---|---|
| UI & Notification Sounds | 588 |
| Impacts & Hits | 530 |
| Animal Sounds | 473 |
| Mechanical Sounds | 425 |
| Office & Tech | 379 |
| Success & Feedback | 365 |
| Ambience & Nature | 347 |
| Paper & Fabric | 345 |
| 8-bit & Retro Game Sounds | 336 |
| Magic & Sci-Fi | 330 |
| Instrument Hits | 321 |
| Transitions & Whooshes | 315 |
| Horror & Suspense | 297 |
| Fire & Electricity | 291 |
| Footsteps | 275 |
| Water Sounds | 275 |
| Cartoon Sounds | 271 |
| Door Sounds | 230 |
| Crowd Sounds | 228 |
| Glass & Ceramic | 228 |
| Household & Kitchen | 178 |
| Human Sounds | 142 |
| Vehicle Sounds | 125 |
| foley | 18 |
| music | 17 |
| sport | 6 |

## Load it

```python
import pandas as pd
from datasets import load_dataset

sample = load_dataset("flreey/sfxmint-cc0-sound-effects", split="train")
catalog = pd.read_csv("hf://datasets/flreey/sfxmint-cc0-sound-effects/catalog.csv")
```

## License

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). See [https://sfxmint.com/license](https://sfxmint.com/license).

## Grabaciones reales (1-ene-2027)
Sustituyen a las de SFXMint, que están hechas con IA. Salen de FSD50K (huggingface.co/datasets/Fhrozen/FSD50k), sólo los clips marcados **CC0 1.0** en su metadato. Gemini escuchó hasta 9 candidatos por sonido y se quedó el de mejor nota. Las que no estén en esta lista siguen siendo de SFXMint.
- `ola.ogg`: freesound.org/s/316744, «Big Splash.wav», de Bird_man
- `chapoteo.ogg`: freesound.org/s/364700, «Water Splash», de alegemaate
- `mar.ogg`: freesound.org/s/376796, «Gentle Waves - Quiet Beach 2», de amholma
- `burbujas.ogg`: freesound.org/s/332658, «Bubbles.wav», de vjoe1985
- `gota.ogg`: freesound.org/s/386437, «Water splash & drops 1», de giddster
- `verter.ogg`: freesound.org/s/108429, «pour into glass.wav», de gloriaeffect
- `gaviota.ogg`: freesound.org/s/166703, «sea gulls.wav», de Snapper4298
- `remo.ogg`: freesound.org/s/321255, «Bangkok Saphan Taksin Boat 2.WAV», de freesoundjon01
- `viento.ogg`: freesound.org/s/151849, «Thunder and wind on stormy night.aif», de carroll27
- `trueno.ogg`: freesound.org/s/414050, «Thunder big», de s-light
- `lluvia.ogg`: freesound.org/s/50057, «rain_session_11sec_2006.wav», de vibe_crc
- `llama.ogg`: freesound.org/s/147252, «Fire: Burning Coal», de qubodup
- `fosforo.ogg`: freesound.org/s/248237, «Match - Strike and Light 01.wav», de JarredGibb
- `cadena.ogg`: freesound.org/s/386173, «Chain pulley 750kg - Pulled down 1 short», de ldezem
- `reja.ogg`: freesound.org/s/54269, «gate_1.wav», de jaava73
- `puerta.ogg`: freesound.org/s/367052, «Wooden door creaking», de TheBuilder15
- `portazo.ogg`: freesound.org/s/389674, «Closet Door Shut.wav», de meggiepie
- `toc.ogg`: freesound.org/s/193872, «Door Knock - 43.wav», de Ligidium
- `llaves.ogg`: freesound.org/s/81000, «Keys.mp3», de payattention
- `martillo.ogg`: freesound.org/s/347841, «hammer and nail.wav», de fennelliott
- `sierra.ogg`: freesound.org/s/404060, «Hand_Saw_000910_0408.wav», de AlexanderChe
- `pala.ogg`: freesound.org/s/174936, «running on gravel.wav», de ABouch
- `roca.ogg`: freesound.org/s/132929, «Explosion and Rubble/Debris», de CkSned
- `madera.ogg`: freesound.org/s/378292, «destruction of tree branch.wav», de 13GPanska_Langerova_Lucie
- `cristal.ogg`: freesound.org/s/115916, «Glass Hits floor, breaks, shatters.wav», de issalcake
- `copa.ogg`: freesound.org/s/269395, «clink of glasses», de SirMediabert
- `morder.ogg`: freesound.org/s/365554, «Opening a bag of crisps and eating them.mp3», de Caitlin_100
- `beber.ogg`: freesound.org/s/369293, «Drinking_Water.wav», de georgisound
- `moneda.ogg`: freesound.org/s/419469, «11 - coins on a table.wav», de 14G_Panska_Vagnerova_Adela
- `papel.ogg`: freesound.org/s/426429, «Paper crumple.wav», de dersinnsspace
- `rasga.ogg`: freesound.org/s/427911, «Ripping Paper», de ervintracks
- `pluma.ogg`: freesound.org/s/337090, «writing - pencil - wide 04.wav», de Anthousai
- `libro.ogg`: freesound.org/s/327519, «Tearing pages out of a book OWI.wav», de DavidFrbr
- `golpe.ogg`: freesound.org/s/346693, «Body fall_03.wav», de Adam_N
- `pasos.ogg`: freesound.org/s/166510, «dirt/gravel footstep 2», de Yoyodaman234
- `correr.ogg`: freesound.org/s/316924, «Footsteps Running Away Fading», de Rudmer_Rotteveel
- `risa.ogg`: freesound.org/s/219778, «Female Evil Laugh», de MadamVicious
- `risas.ogg`: freesound.org/s/262975, «Audience_Laughing_Applause05.wav», de Alcappuccino
- `publico.ogg`: freesound.org/s/400587, «Medium crowd cheering 01», de misjoc
- `aplauso.ogg`: freesound.org/s/340357, «Medium-Sized Indoor Crowd Clapping (full)», de daehedon
- `murmullo.ogg`: freesound.org/s/147692, «Crowd #1.WAV», de ATG142
- `asombro.ogg`: freesound.org/s/333412, «Gasp 1 with surprise.wav», de jayfrosting
- `grito.ogg`: freesound.org/s/220822, «Woman yelling high pitched 2.wav», de EricSueiro
- `suspiro.ogg`: freesound.org/s/389998, «male long sigh- close», de morganveilleux
- `tos.ogg`: freesound.org/s/87411, «man cough.wav», de bowlingballout
- `ronquido.ogg`: freesound.org/s/108522, «Slow Snore.wav», de bsmacbride
- `llanto.ogg`: freesound.org/s/319019, «cry.wav», de galora
- `campana.ogg`: freesound.org/s/120831, «7pm church bells.wav», de odilonmarcenaro
- `campanita.ogg`: freesound.org/s/149268, «ding 3.wav», de organicmanpl
- `telefono.ogg`: freesound.org/s/132602, «House Phone Ringing.wav», de FunnyMan374
- `teclas.ogg`: freesound.org/s/433599, «Typewriter Button SLIDE 1B.wav», de mincedbeats
- `foto.ogg`: freesound.org/s/338220, «Camera shutter analogue film SLR 1/4 01», de cabled_mess
- `tren.ogg`: freesound.org/s/195466, «SFX6 WhistleScreemTrain.wav», de jmr_online
- `motor.ogg`: freesound.org/s/138099, «Car Start», de snakebarney
- `avion.ogg`: freesound.org/s/189446, «Jet Plane Flyby.flac», de qubodup
- `bocina.ogg`: freesound.org/s/182474, «car horn.wav», de keweldog
- `sirena.ogg`: freesound.org/s/268809, «Police Car Siren in Traffic», de hyderpotter
- `disparo.ogg`: freesound.org/s/266977, «gun shot5.mp3», de coolguy244e
- `canon.ogg`: freesound.org/s/239137, «Artillery Gunfire», de qubodup
- `perro.ogg`: freesound.org/s/420451, «Dogs Barking.wav», de Mrthenoronha
- `galope.ogg`: freesound.org/s/175356, «Horse Galloping.wav», de Max_Headroom
- `cuervo.ogg`: freesound.org/s/346318, «raven x3», de nielstii
- `reloj.ogg`: freesound.org/s/199066, «clock tick tock», de rustica
- `metralla.ogg`: freesound.org/s/165391, «Machine Gun Shots», de ShawnyBoy
- `boom.ogg`: freesound.org/s/251759, «BOOMING PUNCHY EXPLOSION - close, big SCHOEPS MK41.wav», de misosound
- `cohete.ogg`: freesound.org/s/186933, «rocket-whistle.wav», de ReadeOnly
- `espada.ogg`: freesound.org/s/182694, «Knife Blades.mp3», de kingsrow
- `flecha.ogg`: freesound.org/s/60021, «Triple Whoosh! (potential Z for Zorro sound)», de qubodup
- `gallina.ogg`: freesound.org/s/411424, «Cock Rooster Cockerel Scream Sound.wav», de featherstar
- `gato.ogg`: freesound.org/s/51809, «kitten meow evil really cool.aiff», de kyles
- `caballo.ogg`: freesound.org/s/392237, «Horse Galopp Race Pferderennen 02 .mp3», de taddeo67
- `vaca.ogg`: freesound.org/s/233134, «Cow - Moo 5 - 96kHz.wav», de JarredGibb
- `rata.ogg`: freesound.org/s/217767, «ratty squeaks.wav», de Reitanna
- `pajaros.ogg`: freesound.org/s/235175, «A Bird Chirping», de StormKat32
- `noche.ogg`: freesound.org/s/263865, «cricket.wav», de ceich93
- `moscas.ogg`: freesound.org/s/170759, «Bee buzz 2.wav», de esperar
- `rana.ogg`: freesound.org/s/354132, «Frog croaking sound effect», de betterchinese
- `rugido.ogg`: freesound.org/s/185069, «dragonroar.wav», de juryduty
- `pop.ogg`: freesound.org/s/142645, «velcro tearing sound », de satanicupsman
- `hielo.ogg`: freesound.org/s/135446, «ice1.wav», de jwb4
- `freir.ogg`: freesound.org/s/235537, «frying steak.wav», de simosco
- `resorte.ogg`: freesound.org/s/368265, «springy door.WAV», de snoezel
- `palanca.ogg`: freesound.org/s/193058, «ratchet.wav», de Nomadyag
- `tela.ogg`: freesound.org/s/336579, «coins - in cloth 05.wav», de Anthousai
- `sal.ogg`: freesound.org/s/144200, «water pouring.wav», de lolamadeus
- `aire.ogg`: freesound.org/s/367125, «Air Hiss», de josepharaoh99
