# self-incriminating-bug-line

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/oxrhein/self-incriminating-bug-line/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/oxrhein/self-incriminating-bug-line/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam": a tiny stdlib-only Python program that writes one funny bug-report subject line in which the reporter is obviously the one at fault to `entry.txt`, within the 200-character cap.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bug-line-out python3 main.py
cat /tmp/bug-line-out/entry.txt
```

The output directory defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is not set.
