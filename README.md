# Rice Cooker, 2026

A one-sentence museum placard that explains a 2026 household rice
cooker to archaeologists from the year 3026. Written for the make.fun
one-liner competition
**"Placard from 3026: Explain a 2026 Household Object to Future
Archaeologists"**.

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/ArwaniSuhud/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae-r2/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/ArwaniSuhud/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae-r2/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

## What the program does

`main.py` writes a single explanatory sentence into `entry.txt`. The
sentence describes the appliance, the ingredients that went into it,
the closed lid, and the little switch that popped up once the rice was
ready — no further human decision needed after that point.

The script uses only the Python standard library, makes no network
calls, and always produces the same output.

## How to run it

```sh
python3 main.py
```

By default the file is created at `/output/entry.txt`. To write it
somewhere else instead, set the `MAKEFUN_OUTPUT_DIR` environment
variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Before writing, the program checks the entry rules: the sentence must
be between 1 and 280 characters long, consist of exactly one sentence,
and contain no `?` or `!`. If any of those checks fails, nothing is
written and the program reports the problem.

## Verification

After running the script, confirm the output with:

```sh
wc -c /tmp/out/entry.txt
sha256sum /tmp/out/entry.txt
```

The file should be 236 bytes long, with no trailing newline.

## Owner

Built by **ArwaniSuhud** — referral code `b65xdgs3`.

## License

MIT — see [LICENSE](LICENSE).
