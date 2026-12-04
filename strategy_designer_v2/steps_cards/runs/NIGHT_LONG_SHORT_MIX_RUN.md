# Night: v8's long/short mix, and why the direction offers no short box

Date: 2026-12-03 to 2026-12-04 (night, unattended), asked by the designer's session for the operator. **Measure
only:** readings of finished records (v8's 15 strategies, their common records on the 25 portfolio coins); no
backtest, no model call, no rule changed, nothing in `trading-bot/`, nothing written in
`orchestration/combine/portfolios/`; the final coins and `final_tests/` are never read. Scripts and outputs:
`night_long_short_mix/`, run with the pinned venv (`/home/user/venv`) on branch `night-measure-long-short-mix`.

## Purpose (written before measuring)
**A. The long/short mix.** Business definition, in plain words: v8 holds 15 strategies; on each coin and day, each
strategy is either long, short or out. **v8's long sleeve** is the part of the portfolio's money made by the
strategies' long positions; **its short sleeve** the part made by their short positions (a strategy that trades both
sides gives to both sleeves). Question: if the short sleeve were run at k times its size (k = 0, 0.5, 1 = v8, 1.5, 2,
3), the long sleeve unchanged, and the whole portfolio then scaled to the risk the operator accepts (a 20 % worst
fall), would it earn more, and would a mix chosen on the first half of the period still be better on the second?
Or is the short sleeve insurance: it pays in falling markets and costs in the others, with no net gain?

**B. Why tonight's direction offered only 5 boxes, all long.** v8's direction (need minus supply on every window,
divided by 1 + failed tries) ranks 5 boxes above 0, all long; the research loop's free slots stayed empty. Read box by
box why each short box scores no money left, and say whether that is the money (the portfolio truly lacks nothing
there) or a property of the definition.

## What is measured (fixed before measuring)
- **A coin-day's side for a strategy**: the sign of its position at the previous close (as the contributions and the
  boxes read it: `analyse_portfolio.record_coin_days`, `prev_position`). Long: its return that day goes to the long
  sleeve; short: to the short sleeve; flat at the previous close (a position opened and maybe closed within the day,
  or costs): to neither, left unscaled, its size reported.
- **The portfolio at mix k**: on each coin-day, the sum over the strategies of weight x (long return + k x short
  return + the rest), then the mean over the coins of that day (rule 6, as `combine.per_coin`); k = 1 must give v8
  exactly (Sharpe 2.161, +80.1 % at a 20 % fall).
