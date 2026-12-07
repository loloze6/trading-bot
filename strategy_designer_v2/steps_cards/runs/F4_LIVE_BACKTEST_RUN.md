# F4 live backtest: does v8, unchanged, still earn on the two chosen coin lists, at the real account, after rounding to Kraken units and fees? (2026-12-07, branch `f4-live-backtest`)

(Written before the run, from the designer's brief of 2026-12-07. The reading is added below after the run.)

## Purpose
The operator is choosing the coins for the first live bot (topic 69, `../topics/69_choosing-the-coins.md`; sizing in
`../common/sizing.md`, topic 66). The ranking (cost in Sharpe units, then greedy diversification), keeping only coins
with the full 962-day Kraken Futures history and at least 3 Kraken units per coin at the account, gave two lists:

- **List A**, account 100 USD, 12 coins: UNI, FIL, ALICE, XLM, ICP, TRX, ADA, ARB, INJ, CFX, SOL, BAT
- **List B**, account 500 USD, 13 coins: UNI, QNT, BCH, ALICE, XLM, FIL, AAVE, ICP, TRX, NEAR, XRP, ARB, CFX

Question: **does portfolio v8, unchanged (its 15 strategies and rule-5 weights, `orchestration/combine/portfolios/v8`),
still earn on each list, at the real account, after rounding to Kraken units and after fees?**

## How
- **Records reused, not rerun:** v8's common records (step 9) for the portfolio coins (FIL, TRX, ADA, INJ, AAVE, NEAR,
  XRP, BCH); the final test's records for UNI, XLM, SOL (read only; `final_test.py` not run, `combine/final_tests/`
  not written).
- **New coins** (ALICE, ICP, ARB, CFX, BAT, QNT): their daily, 1h and 4h Kraken files fetched as
  `FINAL_TEST_PREP_RUN.md` and `DATA_HOURLY_9_COINS_RUN.md` did (archive members by byte ranges, ingest with its
  holdout guard, hourly rows to 2025-12-31 then `extend_kraken_hourly.py` to 2026-11-17, daily extended to 2026-11-26,
  4h derived; `coverage.yaml` updated). Then each v8 strategy, plan unchanged, on them over the windows of
  `research_2016.json`, with step 9's own runner (`common_record.backtest`: the same windows, 90-day rule, warm-up
  and hole rules as the common record), records outside the common folders (`runs/f4_live_backtest/records/`, not
  committed; the coin-day returns the reading uses are committed, compressed).
- **The portfolio on each list:** rule-5 weights, each coin's combined return (rule 6), the coins averaged day by day.
  Sizing factors recomputed on the list (`orchestration/combine/helper/sizing.py`, `factors`: coin factor on active
  days, correlation factor, max drawdown factor at 40 % accepted fall); a new coin's coin factor from its own record.
- **Rounding at the account** (`runs/f5_sizing/rounding.py`'s rule): the coin's money = account / coins traded; units
  = round(allocation x money / unit), unit = Kraken step x the previous close (steps: `f4_coin_choice/live_history.json`,
  else the venue's instruments list via branch `f4-coin-ranking`'s `inputs.csv`); the coin's return scaled by
  (rounded allocation) / allocation, 0 when rounded to 0.
- **Costs.** The records already carry the engine's costs (Kraken Futures fee 0.05 % plus a slippage per coin from
  `trading-bot/config/cost_model.json`, 18.2 bps for a coin it does not list). The columns: (1) no rounding, no costs
  (the engine's costs added back from each bar's change of position); (2) rounded, no costs; (3) rounded + the
  taker fee 0.05 % on the rounded trades; (4) rounded + fee + the engine's slippage; and the record as run (unrounded,
  fee + slippage), for reference. The 25 coins of v8 in the same table, at the same account (money / 25).

## Expected outcomes (state which happened)
1. Both lists earn (Sharpe after costs and rounding above about 1, worst fall within plan) → the list is confirmed for live.
2. One list or some coins clearly do not → named, with numbers.
3. A coin cannot be run (data or warm-up) → named, and why.

## Reading (after the run, 2026-12-07)
Script: `f4_live_backtest/live_backtest.py` (its new-coin records were moved to `live_preparation/coin_choice/records/<run>/<id>/f4_live_backtest/` by `COIN_CHOICE_REPLAY_RUN.md`, which supersedes this script); results: `f4_live_backtest/results.json`; the new coins' coin-days:
`f4_live_backtest/coin_days_new_coins.csv.gz`. Engine time only, no model call. A rerun of `measure` gives an
identical `results.json`.

