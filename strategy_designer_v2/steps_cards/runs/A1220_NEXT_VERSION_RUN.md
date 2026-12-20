# The next portfolio version by the new rule, and its final test (2026-12-20)

## State (read first when resumed)
**2026-12-20 23:30 UTC: done, for the designer's review.** Branch `a1220-next-version` from
`origin/ccr-6624e33e-aakrpv` (`da444b6fb8a`). Done: the rules in force set to "distinct_bets"; v25 built by step 10
with its two figures and its analysis; the final draw checked: no sound draw (not run; proposals below). Nothing
running. Nothing writes the live file.

## The result in brief
**Warnings first:** session 1 tried about 90 rule variants on these years; step 5's verdicts, the ideas and the rules'
design still read all years; v25's honest figure includes the direction run's strategy, chosen by a run that read every
year (2026 included): that part is not out of sample; 2026 is 2 windows.
- **v25 is built by step 10 under the new rule** (`update.py`, no argument; the rules in force are now "distinct_bets"):
  275 candidates, **36 strategies**, ready for the final test (Sharpe 2.432 against holding 1.064 on the portfolio
  coins). It is exactly the version built by name on 2026-12-18 (`a1218_distinct_bets_full`: the same 36 strategies at
  the same weights): no strategy entered the register since.
