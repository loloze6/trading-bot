# Coin choice replay: the coin choice and its live backtest as one standard mechanism, its faults fixed, replayed (2026-12-07, branch `f4-live-backtest`)

(Written before the replay's backtest, from the designer's message of 2026-12-07 relaying the operator's go: "think
standard, replay and adjust what's wrong in the mechanisms". The reading is added below after the run.)

## Purpose
`F4_LIVE_BACKTEST_RUN.md` ran v8 on two coin lists by hand and found five faults in the mechanisms. Make the coin
choice plus its live backtest a standard, reusable mechanism (one card, one helper: `live_preparation/coin_choice.md`,
`live_preparation/coin_choice/helper/`), fix each fault at its general rule, then replay it. No coin is dropped by its
backtest result (topic 69: choosing by past profit is ruled out; ALICE and QNT are not shown to lose by the evidence
rule, t <= -2).

## The faults and their fixes
| # | Fault (found by `F4_LIVE_BACKTEST_RUN.md`) | Fix, at the general rule | Where |
|---|---|---|---|
| 1 | The ranking's units used a fixed normal position (0.238: v8's factors on 25 coins); on 11-12 coins the max drawdown factor is 0.72, not 1.30 | units are read from each list's own sizing factors (`sizing.py` on the list), at each account; a reading, not a cut (the cut is the operator's) | `coin_choice/helper/backtest.py`; the ranking shows the unit in USD only |
| 2 | CFX's backtest read Kraken spot (237 days) though its futures and Binance histories are longer | one rule for a coin's prices (`ranking.source_rule`): the venue's futures when they cover what the use needs, else the longest history of the coin itself; each coin's source named. Filter 2 needs the warm-up plus a year; a coin's backtest files need its whole history (the futures when within 90 days of the longest) | `ranking.py`, `prices.py` |
| 3 | The engine charges a default 18.2 bps slippage for coins absent from `cost_model.json` (8 of 11-12) | each coin's measured cost (the venue's taker fee + half the book spread + the slippage at the order size, from the ranking's order books) charged on the rounded trades, the engine's costs added back first. The wrapper has no per-run slippage input (`run_protocol.py`: `--commission-bps` only; the launcher's `cost_model_override` is not reachable from it), so the charge is made in the tool; the engine change is written below as a proposal | `backtest.py`, `charge` |
| 4 | Usable windows counted from the daily file only: the engine stopped on hourly holes (026-03 on ALICE, QNT) | `coins.left_out`: a plan on bars shorter than a day also needs the file the engine reads for that bar to hold the warm-up's bars before the window and no hole of more than a day in it; one rule in steps 4, 9, 12 | `common/coins.py`, `common_record.py`, `04_backtest/helper/run_backtest.py`, `common/data_use.md` |
| 5 | The reference was v8 on its 25 coins, in-sample (its strategies were chosen there) | both references in the table: v8 on its 25 coins (in-sample) and on the final test's 7 coins (unseen; the final test: Sharpe 1.48 after costs), each at the same accounts, per year | `coin_choice.py`, `backtest` |

**Fix 4's proof (done, `coin_choice_replay/fix4_proof.py`, `fix4_proof.json`):** the rule before and after, for v8's
15 plans on its 25 portfolio coins and on the 7 final coins, against the windows each existing record holds. The fix
leaves out **70 coin-windows, none of which a record had run** (all on the 4 hourly or four-hour plans: the final
coins' hourly files end on 2025-12-31, so windows w31 and w32 (2026) were counted usable and refused by the engine;
on the portfolio coins, 9 windows whose hourly history before the window was shorter than the warm-up). It adds none.
69 other (book, coin) pairs differ between the rule and their record, **the same before and after the fix**: the
common records of `paying_rerun_run/001-01` hold one more early window than the rule gives (23 coins), and the final
test's daily records hold fewer windows than the rule gives today (46 pairs); both come from records made before the
warm-up rule of topic 62 (2026-12-04), not from this fix. The 5 coins added by `F4_LIVE_BACKTEST_RUN.md` (ALICE, ICP,
ARB, BAT, QNT): their records hold exactly the windows the new rule gives (75 of 75 book-coin pairs), so they are
reused (moved to `live_preparation/coin_choice/records/`).

## The replay
- **Ranking:** the moved code on the ranking's measured inputs (branch `f4-coin-ranking`, commit `5b114ee83b9`: the
  order books of 2026-12-07, funding, daily closes), the operator's 8 exclusions kept, PAXG kept, full-history coins
  only (the venue's own hourly history covers v8's 962-day warm-up), labelled as before. Proof of the move: on the same
  inputs without the full-history filter, the moved code gives the branch's ranking exactly (73 coins, same order,
  net and score equal to 1e-15).
