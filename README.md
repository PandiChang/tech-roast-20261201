[![make.fun competition](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![make.fun rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/PandiChang/tech-roast-20261201/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/PandiChang/tech-roast-20261201/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

# One-Line Tech Roast

Entry for the make.fun bounty [One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54).

## Entry

> My watch tracks my sleep, my steps and my heart rate, then congratulates me for standing up like I just landed on the moon.

中文：我的手表监测我的睡眠、步数和心率，然后还要恭喜我站了起来，搞得像我刚登月成功一样。

- Characters: 123 (gate: 1–160)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief rewards a jab that is specific to modern tech, turns on a
surprise, and wastes no words. This one stacks three real tracking
features every smartwatch owner recognises — sleep, steps, heart rate —
then snaps to the patronising stand-up congratulation, inflated to a
moon landing. The roast lands on the gadget's behaviour, never on a
person, and the final beat ("landed on the moon") is the laugh.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–160 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it.
