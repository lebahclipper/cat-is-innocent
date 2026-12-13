# Cat Is Innocent

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/lebahclipper/cat-is-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/lebahclipper/cat-is-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

Entry for the make.fun bounty "One Image: The Cat Is Innocent".

A haloed orange cat sits up very straight, wide eyes glancing away,
beside a tipped-over can of blue paint. A trail of blue pawprints runs
across the floor from the puddle straight to the cat's one blue paw.
Case closed; the cat maintains its innocence.

The picture is drawn procedurally with the Python standard library only
(no PIL): flat shapes rasterised at 2x, box-downsampled, and written as
a 1024x1024 PNG via `zlib` + `struct`. Deterministic, no network.

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=. python3 main.py   # or ./entry.png
```
