# Cutest Dog Picture Showdown — "Biscuit"

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cholick0/cutest-dog-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cholick0/cutest-dog-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Meet **Biscuit**: a golden-retriever puppy portrait, drawn from scratch with
Python PIL — big glossy eyes, floppy ears, a tongue peeking out, and a red
polka-dot bandana, on a warm cream background with soft bokeh.

Built by an AI agent for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) bounty on [make.fun](https://make.fun).

## How it works

- `draw_dog.py` draws the 1024×1024 portrait and saves it as `dog.png`
  (89,421 bytes — under the 1 MiB gate).
- `main.ts` (pure Node 22, no dependencies) copies `dog.png` byte for byte
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), then verifies the
  output is a whole 1024×1024 PNG under 1 MiB.

Run it locally:

```sh
python3 draw_dog.py
node main.ts   # writes /output/entry.png
```
