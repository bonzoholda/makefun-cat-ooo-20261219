# Cat's Out-of-Office

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/bonzoholda/makefun-cat-ooo-20261219/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/bonzoholda/makefun-cat-ooo-20261219/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

One line of text: the out-of-office auto-reply a cat sets up while
its human is on vacation. The cat is in charge now, inbox triage
is by warmth, and the response time is never.

## How it works

`main.py` (Python standard library only) writes the line to
`/output/entry.txt`, inside the 1-200 character, single-line gate,
and asserts both rules before writing. Every run produces
byte-for-byte the same text.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
