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

## Reading (25 portfolio coins, 3,864 days; first half windows 1-18, 2,174 days; second half windows 19-32, 1,690 days)
**The rebuild is exact:** v8 and v10 rebuilt here from their own candidates give their stored strategies and weights,
and their measures as built (v8: Sharpe 2.161, +80.1 % at a 20 % fall; v10: 2.154, +78.7 %).

**1. Leave-one-out: how many strategies cost the portfolio** (`loo_v8.csv`, `loo_v10.csv`; gain in points a year at a 20 % fall)
| | Cost it, whole period | Cost it, first half | Cost it, second half | Gains, first half against second (rank correlation) | Costing on the first half, still costing on the second |
|---|---|---|---|---|---|
| v8 (15) | 2 | 4 | 8 | -0.07 (p 0.80) | 1 of 4 |
| v10 (16) | 6 | 7 | 7 | +0.01 (p 0.97) | 4 of 7 |
Example: 018-05 (hourly plunge) adds +17.0 points on the first half and costs -2.7 on the second; 074-01 (run-break
fade) +7.0 then -3.8; 011-01 (weekend rise) -5.4 then +3.4. Only 030-03 costs on both halves in both versions (v10:
-11.7 then -0.8). A strategy's gain on one half says nothing about its gain on the other.

**2. Greedy** (remove the strategy whose removal gains most, while a removal gains):
| | Whole period: removed, books after | First half: removed, books after |
|---|---|---|
| v8 | 3 (030-03, 001-01, 026-03; rule 4 lets a related one in each time), 15 | 7, 10 |
| v10 | 4 (030-03, 031-01.g1.d1, 001-01, 026-03), 16 | 8 (103-02 among them), 11 |

**3. The guard: the first half's choice judged on the second half** (each portfolio at its own scale read on the
second half; 14 windows)
| Choice | Second half at a 20 % fall: rule set, chosen | Sharpe: rule set, chosen | Chosen beats the rule set in | Luck |
|---|---|---|---|---|
| v8, leave-one-out on the first half (4 removed) | +38.3 %, **+31.5 %** | 1.46, 1.32 | **3 of 14** | 99 % |
| v8, greedy on the first half (7 removed) | +38.3 %, +38.7 % | 1.46, 1.41 | 6 of 14 | 79 % |
| v10, leave-one-out on the first half (7 removed) | +39.5 %, **+35.3 %** | 1.47, 1.33 | **4 of 14** | 97 % |
| v10, greedy on the first half (8 removed) | +39.5 %, **+34.6 %** | 1.47, 1.38 | 5 of 14 | 91 % |
| v8, greedy on the whole period (saw the second half: not a fair test) | +38.3 %, +40.9 % | 1.46, 1.51 | 8 of 14 | 40 % |
| v10, greedy on the whole period (idem) | +39.5 %, +42.2 % | 1.47, 1.51 | 8 of 14 | 40 % |
Luck: the chance of beating it in that many windows or more by a coin toss. Even the greedy that saw the second half
beats the rule set there in only 8 of 14.

**4. The case that raised the question: 103-02** (`v8_vs_v10.json`; v10 = v8's set plus 103-02, by the rules)
| Period | v8 at a 20 % fall | v10 at a 20 % fall | v10 better in |
|---|---|---|---|
| Whole | +80.1 % | +78.7 % | 11 of 32 windows |
| First half | +123.1 % | +119.0 % | 2 of 18 |
| **Second half** | +38.3 % | **+39.5 %** | **9 of 14** (luck 21 %) |
A gain test read on the first half would have refused 103-02 (and greedy on the first half removes it); on the
second half its admission helped. Note on the definition: "v10 without 103-02" by the rules is not v8: rule 4 then
admits its relative 103-02.g1.d1.b1.g2 (turned away as related to it), so leave-one-out gives 103-02 a gain of +2.8
points (against that relative), while v10 against v8 is -1.4. The gain depends on what would take the place.

## Which outcome happened
**G1, leaning to G3.** Strategies do cost the portfolio on the whole period (2 of 15 in v8, 6 of 16 in v10), but which
ones changes from one half to the other (rank correlation of the gains about 0), and every choice made on the first
half is worse than the rule-admitted set on the second half at equal risk (3 to 6 of 14 windows; -4.2 to -6.8 points
a year at a 20 % fall, except v8's greedy, +0.4 points but 6 of 14 windows and a lower Sharpe). The case of v10 points
the same way: its loss against v8 is on the first half; on the second it gains.

## Step back
- What it shows: a strategy's contribution to the portfolio, at 1 ÷ 10 of the money, is dominated by noise; its sign
  does not persist across time. A test "does the portfolio get better with it?" reads that noise and removes
  strategies that later pay (018-05, 074-01 earn most on the first half and cost on the second; 011-01 the reverse).
- The v10 question: -1.4 points a year at equal risk over 2016-2026 is not a sign that the rules let a bad strategy
  in; on the most recent half the admission helped.
- What a practitioner would do: keep admission by rules that read whether a strategy is real and earns in its boxes
  (rules 1 to 4), and let the diversification work; not select the set on its combined in-sample result.
- Untested: the same on the final coins (never read, by rule); a gain test with a margin (refuse only when the cost is
  large): the largest first-half costs (030-03 -11.7, 011-01 -5.4 in v10) did not persist either (-0.8, +3.4), so a
  margin is unlikely to change the reading; the candidates outside the versions (the test asks only about removing
  admitted strategies, as the question did).

## Recommendation
**No rule.** An admission gain test would fit noise: chosen on 2016-2021, it does worse on 2022 onwards than the rules
as they are, in both versions and both forms (leave-one-out and greedy), and it would have refused the very strategy
(103-02) that helped on the second half. Rules 1 to 6 stay as they are; this run is the record against a future
proposal of the same kind. A version that is slightly worse than the one before at equal risk is to be read as noise
unless it holds on data not used.

## Files
`night_admission_gain/`: `measure.py` (leave-one-out, greedy, the time split; `output.txt` its printout),
`result_v8.json`, `result_v10.json` (every number above, the greedy paths, the windows), `loo_v8.csv`, `loo_v10.csv`,
`v8_vs_v10.py` and `v8_vs_v10.json` (the 103-02 case). Run with `/home/user/venv/bin/python` from
`strategy_designer_v2/steps_cards/`.

The cards' tests: 343 passed (`pytest -q strategy_designer_v2/steps_cards`, pinned venv). Nothing was refused by a
permission check. The run file `RULE5_BOX_OF_THE_DAY_RUN.md` named in the brief is not on the working branch; it was
read from branch `rule5-box-of-the-day` (its method of equal-risk windows is the one used here).
