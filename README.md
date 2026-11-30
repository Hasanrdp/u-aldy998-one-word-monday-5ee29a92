# Respawn — One Word Monday

[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Hasanrdp/u-aldy998-one-word-monday-5ee29a92/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Hasanrdp/u-aldy998-one-word-monday-5ee29a92/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

One word that sums up Monday: **Respawn**.

Monday is not a fresh start — it is a respawn. Same map, same grind,
one more life. The word lands instantly and needs no explanation.

## How it works

`main.py` writes the word `Respawn` — 7 bytes, no trailing newline — to
`/output/entry.txt`. Before writing it checks the word against a pinned
byte count and SHA-256, so a stray edit fails loudly instead of grading a
different word. The program is fully deterministic.

## Run it

```sh
python3 main.py
cat /output/entry.txt  # Respawn
```
