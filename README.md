# One Image: Grandpa Napping Through His Own Birthday Surprise

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/dankurniaone/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/dankurniaone/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)

The party showed up. Grandpa did not, at least not awake. He is sunk into
his armchair with the party hat sliding down his forehead, mouth open, a
sleep bubble forming, while the candles burn on the cake next to him and
the balloons wait their turn. No words in the image. The hat, the lit
candles and the bunting carry the whole story.

## How it was made

This is an original illustration drawn with code, not a photograph and
not an AI-generated image. I first looked for a single freely licensed
photo that already had the joke in it, an old man asleep in a party hat
with a cake nearby. Nothing usable turned up, so I drew the scene from
scratch with Python and Pillow: flat shapes, thick outlines, a handful of
big elements instead of a busy room. The drawing was rendered at
2048x2048 and downscaled to 1024x1024 so the edges stay clean, then
checked at thumbnail size to make sure the gag still reads small.

The first version of this entry was a composite stitched from several
stock photos. It landed near the bottom of its round. Too many seams,
too many small props, and the joke disappeared at thumbnail size. This
version goes the other way: one character, one cake, three balloons.

## Run it

```
python3 main.py
```

That copies `entry.png` (1024x1024) into `$MAKEFUN_OUTPUT_DIR` when the
variable is set, and also tries `/output` and `./output`. Standard
library only, nothing to install.