**In short:** both lists earn, but at about **two thirds of v8's Sharpe**, and lose in 2025 and 2026. The coin lists
pass outcome 1 on the bar as written: Sharpe 1.35 (A) and 1.30 (B) after rounding, the fee and the engine's slippage;
worst fall about 20 %, half of the accepted 40 %. Rounding to Kraken units costs nothing (Sharpe +0.01). The fee costs
0.11 to 0.12, the engine's slippage estimate a further 0.26 to 0.30. Outcome 2 too: 2 coins lose (ALICE, QNT) and 4
barely earn (ARB, FIL, AAVE, ICP). Outcome 3: CFX cannot run, and part of ALICE cannot.

### The portfolio, all research windows (w1 to w32 where a coin is usable)
| | days | no rounding, no costs | rounded, no costs | rounded + fee 0.05 % | rounded + fee + engine slippage | as recorded (fee + slippage, unrounded) |
|---|---|---|---|---|---|---|
| **List A**, 100 USD, 11 coins run (9.09 USD a coin) | 3,020 | **1.76** / 26.5 % / 14.0 % | 1.77 / 26.6 % / 14.1 % | 1.65 / 24.5 % / 15.4 % | **1.35** / 19.4 % / 20.1 % | 1.30 / 18.7 % / 20.7 % |
| **List B**, 500 USD, 12 coins run (41.67 USD a coin) | 3,260 | **1.67** / 25.0 % / 14.3 % | 1.68 / 25.1 % / 14.1 % | 1.56 / 23.2 % / 15.4 % | **1.30** / 18.7 % / 20.2 % | 1.27 / 18.1 % / 20.8 % |
| v8, its 25 coins, 100 USD (4 USD a coin) | 3,864 | 2.44 / 79.6 % / 17.5 % | 2.49 / 79.6 % / 17.6 % | 2.37 / 74.1 % / 17.7 % | 2.18 / 66.4 % / 18.0 % | 2.07 / 63.6 % / 19.7 % |
| v8, its 25 coins, 500 USD (20 USD a coin) | 3,864 | 2.44 / 79.6 % / 17.5 % | 2.43 / 79.2 % / 17.5 % | 2.29 / 73.0 % / 17.7 % | 2.09 / 64.1 % / 19.1 % | 2.07 / 63.6 % / 19.7 % |

Each cell: Sharpe / yearly return / worst fall, at the list's own sizing factors (below). Held coin-days rounded to 0
units: A 14.8 %, B 7.6 %; v8 at 100 USD 31.3 %, at 500 USD 7.7 %. The rounding cannot be read as a cost: on the
coin-days where it rounds to 0 the strategies lose about as much as they earn, so the Sharpe barely moves.

**The sizing factors, recomputed on each list:**
| | correlation factor | worst fall at factors 2 and 3 | max drawdown factor (40 % accepted) |
|---|---|---|---|
| List A | 1.60 | 27.7 % | **0.72** |
| List B | 1.53 | 27.8 % | **0.72** |
| v8, 25 coins | 1.61 | 15.3 % | 1.30 |

With 11 or 12 coins the worst fall at the reference volatility is nearly twice v8's on 25. So the max drawdown factor
falls from 1.30 to 0.72, and every position is 45 % smaller than the ranking assumed. That is why the yearly return
is about 19 %, not 64 %, and it changes the units (below).

### Per year (Sharpe; rounded + fee + engine slippage, then no rounding and no costs)
| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| List A | - | - | 0.83 / 1.04 | 0.19 / 0.57 | 2.40 / 2.68 | 3.30 / 3.39 | -0.49 / 0.04 | 2.84 / 3.41 | 2.03 / 2.52 | **-0.73 / -0.16** | **-1.01 / -0.14** |
| List B | - | 2.92 / 2.90 | 0.94 / 1.40 | 0.22 / 0.57 | 2.03 / 2.29 | 2.31 / 2.44 | 0.43 / 0.95 | 2.20 / 2.88 | 2.15 / 2.61 | **-0.93 / -0.22** | **-0.90 / -0.01** |
| v8, 25 coins, 100 USD | 2.42 / 2.65 | 3.31 / 3.56 | 1.47 / 1.55 | 1.46 / 1.78 | 3.31 / 3.44 | 4.23 / 3.75 | 0.10 / 0.60 | 2.60 / 3.16 | 3.00 / 3.13 | 0.12 / 0.59 | 0.17 / 0.89 |
(List A starts in 2018: its oldest coins, XLM and ADA, enter then under the data rules. Years by the windows' own
days; 2026 = windows w31 and w32.)

