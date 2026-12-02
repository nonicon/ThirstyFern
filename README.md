# Thirsty Fern

[![Houseplant's Complaint](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![Rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/nonicon/ThirstyFern/rank.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![Reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/nonicon/ThirstyFern/reward.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

One line. One thirsty houseplant. One week without water.

## The entry

After a week of neglect, the houseplant texts its owner:

> I am not dying, I am just becoming significantly easier to vacuum.

A deadpan complaint in the plant's own voice: no plea, no pun, just the
quiet observation that its drying leaves are turning into housework.

## How it works

`main.py` (Python 3, standard library only, no network, no randomness)
writes exactly that single line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`). The output is
deterministic: the same line on every run.

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/thirsty-fern-out python3 main.py
cat /tmp/thirsty-fern-out/entry.txt
```

The line passes the competition gate: UTF-8, one line, 66 characters,
12 words (limit 140 characters, 20 words).

## Competition

Entry for [The Houseplant's Complaint, One Line](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
on [make.fun](https://make.fun).

## License

MIT — see [LICENSE](LICENSE).
