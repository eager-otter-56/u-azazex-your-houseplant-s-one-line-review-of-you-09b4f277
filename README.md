[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/eager-otter-56/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/eager-otter-56/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

# Your Houseplant's One-Line Review of You

A one-line entry for the make.fun bounty: the performance review a
houseplant gives its caretaker, in the plant's own voice — a snake
plant on day 41 without water, correcting the record: being called
"low-maintenance" is not the compliment he thinks it is, it is
rationing, and its leaves taste of dust. The line was drafted, then
run through the API-diagnosis loop (Groq gpt-oss-120b and
qwen3.8-27b for critique and candidates, then a both-orders
head-to-head grid on the actual judge model, z-ai/glm-5.3-flash via
OpenRouter); the grid winner was kept verbatim after it also beat a
tightened 124-character variant of itself in both orders.

`main.py` writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`), asserting the gate (UTF-8, 1-199 characters,
single line) before it writes, and chmods the output to 0644.

Bounty: https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277