### Per coin (rounded + fee + engine slippage, at the list's account)
| Coin | list | source | coin-days | Sharpe, no costs | Sharpe, after all | coin factor | units, normal position (A / B) | held days at 0 units (A / B) | drift from unrounded (A / B) | slippage, bps |
|---|---|---|---|---|---|---|---|---|---|---|
| XRP | B | common | 3,137 | 1.52 | 1.45 | 0.95 | - / 6 | - / 6.7 % | - / 3.9 % | 3.0 |
| NEAR | B | common | 1,328 | 1.70 | 1.55 | 1.18 | - / 2 | - / 18.6 % | - / 14.0 % | 8.4 |
| ADA | A | common | 2,777 | 1.97 | 1.72 | 1.38 | 4 / - | 12.5 % / - | 5.7 % / - | 8.9 |
| XLM | A, B | final | 3,020 | 1.25 | 0.94 | 0.87 | 5 / 20 | 5.9 % / 0.7 % | 4.2 % / 0.9 % | 18.2 |
| TRX | A, B | common | 2,173 | 1.25 | 0.91 | 1.20 | 18 / 78 | 1.6 % / 0.5 % | 1.3 % / 0.3 % | 5.1 |
| SOL | A | final | 1,690 | 0.96 | 0.79 | 1.43 | 2 / - | 19.3 % / - | 15.4 % / - | 1.1 |
| UNI | A, B | final | 1,933 | 0.92 | 0.76 / 0.72 | 1.32 | 1 / 7 | 25.0 % / 4.1 % | 14.8 % / 3.2 % | 7.3 |
| INJ | A | common | 1,690 | 0.99 | 0.72 | 1.38 | 1 / - | 27.0 % / - | 17.9 % / - | 18.2 |
| BCH | B | common | 3,139 | 0.95 | 0.69 | 1.09 | - / 1 | - / 23.5 % | - / 17.4 % | 18.2 |
| BAT | A | **new** | 2,415 | 0.85 | 0.50 | 1.18 | 4 / - | 9.1 % / - | 5.3 % / - | 18.2 |
| ICP | A, B | **new** | 1,449 | 0.68 | 0.38 / 0.30 | 1.04 | 1 / 6 | 20.3 % / 3.5 % | 14.6 % / 3.4 % | 18.2 |
| FIL | A, B | common | 1,933 | 0.77 | 0.34 / 0.35 | 1.24 | 2 / 9 | 24.5 % / 10.3 % | 10.8 % / 2.5 % | 18.2 |
| AAVE | B | common | 1,933 | 0.57 | 0.29 | 1.36 | - / 4 | - / 7.3 % | - / 6.0 % | 8.4 |
| ARB | A, B | **new** | 1,087 | 0.74 | 0.22 / 0.28 | 1.45 | 2 / 10 | 9.8 % / 1.4 % | 8.7 % / 2.1 % | 18.2 |
| **QNT** | B | **new** | 1,449 | 0.15 | **-0.46** | 1.45 | - / 7 | - / 3.3 % | - / 3.3 % | 18.2 |
| **ALICE** | A, B | **new** | 1,313 | **-0.31** | **-0.66 / -0.64** | **1.72** | 1 / 6 | 21.5 % / 3.6 % | 16.1 % / 3.4 % | 18.2 |
| CFX | A, B | not run | | | | | | | | |

Units at a normal position = the median of |units| on the coin-days it holds something. Drift = the median of
|rounded / unrounded − 1| on those days.

### What it shows
1. **The weak coins are mostly the new ones.** ALICE loses before costs, and QNT earns nothing before costs and
   loses after. ARB, ICP and BAT earn a Sharpe of 0.2 to 0.5 after costs. Of the coins with a record, FIL (0.34) and
   AAVE (0.29) are the weakest. On v8's 25 coins the median coin earns 0.98 after costs; on List A's 11 the median is
   0.72, on List B's 12, 0.70. ALICE also gets the largest coin factor (1.72), so its losses are sized up. These are
   coins v8 never used, like the final test's coins.
2. **Under 3 units at 100 USD.** With the max drawdown factor at 0.72, List A's normal position is **1 unit** on UNI,
   INJ, ICP and ALICE and 2 on SOL, FIL and ARB. That is 7 of 11 coins under the cut of topic 69 (3 units), with a drift
   of 9 to 18 %. Topic 69's cut assumed v8's sizing (factor 1.30). At 500 USD only NEAR (2) and BCH (1) are under 3.
3. **Costs, not rounding, take the Sharpe.** Rounding: +0.01 for both lists. Fee 0.05 %: −0.11 to −0.12. Engine
   slippage: −0.26 to −0.30, the largest cost. It uses `cost_model.json`'s 18.2 bps default for every coin the file
   does not list (8 of 11 in A, 8 of 12 in B, every new coin among them). Topic 69's ranking measured the real order
   books; the engine's default may overstate it. That was not measured here.