- **Backtest:** v8, unchanged, on the top 12, 20 and 25 of that ranking, at 100 and 500 USD, with fixes 3 to 5; no
  units cut. Coins with no files are fetched by the rule of fix 2 (APT: Kraken Futures; CFX, AXS: Binance spot; PAXG:
  Kraken spot); v8's strategies run on them by step 9's runner with fix 4.
- **Table:** Sharpe / yearly / worst fall before costs, after the fee, after measured costs; max drawdown factor; held
  coin-days rounded to 0; per coin units and Sharpe after costs; per year, 2025 and 2026 beside the final test's.

## Expected outcomes (written before the backtest)
(a) More coins raise the max drawdown factor and the Sharpe after costs → the cut moves up (top 25 better than top 12).
(b) Measured costs are below the 18.2 bps default → the gap to the final test's 1.48 shrinks.
Or neither: say which.

## Reading (after the run, 2026-12-07)
Files: `coin_choice_replay/ranking.csv`, `coins.csv`, `ranking.json` (the ranking); `backtest.json` (every list,
account, column, year, coin); `coin_days_tool_records.csv.gz` (the coin-days of the records made by the tool). The
helper: `live_preparation/coin_choice/helper/`, its card `live_preparation/coin_choice.md`; its tests pass (8).

**In short:** both expected outcomes happened. (a) More coins raise the max drawdown factor (0.64 on 12, 0.79 on 20,
0.75 on 25) and the Sharpe after costs (1.20, 1.75, 1.89 at 100 USD): **the cut moves up, to 20 or 25**. (b) The
measured costs (5 to 24 bps a trade) are well below the engine's 23.2 bps (fee + the 18.2 default), so the Sharpe after
costs rises (top 12: 0.74 with the engine's costs, 1.20 with the measured ones). **The gap to the final test closes:**
from 2022 on (the span every list covers), top 25 makes 1.50 after measured costs at 100 USD, and the final test's 7
coins 1.54. But 2025 and 2026 stay weak on every chosen list (Sharpe −0.5 to +0.0 after costs), as they are on the
final test in 2026 (−0.2).

### The ranking (fixes 1 and 2; the operator's 8 exclusions kept, PAXG kept)
195 listed; 81 have the coin's data for the warm-up plus a year (filter 2: 60 from Kraken Futures, 21 from Binance
spot); 64 of them have the venue's own hourly history over the 962-day warm-up (filter 3); 57 ranked (the 8
exclusions out). Score peaks at rank 7 (1.53). No units column: units are read per list, below.

| Top | Coins in order |
|---|---|
| 1-12 | UNI, QNT, PAXG, FIL, ALICE, BCH, XLM, ICP, TRX, AAVE, NEAR, CFX |
| 13-20 | XRP, ARB, FET, AXS, BAT, ADA, INJ, SOL |
| 21-25 | LDO, BTC, APT, DOT, CRV |

**New coins, their source (fix 2):** APT from Kraken Futures (its futures start with its spot and Binance listings,
2022-10-19); CFX from Binance spot (2021-03-29; Kraken spot only from 2026-02-06, futures from 2023-08-11); AXS from
Binance spot (2020-11-04; Kraken spot 2021-07-13, futures 2022-08-03); PAXG from Kraken spot (2019-10-29; Binance
2020-08-28, futures 2023-08-16). Each file's ranges and source are in `coverage.yaml`. v8's 15 strategies ran on them
by step 9's runner with fix 4: 60 strategy-coin pairs, **no window refused by the engine** (in `F4_LIVE_BACKTEST_RUN.md`
7 were).

