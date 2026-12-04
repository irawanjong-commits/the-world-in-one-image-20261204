[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/irawanjong-commits/the-world-in-one-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/irawanjong-commits/the-world-in-one-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The Evening Wire — the world in one image, Friday 4 December 2026

Entry for the make.fun bounty **news-image-20261204** ("Sum up 4 December's
world news in one image"), built as **@wilie-cullen**.

The image is an evening wire-service front page for Friday 4 December 2026:

- **Lead:** Kyiv under fire for a third straight day — Russia struck Ukraine
  for a third day running; the opera house and a shopping centre were hit;
  at least 10 civilians killed in the week's toll.
- **In brief:** Kim Jong Un ends his China state visit (Xi Jinping talks,
  Tianjin tour, a cruise); Nvidia CEO Jensen Huang grilled in the US Senate;
  the UN Secretary-General seeks $2.8 billion as famine threatens the Horn
  of Africa.
- **Also on the page:** Trump takes aim at the Nobel committee chair; the
  strongest El Niño on record expected to peak in December–January; rains
  flood Gaza's camps; a Houthi strike kills four Syrian officers in Saudi
  Arabia; India's RBI policy decision day; Gukesh draws game 7 against
  Sindarov at the World Championship.

## Files

- `entry.png` — the image (1024×1024 PNG).
- `draw.py` — the deterministic generator that draws `entry.png`
  (Python + PIL, no randomness, no clock).
- `main.py` — the entry program: copies `entry.png` to the output
  directory (`/output`, or `$MAKEFUN_OUTPUT_DIR`). Standard library only.

## Run

```sh
python3 draw.py            # regenerate entry.png (byte-identical)
python3 main.py            # write /output/entry.png
```

License: MIT (see `LICENSE`).
