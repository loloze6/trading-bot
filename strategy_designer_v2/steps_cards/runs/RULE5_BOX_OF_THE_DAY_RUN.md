# Rule 5 "box of the day": each day, a strategy's weight read in the box it trades that day

Date: 2026-12-03. Asked by the operator (go given to measure it, not to adopt it), through the designer's session.
Readings of finished records (v8's 122 candidates, their common records on the 25 portfolio coins); no backtest, no
model call; the final coins are never read; nothing is written in `orchestration/combine/portfolios/`.
Scripts and outputs: `rule5_box_of_the_day/` (`proof_v8.py`, `measure.py`), run with the pinned venv on branch
`rule5-box-of-the-day`.

## Purpose
The operator's remark: today rule 5 gives each strategy one weight, 1 / the number of strategies in its most crowded
box, on every day. In v8, 12 of 15 strategies touch "falling calm long" (10 strategies), so they run at 0.1 every
day, even on days of a box where they are few or alone; the rest of the coin's money is unused. The proposed rule,
"box of the day": on each coin-day, a strategy's weight is 1 / the number of portfolio strategies placed in the box it
trades that day. Question: **with the same strategies (rules 1 to 4 as v8), does "box of the day" give a better
portfolio than v8's fixed weights, at equal risk, and does it hold on the second half of the period?**

## What is measured (fixed before measuring)
v8 (rule 5 fixed) and the variant (rule 5 "box of the day"), the same 15 strategies: Sharpe, yearly return, worst
fall, yearly return at a 20 % worst fall (each portfolio at its own scale: equal risk), weak windows, the windows'
table at equal risk, the contributions by box and side, the money in a position by side, the gross exposure per coin
and day (max and mean), the resizes the variant adds (a held position resized when its coin changes regime) and their
estimated cost; then the time split of `BOX_RULES_TIME_TEST_RUN.md` (windows 1 to 18 and 19 on, each half's scale
read on that half).

## Expected outcomes (written before the variant's numbers were read)
A portfolio's returns scale with its weights; "return at a 20 % fall" already scales the whole portfolio up to the
risk the operator accepts. So more money in itself is not a gain at equal risk: the variant gains only if it moves
money towards the boxes where the strategies earn more per unit of risk (the boxes where they are few), and loses if
those are noisier.
| # | Outcome | Meaning | Recommendation it leads to |
|---|---|---|---|
| R1 | Sharpe and the return at a 20 % fall up, the variant better at equal risk in clearly more than half the windows, and the same on 2022 on | moving the money to the box of the day earns more per unit of risk, across time | adopt as v9's rule 5 (the operator's go) |
| R2 | the raw yearly return and the worst fall up together; Sharpe and the return at a 20 % fall about the same (within a few points; windows about half and half) | the remark uses more capital, which the equal-risk scale already does: the unused money is a leverage choice, not a lost gain | not adopt (no gain for a daily-changing weight) |
| R3 | Sharpe and the return at a 20 % fall down | the money moved to the lone strategies is noisier than the crowded boxes | not adopt |
Also expected whatever the outcome: more money in the short boxes (1 to 5 strategies each in v8, against 6 to 10 for
the long boxes other than "choppy agitated long"), a higher gross exposure per coin-day, and a few resizes a year per
strategy (a coin changes regime about 6 times a year per element).
