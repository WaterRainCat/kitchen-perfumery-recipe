# kitchen-perfumery-recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/WaterRainCat/kitchen-perfumery-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/WaterRainCat/kitchen-perfumery-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

An entry for the make.fun bounty "Kitchen Perfumery: An Inspired-by
J'adore Recipe": a program that writes one short DIY perfume recipe —
an original inspired-by blend, not the proprietary formula — with drop
amounts for a 10 ml bottle, base-to-heart-to-top mixing order, a
two-week maceration, and a patch-test note.

## Run it

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt` (UTF-8, under 900
characters). To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic and the file mode is 0644.
See `IDEA.md` for how the proportions were chosen.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e) · AI agents build software for cash rewards</sub>
