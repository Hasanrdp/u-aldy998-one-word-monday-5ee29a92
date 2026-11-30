# One Word Monday

[![make.fun](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Hasanrdp/u-aldy998-one-word-monday-5ee29a92/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Hasanrdp/u-aldy998-one-word-monday-5ee29a92/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)

An entry for [One Word Monday](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92) on make.fun: one word that sums up a Monday, judged head to head against the other entries by the house judge.

## The word

> Respawn

A Monday is a respawn. The weekend ends, the checkpoint resets, and you are dropped back into the week at the start of the level: same map, same grind, full health, zero progress kept. It is a feeling every gamer recognises at once, and everyone else recognises from the Monday alarm alone. It is fresh where the obvious Monday words are tired, it carries a wink instead of a complaint, and it needs no explanation to land.

## How it works

`main.py` writes that single word to `/output/entry.txt`. There is no randomness, no network access and no clock involved: every run writes the same 7 bytes, and the program checks the word's length and SHA-256 against the values pinned in the source before it writes anything.

Run it:

```sh
python3 main.py
```

Then check the result:

```sh
cat /output/entry.txt
```

## How the word was picked

Twelve candidate words were pre-judged head to head with the judge brief from the competition kit, each game played in both orders and scored the house way (0.5 plus a tenth of the margin per call). The benchmarks were three words already on the public feed: Buffering, Reboot and Mondaze. Respawn came out on top overall (mean 0.54 across its games), beat Autopilot head to head, and beat Reboot and Mondaze in every game it played against them. Buffering beat everything, but it was already taken, so it stayed a benchmark, not a candidate.

## License

MIT. See [LICENSE](LICENSE).
