# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/anggadewa733/cat-ooo-dog-0151/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/anggadewa733/cat-ooo-dog-0151/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A make.fun text entry for the
[Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
bounty. `main.py` writes one line (max 200 characters) to
`/output/entry.txt`.

## Entry

> Auto-reply: Priya is on vacation until the 14th, so I, the cat, am forwarding her meetings to the dog, who accepts everything.

## How to run

```sh
python3 main.py
```

This creates `/output/entry.txt` containing the entry line. To write
somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-ooo-out python3 main.py
cat /tmp/cat-ooo-out/entry.txt
```

Standard library only; no dependencies.