- **Its two figures (INDEX):** in sample +94.4 % a year at a 20 % worst fall (scale x 10.6: equal-risk weights add up
  to 1; the money in the market is about today's, as measured on 2026-12-18); **honest +70.5 % (Sharpe 2.06)**, against
  today's rules +39.0 % on the same 214 books. Without the direction run's 7 (+59.9 % with E's 10; +59.6 % on the 197):
  the clean figure is about +60 % against about +40 %.
- **The final test: not run. The rule's draw gives one coin (STX)**: after the group of 2026-12-18 joins the portfolio
  group, every coin of the universe is in a group, and of the coins that enter now only STX has 4 years of data. One
  coin cannot tell two versions apart. **Proposed instead: fresh dates (A)** and, for the next coin draw, liquidity
  read on the venue the bot trades (B). v8 stays live.

## The asks (the designer, 2026-12-20 23:11 UTC, for the operator: Q1 and Q2 "yes"; Q3 "so just being able to run several times the final test on different portfolio. No code here just an agreement. Resume is ok.")
1. The next version by the new rule from every strategy on the working branch, through the normal step (step 10),
   with its two figures in the INDEX.
2. Its final test on a NEW draw (the group ICP, CVX, QNT, MANA was read on 2026-12-18), by `common/coins.md`'s rule
   with a seed written before; if the draw is not large enough to tell, say so and propose; do not run a weak test.
3. This record, the result in brief first.
**Fact kept in view:** the bot runs v8 live since 2026-12-09 17:00 UTC (`trading-bot/portfolios/v8_24coins/portfolio.json`,
538.60 USD); nothing here writes that file; v8 stays live until the next version passes its own final test.

## 1. The rules in force, and the strategies the version is built from
**The rules in force are now "distinct_bets"** (`orchestration/combine/helper/update.py`: `IN_FORCE = "distinct_bets"`;
today's rules of v18 to v24 kept as the named set `brief_order`, still able to rebuild v24 by `--rules brief_order`).
Step 10 (`update.py`, no argument) builds by the set in force; its candidates follow the set's admission (paying, or
step 5 confirmed with step 6 failed on its Calmar alone, with a common record). The combine tests were written for
brief order: they are pinned to it, and one new test checks that the change of the rules builds the next version by
the largest set and equal risk (41 pass).
**Inventory (the register `orchestration/ideas_similarities_check/register/books.json`, 479 books):** 148 paying, all
with a common record; 128 confirmed with step 6 failed on the Calmar alone, 127 with a common record, **1 without**:
`v8coins_direction_run__134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d` (the direction run made no record for it).
**275 candidates**, the same as `a1218_distinct_bets_full` (2026-12-18): no strategy entered the register since.
**The night's runs on the working branch:** `v8coins_direction_run` (9 register books: 7 with a common record) is the
only one in the register. The other 31 runs with a `run_idea` table and no register book are earlier runs whose books
were replaced by their replays under the regime contract (`night8_*`, `slow_1h_run`, ...) or runs with no strategy
confirmed and paying (`market_trial_run`, `market_trial3_run`, `market_raw_trial_run`: none confirmed); the runs resumed
on 2026-12-18 (`n1217_tradesize_run`, `n1217_model_run`, `n1217_fast4h_run`) are not on the working branch.

## 2. The final draw: no sound draw today (not run)
**The rule** (`common/coins.md`, "The final draw"): one coin per category, drawn among the universe's coins in no group
yet with at least 4 years of data; the universe's rule (2026-11-28) applied at each draw: a coin on Kraken against
USD, median daily traded value of the last 12 months at least 100,000 USD, testable on at least 7 of the check half's
14 windows, a Kraken perpetual.
**After the test of 2026-12-18** the group ICP, CVX, QNT, MANA joins the portfolio group: **every coin of the universe
(39) is then in a group.** So the draw depends on the coins that enter the universe now.
**Measured** (the measure of 2026-11-28, `common/universe_measure_2026-11-28.csv`, 664 Kraken pairs; and Kraken's
public daily candles to 2026-12-19 for the 31 coins with a perpetual and 4 years that were near or under the bar,
`/tmp/claude-0/s/609300344799/scratchpad/kraken_spot/liquidity_2026-12-20.json`):
| Coin | Enters the universe? | 4 years at the draw? | Eligible for the final draw |
|---|---|---|---|
| ARB | yes (227,000 USD a day; 7 of 14 windows) | no (on Kraken since 2023-03-23) | no |
| STX | yes now (112,000 USD a day to 2026-12-19; 95,000 on 2026-11-28) | yes (since 2022-10-12) | **yes, alone**; its category undecided (platforms or infrastructure) |
| SAND, GALA, XTZ, ETC, RAY, CFG, DYDX and 22 more | no: 7,000 to 84,000 USD a day on Kraken spot | | no |
**So the draw by the rule gives one coin, STX.** A final group of one coin is one price path: no category spread, and
no power to tell two versions apart (the group of four on 2026-12-18 already could not: 10 of 17 windows, luck 31 %).
**Not run, as asked.** (The large volumes in session E's new files for AXS, CHZ, GALA, SAND, ... are Kraken Futures'
candles: the rule reads Kraken spot.)
**Proposals, for the operator** (one to choose):
| # | Proposal | What it gives | Its limit |
|---|---|---|---|
| A | **Fresh dates, not fresh coins**: v25 and today's rules (v24), frozen, on the 25 portfolio coins from 2026-09-01 (after the last research window: w32 ends 2026-08-31) to the last finished day, then each month: `orchestration/forward_record`'s runner, given 2026-08-31 as its start day (today it starts at a version's build day: a one-line option to add) | 25 coins, every category, dates no portfolio rule read; grows by itself | about 3.5 months today; those months were read by the per-strategy unseen-date tests (which no rule reads); the sealed holdout (2027-01 to 2027-06) is not touched |
| B | **Liquidity read on the venue the bot trades** (Kraken Futures' perpetual, median daily value of 3 months at least 100,000 USD), the rule's own reason ("an order should stay under a tenth of a typical day's trading") read where the orders go | 7 coins eligible (APE, ETC, GALA platforms; RAY finance; SAND; RUNE and STX to be classed): a draw of about 3 to 4 coins | as small as the group of 2026-12-18; a change of the universe's rule |
| C | STX alone | one coin | too weak to read |
**My recommendation: A now** (the only check with every category and enough coins; the operator then reads it month
by month), **and B decided for the next coin draw.**

## 3. v25, by step 10 (23:13 to 23:28 UTC)
`update.py` (no argument): "the list of candidates; the rules; the records of 1 candidates" changed since v24 (the
record: 001-01's trend-continuation book, remade 2026-12-15). **v25: 275 candidates, 36 strategies, ready** (Sharpe
2.432, holding 1.064); in sample +94.4 % at a 20 % worst fall (x 10.583); honest +70.5 % (Sharpe 2.06; 2018-21 /
2022-25 / 2026 at their own scale: +143.2 / +47.3 / +13.4 %), the judge on the 214 books with a common record and a
research chart. **The same 36 strategies at the same weights as `a1218_distinct_bets_full`** (largest difference 0).
Its analysis: `orchestration/portfolio_analysis/v25/` (exit 0). INDEX line:
`| v25 | a69fd41f45 | 275 | 36 | 2.432 (1.064) | +94.4% (x 10.583) | +70.5% (2.06) | ready | not made |`.
**Its 36 strategies, the largest weights:** see `orchestration/combine/portfolios/v25/portfolio.json` (the night's
record, "The third version", lists what entered and why).
**What the honest figure holds** (the night's stage 6): without the 17 records added on 2026-12-18, +59.6 % against
+41.4 %; with E's 10, +59.9 % against +38.1 %; with the direction run's 7 too, +70.5 % against +39.0 %. The last step
rests on strategies chosen on every year: read +60 % as the clean figure.

## For the operator
1. **The final test of v25 cannot be made on a sound draw today** (one coin). Choose: A (fresh dates from 2026-09-01,
   both versions, monthly; my recommendation) or B (liquidity on the futures venue for the next coin draw) or both.
   STX's category (platforms or infrastructure) is needed for any draw that includes it.
2. v8 stays live (unchanged); a change of what the host runs is yours, after v25's own final test.
