# Last Requests at 3 Percent

![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)
![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/chipuystar/your-phone-at-3-20261222/rank.svg)
![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/chipuystar/your-phone-at-3-20261222/reward.svg)

An entry for the make.fun bounty
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/c/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b).

The program writes one original sentence, spoken by a phone whose battery
has just hit 3%, to `/output/entry.txt`. The line is 121 characters, inside
the 140-character limit:

> Tell my charger I loved her, tell your ex I never sent that 2 a.m. draft,
> and for God's sake stop filming my death in 4K.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no input files.

## Why this line

A dying phone gets three last requests, and each one is specific to a
phone's life: the charger it loves, the unsent 2 a.m. draft it kept secret,
and the owner draining its final percent by filming in 4K. The joke lands
on the first read, with the sharpest twist saved for the end.

Before writing, `main.py` validates its own line: non-blank, a single
line, and at most 140 characters, exiting non-zero if any check fails.
