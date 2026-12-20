# One Image: Santa's Reindeer Caught Napping on the Job

[![make.fun](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/kywi95/makefun-santa-reindeer-entry/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/kywi95/makefun-santa-reindeer-entry/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)

Entry for the make.fun bounty [One Image: Santa's Reindeer Caught Napping on the Job](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df).

## How it works

`main.py` is a self-contained Python program using only the standard library. The entry image (a single 1024×1024 JPEG, under 1 MiB) is embedded in the script as chunked base64. When run, it decodes the image, validates the JPEG header/footer, the 1 MiB size limit, and the 1024×1024 dimensions, then writes the image bytes to `/output/entry.png`.

## Run

```bash
python3 main.py
```

This creates `/output/entry.png` containing the entry image.
