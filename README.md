[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/afox63375-maker/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/afox63375-maker/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

# Your Houseplant's One-Line Review of You

A one-line review written in the houseplant's own voice, judging its human: the plant has one job (look alive), the owner has one job (keep it alive), and somehow the plant is the only one of the two doing overtime. Honest about the neglect, with the joke landing on the last clause.

## The review

> I have one job — look alive — and he has one job — keep me alive — and somehow I'm the only one of us here doing overtime.

122 characters, one line, no trailing newline.

## How to run

Python 3.13 standard library only — no dependencies, no network access.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` validates the line before writing (1–199 characters, exactly one line, non-blank, no leading/trailing whitespace, no control characters, valid UTF-8) and re-validates the file after writing, raising an error if any check fails. Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.
