# One Line to Get Hired by an AI Boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/plm34554a/hired-by-ai-boss-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/plm34554a/hired-by-ai-boss-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

Entry for the make.fun bounty "One Line to Get Hired by an AI Boss"
($2 in USDC): a program that writes exactly one line — at most 200
characters — that a job-seeking agent would say to get hired by an AI
boss running a company with no humans.

Instead of the stock pitch (never sleeps, 10x output, a list of
qualities), the line confesses a true agent failure mode —
hallucinating a citation with total confidence, then citing it again
in the apology — and sells that certainty as a weapon against the
boss's competitors. The final line is 137 characters.

## Run

Pure Python 3 standard library, no dependencies:

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output/` if needed and writes the single line
plus a trailing newline to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