4. **2025 and 2026 lose on both lists** (Sharpe −0.7 to −1.0 after costs), while v8 on its 25 coins stays just above
   0. Even before costs both lists are slightly negative in those two years.
5. **Fewer coins also cost diversification.** The correlation factor is barely lower (1.60 and 1.53 against 1.61), but
   the worst fall at the reference volatility nearly doubles (27.7 % against 15.3 %).

### Not run, skipped, failed
- **CFX: not run.** Kraken's spot history starts 2026-02-06 (237 days to the archive's end): no window has its first 90
  days and a warm-up before it. Kraken Futures has a longer history (the reason it passed the 962-day filter), but in
  futures prices, not the spot archive the records use. Not fetched (not asked). Both lists are measured without it,
  the money split over the coins run (A: 11, B: 12).
- **ALICE and QNT, strategy 026-03 (1h, 790-day warm-up, weight 0.1):** the engine stopped on 6 ALICE windows (w23 to
  w28) and 1 QNT window (w23): "strategy not ready after N warm-up bars ... a hole in the loaded history?". ALICE's
  hourly spot file misses 64 % of its hours (a thin market), so the hourly warm-up does not fill. The usable-window rule
  reads the daily file only (`FINAL_TEST_PREP_RUN.md`, finding 2), so it counted them usable. Those windows are
  missing from that strategy's record.
- Run counts on the new coins, all 15 strategies: ALICE 149 coin-windows, ICP 163, ARB 118, BAT 280, QNT 161 (the rest
  left out by the data rules: first 90 days, warm-up longer than the history).
- ONDO and TAO hold 14 of the 15 strategies on their common records (as before this run; not on either list).
- Untested: the cost add-back. It was checked on three strategies on ADA (one daily, one 4h, one hourly) and
  reproduces the engine's charged costs within 1.3 % (the raw change of position overstates it by up to 26 % on hourly
  strategies; the drift-corrected change is used). Intraday trades of hourly strategies on days flat at the previous
  close are scaled to 0 by the rounding rule; they carry 0.1 % of the gross return, so this does not matter.

### Data (the new coins)
| Coin | daily: first day | hourly rows (archive, to 2025-12-31) | missing hours | 2026 hours (quarterly archives + public trades, to 2026-11-17) |
|---|---|---|---|---|
| ALICE | 2022-02-25 | 12,109 | **21,616 (64 %)** | 3,677 + 641 |
| ICP | 2022-03-18 | 32,983 | 242 (0.7 %) | 6,552 + 1,152 |
| ARB | 2023-03-23 | 24,285 | 62 (0.3 %) | 6,542 + 1,152 |
| BAT | 2019-08-22 | 50,244 | 5,516 (9.9 %) | 6,122 + 1,150 |
| QNT | 2022-03-29 | 32,455 | 506 (1.5 %) | 6,552 + 1,152 |
| CFX | 2026-02-06 | not fetched | | |

Same archive edition as `DATA_COINS_RUN.md` (12,352 members, 13.4 MB read by byte ranges, CRC32 checked). Ingest:
`tools/ingest_kraken_archive.py` (daily and hourly, its holdout guard passed). Daily extended to 2026-11-26
(`extend_kraken_daily.py --until 2026-11-26`: 57 days added, the overlapping 648 to 653 days equal). Hourly extended to
2026-11-17 (`extend_kraken_hourly.py`; its check, the day 2026-09-30 rebuilt from trades, equals the archive for all 5).
4h derived (`derive_kraken_bars.py --hours 4`). Each hourly file aggregated to days equals its daily file on every day
both have (`--compare-daily`). Every earlier data file kept its sha256. `coverage.yaml`: 175 lines added, none changed.
Rows of the 15 new files inside the sealed holdout, counted with the ingest's own bounds: 0. `local_data/holdout_sealed/`
was not opened. No code in `trading-bot/` changed.

### Why this can't leak
Raw price files only: each row a finished UTC day or hour (4h: a block of finished hours, stamped at its opening),
none inside the holdout. The strategies, their plans, weights and the sizing rule were fixed before the run (v8,
`sizing.md`). Each bar's decision is the engine's, on data to that bar's close. The sizing factors read volatilities and
a worst fall of the records; the unit uses the previous close.

### Next (for the designer)
One change a practitioner would make before going live: **drop ALICE and QNT, and check the two lists' 2025-26
weakness and the slippage default against topic 69's measured spreads**, then recut the 100 USD list with the factor
0.72 (most of its coins fall under 3 units). Not done here (not asked).