### The portfolio (v8 unchanged; Sharpe / yearly / worst fall)
All the windows each list covers (days with a return: top 12 3,139; top 20 3,260; top 25 and v8's 25 3,864; final 7 3,259):

| List | account | unrounded, before costs | rounded, before costs | rounded, after the fee | **rounded, after measured costs** | engine's costs, unrounded | max drawdown factor | held coin-days at 0 units |
|---|---|---|---|---|---|---|---|---|
| top 12 | 100 | 1.55 / 20.1 % / 12.4 % | 1.49 | 1.32 | **1.20** / 14.5 % / 15.6 % | 0.74 / 8.7 % / 21.1 % | 0.64 | 26.2 % |
| top 12 | 500 | 1.55 | 1.56 | 1.37 | **1.24** / 15.7 % / 15.0 % | 0.74 | 0.64 | 6.7 % |
| top 20 | 100 | 1.96 / 33.1 % / 12.2 % | 1.99 | 1.86 | **1.75** / 28.5 % / 13.4 % | 1.36 / 21.6 % / 20.5 % | 0.79 | 30.8 % |
| top 20 | 500 | 1.96 | 1.95 | 1.80 | **1.68** / 27.7 % / 15.3 % | 1.36 | 0.79 | 8.4 % |
| top 25 | 100 | 2.09 / 33.9 % / 19.9 % | 2.09 | 1.96 | **1.89** / 28.7 % / 20.2 % | 1.66 / 25.7 % / 20.3 % | 0.75 | 43.4 % |
| top 25 | 500 | 2.09 | 2.09 | 1.95 | **1.87** / 29.5 % / 20.3 % | 1.66 | 0.75 | 13.5 % |
| v8's 25 coins, in-sample (21 run) | 100 | 2.43 / 77.7 % / 17.2 % | 2.44 | 2.32 | **2.22** / 66.9 % / 18.0 % | 2.05 | 1.29 | 28.0 % |
| v8's 25 coins, in-sample (21 run) | 500 | 2.43 | 2.43 | 2.29 | **2.19** / 67.3 % / 17.4 % | 2.05 | 1.29 | 6.6 % |
| final test's 7 coins, unseen | 100 | 1.91 / 38.4 % / 17.3 % | 1.62 | 1.53 | **1.47** / 25.3 % / 19.4 % | 1.52 | 0.92 | 22.6 % |
| final test's 7 coins, unseen | 500 | 1.91 | 1.74 | 1.64 | **1.57** / 29.3 % / 18.8 % | 1.52 | 0.92 | 8.4 % |

From 2022 on (the check half, a span every list covers; same columns, Sharpe / yearly / worst fall):

| List | account | unrounded, before costs | rounded, after the fee | **rounded, after measured costs** | engine's costs |
|---|---|---|---|---|---|
| top 12 | 100 / 500 | 1.61 / 19.5 % / 12.4 % | 1.40 / 1.36 | **1.23 / 1.17** | 0.57 |
| top 20 | 100 / 500 | 1.73 / 24.6 % / 11.7 % | 1.63 / 1.50 | **1.46 / 1.30** | 0.86 |
| top 25 | 100 / 500 | 1.70 / 19.1 % / 9.9 % | 1.66 / 1.52 | **1.50 / 1.34** | 0.87 |
| v8's 25, in-sample | 100 / 500 | 1.83 / 46.9 % / 16.5 % | 1.69 / 1.64 | **1.54 / 1.48** | 1.25 |
| final test's 7, unseen | 100 / 500 | 1.79 / 33.0 % / 17.3 % | 1.62 / 1.63 | **1.54 / 1.55** | 1.34 |

**2025 and 2026** (Sharpe after measured costs, 100 USD / 500 USD; before costs in brackets):
| List | 2025 | 2026 |
|---|---|---|
| top 12 | −0.34 / −0.46 (0.10) | −0.46 / −0.35 (0.25) |
| top 20 | 0.04 / −0.16 (0.29) | −0.25 / −0.15 (0.47) |
| top 25 | −0.16 / −0.24 (0.18) | 0.04 / −0.11 (0.56) |
| v8's 25, in-sample | 0.22 / 0.26 (0.64) | 0.22 / 0.32 (0.94) |
| final test's 7, unseen | 0.67 / 0.77 (1.06) | −0.17 / 0.14 (0.45) |

### Per coin, top 25 (Sharpe of the coin's combined return; units at a normal position; measured cost a trade)
| Coin | Sharpe before costs | after costs, 100 / 500 | coin factor | units, 100 / 500 | held days at 0 units, 100 / 500 | measured cost, bps | engine's, bps |
|---|---|---|---|---|---|---|---|
| UNI | 0.92 | 0.89 / 0.70 | 1.32 | 1 / 3 | 46 % / 12 % | 7.6 | 12.3 |
| QNT | 0.15 | 0.03 / −0.06 | 1.45 | 1 / 3 | 43 % / 9 % | 9.1 | 23.2 |
| PAXG | 0.78 | 0.43 / 0.24 | **2.03** | 1 / 5 | 21 % / 5 % | 6.3 | 23.2 |
| FIL | 0.77 | 0.59 / 0.71 | 1.24 | 1 / 4 | 39 % / 16 % | 8.7 | 23.2 |
| ALICE | −0.31 | −0.27 / −0.71 | 1.72 | 1 / 3 | 45 % / 9 % | 23.2 | 23.2 |
| BCH | 0.95 | 0.67 / 0.84 | 1.09 | 0 / 1 | **91 %** / 44 % | 8.1 | 23.2 |
| XLM | 1.25 | 1.21 / 1.12 | 0.87 | 2 / 9 | 17 % / 2 % | 10.3 | 23.2 |
| ICP | 0.68 | 0.63 / 0.50 | 1.04 | 1 / 3 | 44 % / 10 % | 11.2 | 23.2 |
| TRX | 1.25 | 0.99 / 0.99 | 1.20 | 7 / 36 | 4 % / 1 % | 7.8 | 10.1 |
| AAVE | 0.57 | 0.42 / 0.47 | 1.36 | 0 / 2 | 65 % / 17 % | 8.0 | 13.4 |
| NEAR | 1.70 | 1.01 / 1.56 | 1.18 | 0 / 1 | **87 %** / 38 % | 9.5 | 13.4 |
| CFX | 0.60 | 0.41 / 0.44 | 0.92 | 2 / 9 | 20 % / 4 % | 18.0 | 23.2 |
| XRP | 1.52 | 1.48 / 1.48 | 0.95 | 1 / 3 | 49 % / 14 % | 6.3 | 8.0 |
| ARB | 0.74 | 0.71 / 0.59 | 1.45 | 1 / 5 | 32 % / 4 % | 9.3 | 23.2 |
| FET | 2.10 | 2.02 / 2.01 | 1.45 | 1 / 4 | 40 % / 11 % | 9.9 | 23.2 |
| AXS | 1.02 | 0.56 / 0.57 | 1.38 | 1 / 3 | 45 % / 20 % | 18.6 | 23.2 |
| BAT | 0.85 | 0.44 / 0.52 | 1.18 | 2 / 8 | 23 % / 4 % | 19.6 | 23.2 |
| ADA | 1.97 | 1.72 / 1.83 | 1.38 | 1 / 7 | 27 % / 6 % | 7.9 | 13.9 |
| INJ | 0.99 | 0.79 / 0.81 | 1.38 | 0 / 2 | 52 % / 14 % | 9.3 | 23.2 |
| SOL | 0.96 | 0.86 / 0.85 | 1.43 | 1 / 3 | 42 % / 10 % | 6.7 | 6.1 |
| LDO | 0.71 | 0.62 / 0.53 | 1.41 | 0 / 1 | 69 % / 17 % | 10.1 | 23.2 |
| BTC | 2.08 | 1.79 / 1.90 | 1.35 | 0 / 2 | 58 % / 18 % | 5.3 | 5.1 |
| APT | 0.01 | −0.05 / −0.21 | 1.41 | 1 / 4 | 30 % / 5 % | 9.3 | 23.2 |
| DOT | 0.89 | 0.77 / 0.69 | 1.28 | 1 / 3 | 43 % / 16 % | 7.9 | 23.2 |
| CRV | 1.16 | 1.16 / 1.03 | 1.24 | 0 / 2 | 54 % / 21 % | 12.8 | 23.2 |

(Measured cost = the taker fee 5 bps + half the median book spread + the slippage at 25 USD, the order size of every coin
here at both accounts.)

### What each fix changed
| Fix | Before (`F4_LIVE_BACKTEST_RUN.md`) | After (this replay) |
|---|---|---|
| 1 Units from the list's sizing | a fixed 0.238 normal position; 3 units as a cut | the max drawdown factor measured per list: 0.64 (12), 0.79 (20), 0.75 (25), not 1.30. At 100 USD on 25 coins most coins hold 0 or 1 unit (43 % of held coin-days at 0); the portfolio's Sharpe barely moves with rounding (2.09 → 2.09), so units are a reading. At 500 USD: 1 to 9 units on most coins, BCH and NEAR 1 |
| 2 Source rule | CFX read Kraken spot (237 days): not run | CFX from Binance spot (5.7 years), 15 strategies run on it; AXS from Binance, PAXG from Kraken spot, APT from Kraken Futures; each named |
| 3 Measured costs | 18.2 bps default slippage for 8 of 11-12 coins | 5 to 24 bps a trade, measured per coin; top 12: Sharpe 0.74 → 1.20; top 25: 1.66 → 1.89 |
| 4 Usable windows from the bar file | 7 windows refused by the engine (026-03 on ALICE, QNT) | 0 refused on the 4 new coins; the proof above (70 left out, none run by a record) |
| 5 Final test as reference | v8 on its 25 coins only (in-sample) | both, same pipeline: final 7 coins 1.47 (100 USD) / 1.57 (500 USD) after measured costs, beside the final test's own 1.48 |

### Tests
The cards' suite and the helper's: **388 passed, 2 skipped** (`pytest -n 4 strategy_designer_v2/steps_cards
live_preparation/coin_choice`). A first run stopped on `test_ideas_similarities_check.py::test_noise_explains_about_nothing_and_what_is_left_is_the_mean`;
it fails the same way on the branch before these changes (commit `d35da807a4f`) and passed on the rerun: a random-noise
test that fails at times, not touched here.

### Not run, skipped, limits
- **v8's own 25 coins: 21 run.** ONDO, PEPE, SUI, TAO have no order-book measure in the ranking's inputs (no book
  snapshot was stored for them), so no measured cost: left out of that reference row (not of any chosen list).
- The lists cover different spans (BTC, XRP back to 2016; ARB, APT from 2023), so the first table compares lists over
  different years; the "from 2022" table compares them on the same span.
- `measure.py` was moved, not run (the replay used the ranking's measured inputs of 2026-12-07). The order books are
  12 snapshots of one afternoon (as in `F4_COIN_RANKING_RUN.md`).
- Funding is not charged in the backtest (it is in the ranking's cost).
- The cut is not chosen here (the operator's).

### Proposal (shared code, not done): per-run costs in the engine
`trading-bot/backtest/run_protocol.py` takes `--commission-bps` (the fee) but no slippage; the launcher's `run_backtest`
already accepts `cost_model_override` (`{"fee_bps", "slippage_bps": {symbol: bps}}`, `trading-bot/core/launcher.py`)
but the wrapper never passes it. Proposed: a `--cost-model-override FILE` option in `run_protocol.py` forwarded to every
`run_backtest` call, absent by default (byte-identical runs). Then step 9's runner could pass each coin's measured
cost and the tool's add-back (rule 7) would not be needed. Needs the operator's go and the usual proof (a rerun on fixed
inputs, file by file).

### Step back
The cut moves up: on 12 coins the portfolio is too concentrated (worst fall at the reference volatility 31 %, so
positions shrink to 0.64), and the first 12 by cost hold two of the three weakest coins of the top 25 (ALICE, QNT; the third is APT). On 20 to
25 coins the Sharpe after measured costs matches the final test's from 2022 on. What a practitioner would look at next:
the 2025-26 weakness, seen on every list and before costs too, is the question the coin choice does not answer.
