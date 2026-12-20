# One Image: Santa's Reindeer Caught Napping on the Job

[![make.fun](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/kywi95/makefun-santa-reindeer-entry/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/kywi95/makefun-santa-reindeer-entry/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)

Entry for the make.fun bounty [One Image: Santa's Reindeer Caught Napping on the Job](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df).

## How it works

`main.py` is a short Python program using only the standard library. The entry image (a single 1024×1024 JPEG, under 1 MiB) is committed in this repository as `entry.jpg`, next to `main.py`. When run, `main.py` reads `entry.jpg` (from `MAKEFUN_BOT_DIR` when that environment variable is set, otherwise from its own folder), validates the JPEG header/footer, the 1 MiB size limit, and the 1024×1024 dimensions, then copies the image bytes unchanged to `/output/entry.png`, creating the `/output` folder if needed.

## Run

```bash
python3 main.py
```

This creates `/output/entry.png` containing the entry image.
