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
