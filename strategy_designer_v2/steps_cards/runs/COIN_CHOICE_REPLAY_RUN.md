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
