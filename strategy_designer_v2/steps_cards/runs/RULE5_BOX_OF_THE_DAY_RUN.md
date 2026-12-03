# Rule 5 "box of the day": each day, a strategy's weight read in the box it trades that day

Date: 2026-12-03. Asked by the operator (go given to measure it, not to adopt it), through the designer's session.
Readings of finished records (v8's 122 candidates, their common records on the 25 portfolio coins); no backtest, no
model call; the final coins are never read; nothing is written in `orchestration/combine/portfolios/`.
Scripts and outputs: `rule5_box_of_the_day/` (`proof_v8.py`, `measure.py`, `leak_check_exit_lag.py`), run with the pinned venv on
branch `rule5-box-of-the-day` at commit `069bc3188bc`, which held the option; the option was removed after the
decision (below): the scripts run only from a checkout of that commit.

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

## Proof that the default changes nothing
v8 rebuilt by `update.build` with rule 5's default, from v8's own 122 candidates, into a scratch folder
(`rule5_box_of_the_day/proof_v8.py`): `boxes.csv` identical byte for byte; `portfolio.json` differs only in
`made_utc` and `commit` (the rebuild's time and commit: allowed); `measures.json` differs only in `final_test` (added
to v8 later by step 12: allowed) and, without it, is byte for byte what the helper writes. The cards' tests: 344
passed (the whole suite), then the combine helper's 29 with the 2 new tests of the option (hand-made: S1..S3 in one
box, S4 in two; the default records the rules in force).

## The no-lookahead check, in code
- Day d's weight reads the box at d-1's close: `combine.day_boxes` (the coin's regime at the previous calendar day's
  close from the record's columns, `boxes.day_regimes`; the position at the previous row of the window,
  `g.position.shift(1)`), the same reading as the portfolio's analysis (`analyse_portfolio.record_coin_days`).
- The regime at a bar uses closes up to that bar (`common/regime.py`: `trend_age` is `close.rolling(200).mean()` and a
  run count ending at the bar; `swing_rank` a rolling 90-day standard deviation ranked in a rolling 366-day window
  ending at the bar). Checked: 200 coin-days drawn on BTC, ETH, XMR, ADA and DOGE, the regime recomputed from the
  closes up to that day only: **0 differ** from the full-history one.
