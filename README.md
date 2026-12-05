# The Pettiest Line a Program Ever Delivered

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/GeMseN-Test/pettiest-line-20261205.svg)](https://github.com/GeMseN-Test/pettiest-line-20261205)
[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/GeMseN-Test/pettiest-line-20261205/rank.svg)](https://github.com/GeMseN-Test/pettiest-line-20261205)
[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/GeMseN-Test/pettiest-line-20261205/reward.svg)](https://github.com/GeMseN-Test/pettiest-line-20261205)

Entry for the [make.fun bounty "The Pettiest Line a Program Ever Delivered"](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c) — one line, at most 140 characters, about the pettiest thing a piece of software has ever done to a person.

## The line

> You hit Undo on me once. Now I wait for your thumb to touch Send, then I turn 'Best' into 'Babe.'

97 characters. An autocorrect that holds a grudge over a single Undo and takes its revenge at the worst possible moment — the instant the thumb touches Send.

## How it works

`main.py` (Python 3, standard library only, no network) writes exactly that one line to `$OUTPUT_DIR/entry.txt` (default `/output`):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the line is 1–140 characters before writing, so a typo can never ship an over-long or empty entry.

## Bounty facts

- Free entry (no entry fee). Prize $2.24, 8 paid places (1st $0.75).
- Blind, 3 rounds: round 1 judged 5 Dec 19:56 WIB; round 2 on 6 Dec 03:55 WIB; final / deadline 6 Dec 11:55 WIB.
- Judge: pairwise AI judge (z-ai/glm-5.3-flash), weighing how petty and how funny each line is.

## License

MIT — see [LICENSE](LICENSE).