- **For each k**: Sharpe, yearly return, worst fall, yearly return at a 20 % worst fall (and its scale), weak windows
  (step 6's rule read on a window, `period.md`), the mean window return at equal risk in the **falling windows**
  (holding below -10 % over the window) and in the others.
- **The time-split guard** (`BOX_RULES_TIME_TEST_RUN.md`'s halves: windows 1 to 18, then 19 to 32): k chosen on the
  first half (the best return at a 20 % fall among the six), judged on the second against k = 1 (v8): the second
  half's Sharpe and return at a 20 % fall, and the windows where the chosen k beats v8 at equal risk, with the luck
  figure (the chance of at least that many wins of 14 by a coin toss). Two readings of the scale on the second half:
  each portfolio's scale read on the second half (as the earlier time tests), and, stricter, the scale read on the
  first half and carried over.
- **B**: for each of the 12 boxes: need, supply, score, failed tries, ranked score (the direction's numbers, from
  `portfolio_analysis/v8/direction.json` and `common/target_box.py`); and beside them, for reading only: the
  market's mean return in the box (the sign of the drift), the money a perfect short or long would have taken there
  (the sum of the coin-days' falls, or rises), and what the short sleeve earned there.

## Expected outcomes (written before measuring)
| # | Outcome | Meaning | Recommendation it leads to |
|---|---|---|---|
| A1 | a k other than 1 gives a clearly higher return at a 20 % fall on the whole period, and the k chosen on the first half beats v8 on the second in clearly more than half the windows (luck under 10 %), with a higher second-half return at a 20 % fall | a fixed mix other than v8's holds across time | propose that mix to the operator, as a portfolio-level choice (topic 44), judged once more on data not used |
| A2 | larger k: better falling windows, worse others; the return at a 20 % fall about flat, or the chosen k not holding on the second half (windows about half and half, or luck above 10 %) | the short sleeve is insurance: it pays in falls and costs otherwise; no net gain at equal risk | none (v8's mix stays); say what insurance costs, for the operator's choice |
| A3 | k = 1 about the best already, the curve flat around it | v8's mix is already about right | none |
Expected whatever the outcome: the falling windows' mean rises with k (RULE5's finding: the shorts paid in every
falling window), the others' falls; k = 0 (long only) has more weak windows than v8.

| # | Outcome for B | Meaning |
|---|---|---|
| B1 | a short box's need is minus the long box's need of the same regime, so it is negative wherever the coins drifted up there over every window; a short sleeve that earns there (supply above need) shows the need is not the money a short strategy can take | a property of the definition: the need is a passive benchmark (a full position held on every day of the box), not the money left to a strategy that picks its days |
| B2 | the short boxes' need is near the money a short could take, and the portfolio takes it | the money: nothing is lacking on the short side |
Expected: B1 (by construction need(short) = -need(long) in each regime; the drift is up in every regime but falling
calm, `direction.md`).

## Proof the measure reads v8 as it is
- k = 1 gives v8's daily returns exactly (largest difference 7e-18 over 3,864 days; Sharpe 2.161, +80.1 % at a 20 %
  fall, the same 6 weak windows as `portfolio_analysis/v8/analysis.md`). The coins read: the 25 portfolio coins, the
  same list as v8's `measures.json`.
- First half / second half at k = 1: Sharpe 2.60 and +123.1 %, 1.46 and +38.3 % at a 20 % fall: the same as
  `RULE5_BOX_OF_THE_DAY_RUN.md`'s time split of v8.
- **A slip, recorded:** the first run of the check called `combine.portfolio` without the common records' folder, so
  it read v8's strategies' **research** records (which hold other coins, UNI among them, a coin of the current final
  group); only a difference of returns was printed, nothing was kept or used, and the check was rerun on the common
  records. No number in this file comes from those records. The final tests' folder was never read.

## Reading A: the long/short mix (25 portfolio coins, 2016-2026, 3,864 days, v8's 15 strategies)
**The two sleeves** (points: sums of daily contributions, `contribution.md`; falling windows: holding below -10 %
over the window, 14 of 32: w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31):
| Sleeve | Points, every window | Falling windows | The other 18 | Sharpe alone | Strategy-coin-days |
|---|---|---|---|---|---|
| Long | +207.7 | -1.0 | +208.7 | 2.06 | 89,778 |
| Short | +12.6 | **+29.8** | **-17.2** | 0.35 | 30,744 |
| Flat at the previous close (costs, positions opened in the day; not scaled) | -8.7 | -5.5 | -3.2 | | 562,896 |
The two sleeves' daily returns: correlation **-0.29**.

**The mix** (each portfolio at its own scale for a 20 % worst fall: equal risk; the window means at that scale):
| k (short sleeve x k) | Sharpe | Yearly | Worst fall | **Yearly at a 20 % fall** (scale) | Weak windows | Falling windows, mean | Other windows, mean |
|---|---|---|---|---|---|---|---|
| 0 (long only) | 1.95 | +20.1 % | 9.4 % | +47.3 % (x 2.18) | 11 | -1.0 % | +27.8 % |
| 0.5 | 2.09 | +20.9 % | 6.8 % | +74.9 % (x 3.10) | 9 | +1.8 % | +39.3 % |
| **1 (v8)** | **2.16** | +21.6 % | 6.6 % | **+80.1 %** (x 3.15) | 6 | +5.2 % | +38.0 % |
| 1.5 | 2.16 | +22.3 % | 7.1 % | +75.3 % (x 2.91) | 5 | +7.9 % | +32.8 % |
| 2 | 2.10 | +23.0 % | 8.0 % | +64.7 % (x 2.51) | 2 (w12, w30) | +9.5 % | +26.2 % |
| 3 | 1.88 | +24.2 % | 10.5 % | +50.2 % (x 1.94) | 3 (w29, w30, w32) | +11.5 % | +17.6 % |
On a finer grid (`mix.csv`, steps of 0.25): the top is **k = 1.25**, Sharpe 2.17, +81.5 % at a 20 % fall (v8 +80.1 %):
a flat top around v8's mix.

**Against v8, window by window at equal risk:** k = 1.5, 2 and 3 are better in **13 of the 14 falling windows** (all
but w17) and in **0 of the 18 others**; k = 0.5 is better in 0 falling windows and 13 others. One rule, no noise: more
short money is insurance bought in the rising windows.

**The time split** (windows 1-18 then 19-32, as `BOX_RULES_TIME_TEST_RUN.md`; k chosen on the first half by the
yearly return at a 20 % fall):
| k | First half: Sharpe, at a 20 % fall | Second half: Sharpe, at a 20 % fall (its own scale) | at the first half's scale (its fall) | Beats v8 on the second half, windows of 14 (luck) |
|---|---|---|---|---|
| 0 | 2.45, +90.5 % | 1.15, +25.8 % | +24.3 % (18.9 %) | 2 (100 %) |
| 0.5 | 2.55, +117.0 % | 1.34, +34.2 % | +32.6 % (19.1 %) | 4 (97 %) |
| **1 (v8)** | **2.60, +123.1 %** (chosen) | **1.46, +38.3 %** | **+36.7 %** (19.2 %) | - |
| 1.5 | 2.58, +113.0 % | 1.49, +37.1 % | +36.5 % (19.7 %) | 8 (40 %) |
| 2 | 2.52, +94.3 % | 1.45, +34.8 % | +33.2 % (19.2 %) | 8 (40 %) |
| 3 | 2.29, +70.0 % | 1.28, +30.9 % | +28.1 % (18.4 %) | 8 (40 %) |
The first half chooses **k = 1, v8's own mix**; on the second half v8 still has the best return at a 20 % fall of the
six (both readings of the scale). k = 1.5 has a slightly higher second-half Sharpe (1.49 against 1.46) and wins 8 of
14 windows, which a coin toss gives 40 % of the time; it earns less at equal risk.

**Which outcome happened: A3, with A2's shape on either side.** v8's mix is about the best one, on the whole period
(flat top at k 1 to 1.25) and across time (chosen by the first half, still first on the second). The short sleeve
is **not** pure insurance at v8's size: from long only (k = 0) to v8, the return at a 20 % fall goes from +47.3 % to
+80.1 % and the weak windows from 11 to 6, because the shorts earn when the longs lose (correlation -0.29) and so
let the whole portfolio be scaled up. **Past v8's size it becomes insurance**: every falling window better, every
other window worse, a net loss at equal risk (+75.3 % at k 1.5, +64.7 % at k 2).

Windows at equal risk, each mix at its own whole-period scale (`windows.csv`):

| Window | Holding | k 0 | k 0.5 | **k 1 (v8)** | k 1.5 | k 2 | k 3 | Falling |
|---|---|---|---|---|---|---|---|---|
| w1 | +153.5% | +18.6% | +23.7% | **+20.8%** | +16.1% | +11.2% | +4.9% |  |
| w2 | +28.5% | +18.7% | +26.0% | **+25.5%** | +22.6% | +18.6% | +13.2% |  |
| w3 | +11.8% | +13.9% | +21.9% | **+24.1%** | +23.8% | +21.6% | +18.4% |  |
| w4 | +310.7% | +36.4% | +44.0% | **+36.0%** | +25.9% | +16.5% | +4.7% |  |
| w5 | +432.7% | +52.3% | +74.3% | **+69.4%** | +57.0% | +43.0% | +25.6% |  |
| w6 | +221.8% | +51.6% | +77.0% | **+76.5%** | +67.2% | +54.2% | +37.6% |  |
| w7 | -38.0% | +3.2% | +6.6% | **+9.1%** | +10.7% | +11.1% | +11.4% | yes |
| w8 | -51.1% | -3.1% | +1.8% | **+8.5%** | +14.1% | +17.6% | +22.1% | yes |
| w9 | -53.5% | -5.1% | +2.5% | **+13.2%** | +22.6% | +28.7% | +36.8% | yes |
| w10 | +38.6% | +17.3% | +24.0% | **+23.6%** | +21.1% | +17.4% | +12.5% |  |
| w11 | +0.4% | +19.0% | +29.5% | **+32.6%** | +32.3% | +29.4% | +25.1% |  |
| w12 | -20.2% | -8.2% | -8.6% | **-5.9%** | -2.9% | -0.2% | +3.3% | yes |
| w13 | +26.0% | +26.0% | +42.5% | **+47.9%** | +47.8% | +43.5% | +37.2% |  |
| w14 | +66.0% | +38.3% | +54.1% | **+51.8%** | +44.2% | +34.9% | +22.7% |  |
| w15 | +27.2% | +28.6% | +37.7% | **+34.8%** | +28.8% | +22.1% | +13.1% |  |
| w16 | +583.6% | +60.5% | +91.0% | **+89.3%** | +77.1% | +61.1% | +41.1% |  |
| w17 | -17.9% | +23.7% | +34.6% | **+35.1%** | +31.9% | +26.8% | +19.8% | yes |
| w18 | -11.0% | -6.3% | -6.0% | **-2.9%** | +0.4% | +3.0% | +6.4% | yes |
| w19 | -39.8% | -4.2% | -2.1% | **+1.8%** | +5.4% | +7.9% | +11.2% | yes |
| w20 | -46.2% | -3.8% | +0.1% | **+5.7%** | +10.4% | +13.4% | +17.2% | yes |
| w21 | -25.4% | +0.2% | +0.8% | **+1.8%** | +2.8% | +3.3% | +3.7% | yes |
| w22 | +59.7% | +16.9% | +22.7% | **+21.5%** | +18.2% | +14.3% | +9.0% |  |
| w23 | -19.2% | -1.3% | +0.6% | **+3.1%** | +5.1% | +6.3% | +7.8% | yes |
| w24 | +89.3% | +31.3% | +44.7% | **+43.9%** | +38.3% | +30.9% | +21.1% |  |
| w25 | +7.7% | +18.0% | +26.4% | **+27.3%** | +25.5% | +22.1% | +17.2% |  |
| w26 | -13.8% | +2.6% | +7.3% | **+11.3%** | +13.9% | +14.8% | +15.7% | yes |
| w27 | +115.0% | +41.4% | +54.4% | **+47.6%** | +36.6% | +25.5% | +11.7% |  |
| w28 | -31.2% | -3.9% | -3.5% | **-1.5%** | +0.4% | +1.9% | +3.8% | yes |
| w29 | +17.8% | +9.0% | +10.4% | **+8.3%** | +5.6% | +3.1% | -0.2% |  |
| w30 | -30.9% | -6.7% | -8.3% | **-7.3%** | -5.7% | -4.1% | -1.9% | yes |
| w31 | -22.5% | -1.7% | -0.9% | **+0.7%** | +2.1% | +3.0% | +4.2% | yes |
| w32 | +2.1% | +2.4% | +3.3% | **+3.3%** | +3.1% | +2.6% | +1.9% |  |

## Reading B: why the direction offered 5 boxes, all long
What the loop did (`orchestration/research_loop/loop20261203b_campaign/journal.jsonl`): at 13:16 UTC it launched 5
runs on the 5 boxes ranked above 0 (choppy agitated, choppy calm, rising agitated, falling agitated, rising calm: all
long); its 3 other slots stayed free at every tick ("no box left with money that no held slot searches"). The 7 other
boxes rank at 0 or below. v8's twelve boxes (`night_long_short_mix/direction_boxes.csv`; need, supply and score from
`portfolio_analysis/v8/direction.json`; failed tries read tonight with v8's candidates, as `target_box.failed_tries`
counts them; points on every window, a coin-day counted as a contribution is: divided by the day's coins):

| Box | Need | Supply | Score | Failed tries | Ranked | Coins' mean, bps a day | Up days | A perfect position on the side (points) | Need, falling windows / others | Why no money is left (short boxes) |
|---|---|---|---|---|---|---|---|---|---|---|
| choppy agitated long | +77.1 | +20.0 | +57.1 | 0 | +57.06 | +15.6 | 50 % | 423 | -12.0 / +89.1 | |
| falling agitated long | +72.7 | +6.0 | +66.7 | 2 | +22.23 | +19.7 | 50 % | 512 | +25.7 / +47.0 | |
| rising agitated long | +200.5 | +33.9 | +166.6 | 27 | +5.95 | +13.9 | 49 % | 1,232 | -63.9 / +264.4 | |
| rising calm long | +105.1 | +39.5 | +65.6 | 30 | +2.12 | +11.6 | 51 % | 643 | -14.7 / +119.8 | |
| choppy calm long | +50.2 | +21.4 | +28.9 | 26 | +1.07 | +17.3 | 51 % | 631 | -47.4 / +97.6 | |
| falling calm short | +1.1 | +11.0 | -9.9 | 40 | -0.24 | -0.5 | 49 % | 1,178 | +149.2 / -148.1 | the one regime whose coins drifted down, by +1.1 points of the 1,178 a perfect short could take; v8's shorts already take +11.0 there, ten times the need |
| falling calm long | -1.1 | +21.5 | -22.7 | 16 | -1.33 | -0.5 | 49 % | 1,177 | -149.2 / +148.1 | |
| choppy calm short | -50.2 | +1.4 | -51.6 | 22 | -2.24 | +17.3 | 51 % | 580 | +47.4 / -97.6 | the coins rose there (+17 bps a day): a full short lost 50 points |
| falling agitated short | -72.7 | -1.1 | -71.6 | 26 | -2.65 | +19.7 | 50 % | 439 | -25.7 / -47.0 | the coins rose there (+20 bps), even in the falling windows |
| choppy agitated short | -77.1 | -0.8 | -76.3 | 20 | -3.64 | +15.6 | 50 % | 346 | +12.0 / -89.1 | the coins rose there (+16 bps) |
| rising calm short | -105.1 | -0.7 | -104.5 | 22 | -4.54 | +11.6 | 51 % | 537 | +14.7 / -119.8 | the coins rose there (+12 bps) |
| rising agitated short | -200.5 | -1.1 | -199.4 | 26 | -7.39 | +13.9 | 49 % | 1,032 | +63.9 / -264.4 | the coins rose there (+14 bps) |

**What the table shows.**
1. **In each regime the short box's need is exactly minus the long box's** (the same coin-days, the sign of the side).
   So at most one side of a regime can show money left, and it is the side of the regime's drift over every window.
   The coins drifted up in 5 of the 6 regimes (+12 to +20 bps a day) and almost not at all in falling calm (-0.5 bps):
   **five short boxes start below zero whatever the portfolio does; the sixth starts at +1.1 points.**
2. **The need is the drift, not the money there is to take.** Every box is a coin toss day by day (49 to 51 % up
   days); a position that picked its days could take 350 to 1,230 points on either side. The need keeps only the net:
   falling calm long and short each see 1,177 to 1,178 points of perfect-side money and a need of -1.1 / +1.1.
   A strategy that picks days beats it easily: v8's short sleeve took +11.0 in falling calm short against a need of
   +1.1, so the box scores -9.9: it reads "the benchmark is beaten", not "nothing left".
3. **The money for shorts is in the falling windows, and cancelled by the rest.** On the 14 falling windows a full
   short made +149.2 points in falling calm, +63.9 in rising agitated, +47.4 in choppy calm; over every window those
   turn negative. Reading on every window (the operator's decision of 2026-12-03) is what cancels them.
4. **The failed tries are not the cause:** dividing never changes a sign. The short boxes carry 20 to 40 failed tries
   each (tonight's and the earlier nights' short ideas), so even a positive score would rank low.

**Which outcome happened: B1, a property of the definition**, with one part that is the money:
- *The definition:* need = a full position held on every day of the box. For a box, need(short) = -need(long), so
  while crypto drifts up the direction can recommend a short box only in a regime with a downward drift over the whole
  data (today: falling calm, +1.1 points, already beaten). It is blind to money a short strategy takes by choosing its
  days, which is the only way shorts have ever paid here (`SHORT_IDEAS_PICTURE_RUN.md`: 0 of 116 short ideas paid
  outside a falling regime).
- *The money:* for **more of the same shorts**, the portfolio truly lacks nothing: question A shows v8's short sleeve
  is already at about its best size at equal risk (k 1 to 1.25), first half and second half. Whether a **new** short
  strategy, unlike v8's, would add money is not measured by the direction and was not measured here.

## Step back
- What the night shows: v8's long/short mix is already about right, by a fixed rule (1 ÷ n weights), not by a choice
  on results; doubling the shorts buys protection in falls (13 of 14 falling windows better) at a net cost at equal
  risk. And the direction cannot point at a short box while the coins drift up, by construction: its "no money left"
  on the short side means "a passive short loses", not "a short strategy cannot add".
- What a practitioner would do: keep the mix; judge a short (or any hedge) by what it adds to the whole portfolio at
  equal risk, not by its own box's benchmark. That is what `addition.py` already does for a run (A8): it is the
  measure that can tell whether a new short adds, and the direction is not.

## Recommendations (to propose to the operator; nothing changed tonight)
- **A: none.** Keep v8's mix (rule 5's weights as they are). No fixed mix other than v8's holds out of sample: the
  first half chooses v8's own, and v8 is still first on the second half (+38.3 % at a 20 % fall against +37.1 % for
  1.5 x shorts, 8 of 14 windows, luck 40 %). If the operator wants a portfolio that holds up better in falls, the cost
  is known: 1.5 x shorts gives 13 of 14 falling windows better and 5 weak windows (6), for -5 points a year at a 20 %
  fall over the period (+75.3 % against +80.1 %); 2 x gives 2 weak windows for -15 points.
- **B: one sentence in `common/direction.md`, for the operator's go:** "need(short) = -need(long) in each regime: the
  direction recommends a short box only where the coins drifted down over every window; research on shorts is the
  operator's explicit box, judged by what it adds to the portfolio (`combine/helper/addition.py`)." So no one reads
  the empty slots as "the portfolio lacks nothing on the short side". No change to the score: the rule was chosen on
  2026-12-03 knowing that short boxes come back only where a full short made money (the 93 short ideas of the weak
  windows' direction paid 0).

## The cards' tests
The whole suite on the pinned venv after the night's files: **343 passed** (no file under a step or function changed).

## Not done, untested
- No backtest: the mix scales each short position's daily return; a real run at k x the short size would also scale
  its costs (already inside the returns, so scaled with them) but not change its trades: equal to the measure.
- Leverage costs above scale 1 are not counted (as the 20 % fall measure everywhere).
- v9 to v11 were built after v8 (v9 with v8's measures, v10 and v11 with 16 strategies); the question was asked on v8
  and only v8 was measured.
