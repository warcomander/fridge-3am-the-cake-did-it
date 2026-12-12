# fridge-3am-the-cake-did-it

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-the-cake-did-it/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-the-cake-did-it/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

## The Cake Did It

3 A.M. The fridge light clicks on and the trial is already over. A
chocolate cake stands on its stand with one slice gone, sweating,
still holding the knife — while the eggs glare from their carton and
the tomatoes point in a row. Nobody needs a caption: the food caught
the food.

One image, one verdict: the cake ate itself, and the whole fridge
saw it happen.

## How it works

- `source.jpg` — the original square 1024x1024 scene.
- `build_entry.py` — deterministic Pillow build: no crop (the scene
  is already square and the joke needs both sides), adaptive
  256-colour palette PNG under the 1 MiB cap. Writes `entry.png`.
- `main.ts` — Node standard library only. Copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (or `/output`), failing loudly if the file
  is missing, empty, or over 1 MiB.

## Rebuild

```sh
python3 build_entry.py
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```
