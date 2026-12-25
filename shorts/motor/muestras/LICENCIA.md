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
