# Admission gain: would a test "does the portfolio get better with it?" help? (night of 2026-12-03; written before the measure)

Date: 2026-12-03, overnight, asked by the designer's session. MEASURE ONLY: readings of finished records (the common
records on the 25 portfolio coins); no backtest, no model call, no rule changed, nothing in `trading-bot/`, nothing
written in `orchestration/combine/portfolios/`, the final coins never read. Scripts and outputs:
`night_admission_gain/`, run with the pinned venv (`/home/user/venv`) on branch `night-measure-admission-gain`.

## Why
The research loop's first portfolio change, v10, added one strategy to v8's 15
(`loop20261203b_r02_run__103-02.g1.d1.b1`, choppy calm long) and the portfolio got slightly worse at equal risk:
+78.7 % a year at a 20 % worst fall against +80.1 %; Sharpe 2.154 against 2.161. Rules 1 to 4 admit any candidate that
passes them; none asks whether the portfolio gets better. Question: **would an admission gain test help, or would it
fit noise?**

## The words (business definition first)
- **A strategy's gain to the portfolio:** the portfolio's yearly return at equal risk **with** it, minus the same
  **without** it. "At equal risk": each portfolio's daily returns multiplied by its own scale k so that its worst fall
  is 20 % over the period judged (the card's "return at the risk the operator accepts", `update.at_fall`). A negative
  gain: the strategy **costs** the portfolio.
- **"Without it", all else by rules 1 to 6:** the portfolio rebuilt by the rules in force (`update.select`, rules 1, 2,
  4, 5; rule 3 dropped) from the same candidate list less that strategy, then rule 6's daily return. So the weights of
  the others are recomputed (rule 5: a box with one strategy fewer gives its others more), and rule 4 may let in a
  candidate that was turned away as related to the removed one (the rules decide, not the measure).
- **Held fixed:** the candidate list (the version's own `candidates`, less the strategy removed), the rules and their
  numbers (10 %, 0.6, 365 days, 1 ÷ n), the records (each candidate's common record on the 25 portfolio coins, the
  windows of `research_2016.json`, costs as in the records), the measure (yearly return at a 20 % worst fall), the
  days (each portfolio's own days, as `update.measure`).
- **Leave-one-out:** each strategy of the version removed in turn, one at a time.
- **Greedy:** start from the rule-admitted set; remove the strategy whose removal gains most; repeat from the new set
  while a removal gains (a removed strategy stays removed: it leaves the candidate list).
- **The time split** (`BOX_RULES_TIME_TEST_RUN.md`'s halves): first half windows 1 to 18 (2016-2021), second half
  windows 19 on (2022-2026). A choice made on the first half (leave-one-out: remove every strategy whose removal gains
  on the first half; greedy on the first half) is judged on the second half against the rule-admitted set: each
  portfolio at its own scale read on the second half; each window's return at that scale compared; "beats in b of n
  windows", luck = the chance of b or more of n by a coin toss (binomial, p = 0.5), as BOX_RULES_TIME_TEST_RUN.

## What is measured (fixed before measuring)
On v8 (15 strategies, 122 candidates) and v10 (16, 126 candidates; v11 has the same 16 strategies and weights):
1. The whole period: the version's measures as built (to check the rebuild gives its numbers); for each strategy, its
   gain (leave-one-out); how many cost the portfolio; the greedy path (each removal and its gain) and its final set.
2. The time split: the same leave-one-out and greedy made on the first half only; their sets judged on the second
   half against the rule-admitted set (Sharpe, yearly, worst fall, yearly at a 20 % fall, windows beaten, luck).
3. The case that raised the question: 103-02's gain on the first half and on the second half (would a gain test on
   the first half have refused it, and would that have been right on the second?).

## Expected outcomes (written before the numbers)
| # | Outcome | Meaning | Recommendation it leads to |
|---|---|---|---|
| G1 | Some strategies cost the portfolio on the whole period, but the set chosen on the first half does **not** beat the rule-admitted set on the second half (about half the windows, luck above 20 %, headline measures about the same) | the whole-period gains and costs are noise of the sample: a gain test would fit it | no rule; the rules as they are |
| G2 | The set chosen on the first half beats the rule-admitted set on the second half in clearly most windows (luck at or under 5 %) and on the return at a 20 % fall | a strategy's cost to the portfolio persists across time: the gain test carries | propose an admission gain test to the operator (its form fixed before, judged on data not used to choose) |
| G3 | The set chosen on the first half is **worse** on the second half (beaten in most windows) | the test removes strategies that later pay: fitting noise that harms | no rule; the record of why kept against a future proposal |
What we expect most: **G1**. The gains of single strategies at 1 ÷ 10 weight are small (v10 against v8: -1.4 points
a year at equal risk), and the earlier time test found that choices of single boxes per strategy (option B) did not
carry; leave-one-out on 15 strategies is a choice among 15 noisy numbers.

## Reading
(to be written after the measure)
