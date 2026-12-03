# Short ideas, a picture (2026-12-03): do ideas that trade short pay less often here, and where did the night's short ideas lose? (written before the measure)

**The designer (2026-12-03, after the research loop's first round, campaign `night20261203_campaign`):** a picture,
readings of files only; no backtest, no model call, no change to code or cards; no final coin.

## Purpose
One question: **is the short side structurally harder in this workflow (crypto's upward drift), and were the night's 93
ideas aimed at short boxes really short, and where did they lose?**

Why: the night's 4 runs (r01 rising agitated short, r02 choppy calm short, r03 rising calm short, r04 falling calm
short) tested 93 ideas: 1 confirmed, 0 paying; 70 of 93 with a negative Sharpe. The direction (`common/direction.md`,
by money) sent all four runs to the short side.

## Words (fixed before any number)
- **An idea's side (what its book did):** read from its record. The committed per-window file
  `forecast_distribution.csv` counts the bars by forecast bin, every coin and window. **A short bar** has a forecast at
  or under -5, **a long bar** above +5 (the bins cut at 0 put the flat bars and small shorts in one bin, so both sides
  are cut at 5 to stay symmetric; positions under 5 forecast points are ignored). **Its short share** = short bars /
  (short + long bars). **Short** when the share is 80 % or more, **long** at 20 % or less, **both** between; **none**
  when the record has no bar beyond ±5.
- **Its declared side:** the register's `side` (`books.json`, confirmed and paying books only) or `target_box.idea_side`
  (the idea's text); shown beside, never in place of, the side read from the record.
- **Tried:** a backtest record and a step 5 verdict (as `portfolio_analysis.tried_ideas` reads them). **Confirmed:**
  step 5 `confirmed`. **Paying:** step 6 status `profitable enough` (the register's `paying`). **In v8:** a strategy of
  `orchestration/combine/portfolios/v8/`.
- **The regime it names:** its plan's regime (`analyse_portfolio.plan_regime`); none when the plan names none.
- **The night's losses by box:** the box of a coin-day is the coin's regime at the previous close x the side of the
  position then (`common/contribution.md`); late or held is the rule's later verdict (`common/regime.md`). Records'
  bars are not committed, so each night record's daily positions are rebuilt from its committed trades
  (`trade_diagnostics.json.gz`: side, entry and exit, the trade's share of the book) on the coin's price file, then
  read by `regime_or_strategy.py --record` unchanged. Costs are left out of the rebuilt returns (said in the reading).

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| S1 | Short ideas pay several times less often than long ones (paying per tried, short under a third of long's) | the by-side table | the direction should weigh a box's need by the chance a short can take it (the drift), not by the money alone |
| S2 | Short ideas pay about as often (within a factor of 1.5) | the same table | the side is not the cause; look at the night's ideas (S3, S4) |
| S3 | The night's ideas were not really short (fewer than 70 % of them short by their record) | the night's side table | the fault is in ideation/test plan: the box's side is not carried into the book |
| S4 | They were short, but their losses sat outside the target regime or on late labels (more than half the loss) | the box and late/held tables | the boxes at turns need turn ideas, or the label is the fault, not the side |
| S5 | They were short, traded inside their regime on held labels, and lost there | same | the short side in those boxes has no edge we can find: the direction should stop sending runs there |

## Method
`topics/57_review/short_ideas/` (its README: the files, the rebuild's proof, the limits). The night's four runs were
read from their branches (`night20261203_r01_run` .. `r04_run`) into a scratch folder; nothing was merged.

## Reading
(2026-12-03, about 07:55 Paris; `sides.csv.gz`, `night_losses.json`, v8's `direction.json`)

**Outcome: S1, and S5 for the rising boxes.** Short ideas pay six times less often than long ones, and never outside a
falling regime. The night's ideas were really short (S3 did not happen); their losses sat inside the target box and on
labels that **held** (not at turns: S4 did not happen for the rising boxes).

**Q1. Every past record (1,548 before the night), by the side its record shows**
| Side | Tried | Confirmed | Paying | In v8 | Paying / tried | Paying / confirmed |
|---|---|---|---|---|---|---|
| long | 727 | 304 | 221 | 7 | **30.4 %** | 73 % |
| both | 299 | 170 | 49 | 4 | 16.4 % | 29 % |
| short | 503 | 120 | 24 | 2 | **4.8 %** | 20 % |
| none (no bar beyond ±5) | 19 | 3 | 0 | 0 | 0 | 0 |
Unique ideas give the same picture (long 189 of 622 = 30.4 %, short 21 of 490 = 4.3 %). With the night: short 24 of 586
(4.1 %). The side read from records agrees with the declared side where both exist (register: 372 of 383; ideas'
text: 188 of 192).

**Short, by the regime the plan names (before the night): tried / paying**
| Regime named | Short | Long |
|---|---|---|
| falling | 54 / 12 | 3 / 0 |
| falling calm | 51 / 7 | 18 / 0 |
| falling agitated | 77 / 3 | 33 / 21 |
| rising, rising calm, rising agitated | 8 / 0 | 45 / 20 |
| choppy, choppy calm, choppy agitated | 85 / 0 | 62 / 22 |
| agitated, calm | 23 / 0 | 28 / 7 |
| none | 205 / 2 | 538 / 151 |
**No short idea ever paid outside a falling regime: 0 of 116 before the night; 0 of 176 with the night's 60 short records in rising and choppy boxes (and 0 of its 10 "both").**
By bar size, short pays 5.1 % on 1d (long 33.2 %), 2.9 % on 1h (15.6 %), 0 of 19 on 4h (41.1 %).

**Why (the drift):** on the night's coins and every window, the coin's mean next-day return is above zero in every box
(e.g. rising calm -0.02 to +0.18 %/day, choppy calm +0.12 to +0.18, rising agitated +0.00 to +0.08, even falling calm
+0.005 to +0.03; one record per run): a full short loses in every box on the days a book is judged on.
The direction read the opposite because it reads the need on **the 6 weak windows only** (v8: falling calm short
+40.3 points, rising agitated short +19.3, choppy calm short +15.9, rising calm short +6.9); read on every window it
points to **rising agitated long** (`direction.json`, `with_every_window`). The books are judged on every window (on
the days of their regime, A18).

**Q2. The night's 93: were they short, where did they lose**
| Run (target box) | Short / both by record | Coin-days in position in the target box | Target box, label held: net | Target box, label late: net | Ideas with a positive net (before cost) | Sharpe > 0 (step 6, after cost) |
|---|---|---|---|---|---|---|
| r01 rising agitated short | 16 / 10 | 62 % (the 10 "both" also trade long) | **-2,676** on 31,845 | +1,161 on 10,363 | 4 of 25 | 0 of 26 |
| r02 choppy calm short | 22 / 0 | 94 % | -213 on 14,320 | +199 on 23,230 (61 % of its days are late) | 13 of 22 | 10 of 22 (highest 0.50) |
| r03 rising calm short | 22 / 0 | 95 % | **-1,888** on 26,615 | +452 on 12,625 | 1 of 22 | 1 of 22 (0.74) |
| r04 falling calm short | 23 / 0 | 99 % | **+1,579** on 62,070 | -677 on 20,216 | 15 of 23 | 12 of 23 (highest 0.37; none pays) |
Points: sums of the tool's contributions over each run's records, before costs (92 records; `094-01.g1…_4h` not
rebuilt). How often they traded: in a position on 1.5 % to 26 % of their bars (median per run 8 % to 15 %); 12 ideas
under 5 %, none above 50 %. Step 5: 1 confirmed, 26 inconclusive, 62 no effect, 4 not observable (r01 1 / 12 / 11 / 2;
r02 0 / 5 / 17 / 0; r03 0 / 5 / 16 / 1; r04 0 / 4 / 18 / 1); step 6: 0 of 93 paying.

So: shorting a rise loses **where the rise held** (the strategy's loss, as the tool's rule names it); the only short
money in the rising boxes is at their turns (late labels). In falling calm the short earns where the fall held and
gives part back at the turns; it is too thin to pass step 6 after costs. Choppy calm is mostly late labels and nets
about zero.

**Step back: what does it show, and what one change would a practitioner make?**
The side is not neutral here: with the coins' upward drift, a short pays only in a falling regime, and even there
rarely (22 of 182). The night spent 70 of its 93 ideas on short boxes where no short had ever paid (rising and choppy),
because the direction measured the money on the 6 weak windows while every book is judged on all of them.
**The one change I recommend (proposed, not built):** read a box's need on the same days the book will be judged on
(every window, the days of its regime), so the direction and the judge speak of the same money; the direction would then
have pointed to rising agitated long. A short box would come back only where a full short makes money on those days.
Its gain: no run spent on a box where a short cannot survive the drift; effort: one rule in `common/direction.md` and
its reader (`analyse_portfolio.money`), the weak windows kept as information; risk: the portfolio's weak windows stop
steering the research. The other lever, not recommended first: keep the weak windows and judge a short hedge by what it
adds to the portfolio there (topic 58), a larger change to the judge. Turn ideas for the late-label money of the rising
boxes (+1,161 and +452 before cost) are a third lever, smaller. The operator decides.