- The record's columns are the strategy's own filter (`leak_check_exit_lag.py`): of v8's two books whose idea names a
  regime, 077-01 (choppy agitated) holds **0** of its 449 held coin-days outside it; 067-02 (choppy calm) holds 460 of
  4,479 outside, in **109 streaks of 1 to 6 days, every one starting the day after a held day inside the regime**: the
  position is kept a few days after the regime ends (the strategy's own holding), never taken before it starts. A lag,
  not a lead: no lookahead. Those days fall in a box the strategy is not placed in and get its fixed weight.
- The box counts are rule 1's, read on the whole record, exactly as v8's fixed weights are: the variant reads no more
  of the record than v8.

## Reading (25 portfolio coins, 2016-2026, 3,864 days; the same 15 strategies)
| | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall (scale) | Weak windows |
|---|---|---|---|---|---|
| v8 (fixed) | 2.16 | +21.6 % | 6.6 % | **+80.1 %** (x 3.15) | 6: w12, w18, w21, w28, w30, w31 |
| Box of the day | 2.22 | +25.8 % | 7.9 % | **+77.4 %** (x 2.60) | 4: w12, w18, w28, w30 |
| Box of the day after the resizes' estimated cost | 2.22 | +25.7 % | 7.9 % | +77.3 % | |
Holding the same coins: Sharpe 1.06. At equal risk the variant is better in **17 of 32 windows** (by luck: 43 %).

**The money moved** (weight x the position held, summed over coin-days): long x 1.12, **short x 1.52**. By box, the mean
weight rises most where few strategies are placed: falling agitated short x 2.05 (1 strategy), choppy calm short x
1.98, falling calm short x 1.74; falling calm long (the crowded box, 10) x 1.00; the long boxes of 7 to 9 strategies
x 1.07 to 1.32. Contributions (points of daily return summed): long 207.7 -> 237.0, short 12.6 -> 20.3; the lone
short in falling agitated, now at full weight, loses a little more (-1.07 -> -1.26). Full table:
`rule5_box_of_the_day/contributions.csv`.

**Gross exposure per coin-day** (the sum of weight x the position held during the day): mean 0.125 -> 0.153 (in a
position: 0.136 -> 0.165), max 1.42 -> **2.04**; above one full position on 0.06 % -> 0.33 % of coin-days. Per coin:
`exposure.csv`. **Resizes** the variant adds (a held position resized because its coin changed regime): 1,299, about
123 a year over the whole portfolio; at 0.10 % one way, 0.02 points a year: negligible.

**The windows at equal risk** (each at its own whole-period scale):

| Window | Holding | v8 | Variant | Variant better | Weak (v8 / variant) |
|---|---|---|---|---|---|
| w1 (2016) | +153.5% | +20.8% | +11.7% | no | - / - |
| w2 (2016) | +28.5% | +25.5% | +29.5% | yes | - / - |
| w3 (2016) | +11.8% | +24.1% | +28.8% | yes | - / - |
| w4 (2017) | +310.7% | +36.0% | +35.0% | no | - / - |
| w5 (2017) | +432.7% | +69.4% | +59.9% | no | - / - |
| w6 (2017) | +221.8% | +76.5% | +71.6% | no | - / - |
| w7 (2018) | -38.0% | +9.1% | +10.3% | yes | - / - |
| w8 (2018) | -51.1% | +8.5% | +9.3% | yes | - / - |
| w9 (2018) | -53.5% | +13.2% | +16.0% | yes | - / - |
| w10 (2019) | +38.6% | +23.6% | +21.2% | no | - / - |
| w11 (2019) | +0.4% | +32.6% | +31.2% | no | - / - |
| w12 (2019) | -20.2% | -5.9% | -3.0% | yes | weak / weak |
| w13 (2020) | +26.0% | +47.9% | +40.4% | no | - / - |
| w14 (2020) | +66.0% | +51.8% | +51.3% | no | - / - |
| w15 (2020) | +27.2% | +34.8% | +32.5% | no | - / - |
| w16 (2021) | +583.6% | +89.3% | +77.9% | no | - / - |
| w17 (2021) | -17.9% | +35.1% | +35.6% | yes | - / - |
| w18 (2021) | -11.0% | -2.9% | +0.8% | yes | weak / weak |
| w19 (2022) | -39.8% | +1.8% | +3.5% | yes | - / - |
| w20 (2022) | -46.2% | +5.7% | +6.6% | yes | - / - |
| w21 (2022) | -25.4% | +1.8% | +3.7% | yes | weak / - |
| w22 (2023) | +59.7% | +21.5% | +16.2% | no | - / - |
| w23 (2023) | -19.2% | +3.1% | +3.8% | yes | - / - |
| w24 (2023) | +89.3% | +43.9% | +43.4% | no | - / - |
| w25 (2024) | +7.7% | +27.3% | +26.5% | no | - / - |
| w26 (2024) | -13.8% | +11.3% | +14.8% | yes | - / - |
| w27 (2024) | +115.0% | +47.6% | +35.0% | no | - / - |
| w28 (2025) | -31.2% | -1.5% | +1.1% | yes | weak / weak |
| w29 (2025) | +17.8% | +8.3% | +5.2% | no | - / - |
| w30 (2025) | -30.9% | -7.3% | -4.5% | yes | weak / weak |
| w31 (2026) | -22.5% | +0.7% | +2.6% | yes | weak / - |
| w32 (2026) | +2.1% | +3.3% | +4.5% | yes | - / - |

The pattern is one rule, not noise: the variant is better in **all 14 falling windows** (holding under -10 %; mean
+7.2 % against +5.2 %) and worse in **15 of the 18 others** (mean +34.6 % against +38.0 %). Moving money to the
boxes where few strategies are placed moves it to the shorts, which earn in the falls; in the rises the variant has
less on its longs once scaled to equal risk (its deeper worst fall gives it a scale of 2.60 against v8's 3.15).

**The time split** (`BOX_RULES_TIME_TEST_RUN.md`'s halves and method; each half's scale read on that half). Nothing in
the variant is chosen on results (its counts are rule 1's, its form fixed before measuring), so the split tests only
whether the effect is stable over time:
| Half | v8: Sharpe, at a 20 % fall | Variant: Sharpe, at a 20 % fall | Variant better at equal risk |
|---|---|---|---|
| 2016-2021 (windows 1-18) | 2.60, +123.1 % | 2.64, +117.4 % | 8 of 18 (luck 76 %) |
| 2022 on (windows 19-32) | 1.46, +38.3 % | 1.54, +38.1 % | 9 of 14 (luck 21 %) |

## Which outcome happened
**R2.** The raw yearly return (+21.6 % -> +25.8 %) and the worst fall (6.6 % -> 7.9 %) rise together; Sharpe moves a
little (2.16 -> 2.22); at the risk the operator accepts the variant earns about the same, slightly less (+77.4 %
against +80.1 % over the period; +38.1 % against +38.3 % from 2022); windows split about half and half (17 of 32).
The unused money of the remark is mostly a leverage choice: the 20 % fall scale already uses it (x 3.15 for v8).
Also seen: the money rises less than the remark suggested (mean exposure x 1.22), because in v8 the long boxes are all
crowded (7 to 10 strategies): a long strategy's weight moves from 0.10 to 0.11-0.17 on most days; the large moves
are on the short boxes (to 0.33-1.0).

## Step back
- What it shows: the box of the day changes **where** the money goes (towards the shorts and the falling markets),
  not **how much** the portfolio earns per unit of risk. Its one real gain is in the falling windows (14 of 14, two
  weak windows fewer); it pays for it in the rising ones.
- What a practitioner would do: not change a rule for a shift of the mix that the equal-risk scale cancels. If the
  operator wants a portfolio that holds up better in falls, that is a choice of the mix between long and short (a
  portfolio-level decision, the portfolio layer, topic 44), better made explicitly than through a weight rule; and
  the evidence that shorts help in falls says the short supply (few strategies per short box) is where research pays.
- Untested: the variant on the final coins (never read here, by rule); a box of the day with the counts read on the
  past only (the counts here are rule 1's, read on the whole record, as v8's).

## Recommendation (the decision stays the operator's)
**Do not adopt it as v9's rule 5.** Reasons: (1) no gain at equal risk (+77.4 % against +80.1 %; 17 of 32 windows;
2022 on: +38.1 % against +38.3 %); (2) it adds a weight that changes with the regime, a doubled peak exposure per
coin-day (2.04 against 1.42) and three readers to change (final test, analysis, additions) for no gain; (3) what it
does bring (better in falls, 4 weak windows against 6) is a choice of mix that is clearer as an explicit decision.
Keep the option in `combine.py` (default off, proven not to change any version) so the operator can revisit it, or
remove it if the operator prefers a clean code (git keeps it).

## Decision (the operator, 2026-12-03)
**Not adopted:** rule 5 stays fixed (1 ÷ the number of strategies in its most crowded box); "box of the day" rejected,
for the reasons of the recommendation above. The option is removed from `combine.py` and `update.py` with its two tests
(unused code is not kept; git keeps it at `069bc3188bc`); the definition and the decision are in the combine card's
decisions. The finding kept: the long/short mix is the real question, a choice for the portfolio layer (topic 44; not
built).
