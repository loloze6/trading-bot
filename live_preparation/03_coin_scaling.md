# Coin scaling: each coin's money at a set daily volatility, then one correlation factor

(A change to mechanism 1 of stage 3, the size (`03_size.md`). Words: `02_slice.md`, `02_target_per_coin.md`.)
Status: **built** (2026-12-07, the operator's go: "Go. Let's make it parametrized so that we can switch it on/off and
back to the previous logic if results are very much deviating"). The code is in `trading-bot/live/portfolio.py`
(`Portfolio.multiplier`), used by `portfolio_run.py` (`backtest`, `mock`) and `portfolio_paper.py` (`paper`, `live`).
Its proof is below. Built on branch `coin-scaling`; it is on master (already before the merge of 2026-12-21, `15e3bdc3355`) and
on in `v8_24coins` (`06_live.md`'s file).

## Business objective, one question
**Does each coin's money move about the same daily volatility, whatever the number of strategies on it, and does the
whole portfolio still aim at its target, with every strategy deciding exactly as in its backtest? And can the
operator switch back to the previous sizing at once?**

## The words
| Word | Meaning | Example (v8, values measured on active days) |
|---|---|---|
| **Daily target** | the daily volatility each coin's money should move (0.01047 a day, about 20 % a year) | recorded in the block, not computed by the bot |
| **A coin's scalar** | the number that brings that coin's money, all strategies on it together, to the daily target. The research measures it on its records, on the days the coin's strategies hold a position ("active days") | BTCUSD 1.345; DOGEUSD 0.773 (it moves more, so it gets less) |
| **Default scalar** | the scalar of a coin that has no measured scalar: the median of the measured ones | 1.28 (XLM, SOL, DASH, UNI, LINK, SHIB in `v8_20coins`) |
| **Correlation factor** | one number for the whole portfolio. The coins do not move together, so the portfolio's volatility is below each coin's; this factor brings the portfolio back to the same target | 1.608 |
| **Measured on** | which definition the numbers were measured with (text, recorded, not used) | "active days" |

## The mechanism
- **Before:** scale = size × weight × (account ÷ N) ÷ the record's value (`03_size.md`).
- **When coin scaling is on:** scale = size × **the coin's scalar × the correlation factor** × weight × (account ÷ N) ÷
  the record's value. A coin missing from `coin_scalar` uses `default_scalar`.
- **One function, one place:** `Portfolio.multiplier(coin)` gives the size when coin scaling is off or absent, and
  size × scalar × factor when it is on. Every mode sets its scales through it: `backtest` and `mock` in
  `Start.set_scales`, `paper` and `live` in `PaperRun._set_scales`. Everything after the scale is unchanged: the
  coin's target, the order, the rounding to Kraken's step.
- **The strategies' records are not touched:** each strategy still decides on its own record of 1,000 USD. Only the
  number of real coins behind each record changes, so the decisions are identical.
- **Where it is written:** an optional block in `portfolio.json`:
  ```json
  "coin_scaling": {"on": true, "measured_on": "active days", "daily_target": 0.01047, "correlation_factor": 1.608,
                   "coin_scalar": {"BTCUSD": 1.345, "...": 0}, "default_scalar": 1.28}
  ```
  **Absent, or `"on": false`: exactly the previous logic.** To switch back, set `"on": false` in a new run (a run
  refuses a changed `portfolio.json` at restart, stage 2's rule).
- **Refused at load, every cause named:** the block not an object; `on` not true or false; `daily_target`,
  `correlation_factor`, a coin's scalar or `default_scalar` (when given) not a number above 0; `measured_on` (when
  given) not text; a coin of the portfolio with no scalar and no `default_scalar` (the coin is named). These checks
  apply when the block is off too, so a block switched on later cannot fail at that moment.
- **Recorded:** when the block is present (on or off), `session.json` gets a key `coin_scaling` with the block as
  read, and `summary.md`'s portfolio line says "coin scaling on/off" with its numbers. When the block is absent, both
  files are written exactly as before. `scales.csv` already holds the scale, scalar and factor included.
- **The portfolio:** `trading-bot/portfolios/v8_20coins_coinscaled/`: v8_20coins' 15 strategy configs unchanged
  (byte-identical), `size` 1, and the block on with the values measured on active days (designer session,
  `strategy_designer_v2/steps_cards/runs/f5_sizing/coin_scaling_active.json`, made on branch `ccr-6624e33e-aakrpv`). The
  first values the brief gave (all days: factor 1.613, default 1.32) were replaced by these at the designer
  session's request before the proof was run. `portfolios/v8_20coins` is unchanged.

## The values, filled by the live tool (2026-12-07)
The operator's go ("1 and 2", 2026-12-07): the block is no longer typed by hand. `trading-bot/live/tools/portfolio_from_research.py`
calls the research's helper (`strategy_designer_v2/steps_cards/orchestration/combine/helper/sizing.py`,
`for_version(version, coins, accepted_fall)`; definitions in `common/sizing.md`) for the coins given and writes:
| In `portfolio.json` | From the helper's result |
|---|---|
| `coin_scaling.on` | true |
| `coin_scaling.coin_scalar` | `coin_factor` (every coin given; a coin with no research record has the default, and is listed in `coins_without_record`) |
| `coin_scaling.default_scalar` | `default_coin_factor` (the median of the coins with a record) |
| `coin_scaling.correlation_factor` | `correlation_factor` (measured on the coins given) |
| `coin_scaling.daily_target` | `reference_daily_vol` |
| `coin_scaling.measured_on` | `measured_on` ("active days") |
| `size` | `max_drawdown_factor` (`03_size.md`) |
| `sizing_source` | the version, the helper's `commit`, `accepted_fall`, `worst_fall_at_the_factors` |
`--accepted-fall F` (default the helper's `ACCEPTED_FALL`, 0.40) changes only the size. `--no-coin-scaling` writes
none of these fields: the file exactly as before.

**v8 on v8_20coins' 20 coins** (`portfolios/v8_20coins_sized/`): correlation factor 1.5697 (1.608 on v8's 25 coins:
fewer coins cancel less); coin factors 0.7729 (DOGE) to 1.4685 (SUI); the six final coins (XLM, SOL, DASH, UNI, LINK,
SHIB) have no research record and take the default 1.2799; size 1.4664. The multiplier per coin (size × coin factor
× correlation factor) is 1.78 to 3.38, mean 2.88. `portfolios/v8_20coins_coinscaled/` (hand-typed, 25-coin
values, size 1) is kept as it was.

## What it does not do
- It does not measure the scalars or the factor itself: the research's helper does; the live tool writes them.
- It does not check that Kraken accepts the positions. With these values, the money behind each coin is about 2 times
  what it was (multiplier 1.24 to 2.36 per coin, mean 2.01 over v8_20coins' coins). On window w30, the money in use
  went from 31 % of the account at most (mean 10 %) to 63 % at most (mean 21 %). `03_bot_parameters.md` measured
  at most 70 % at size 1 over the research's whole period, so with coin scaling the most can be **about 140 % of the
  account**, which needs Kraken's margin. This estimate is not measured: only w30 was run. With the tool's values
  for v8 on 20 coins (mean multiplier 2.88), the same estimate is **about 200 %** of the account at the most.
- Six of v8_20coins' coins have no measured scalar and take the default (1.28): XLM, SOL, DASH, UNI, LINK, SHIB.
  Eleven measured scalars are for coins not in this portfolio, so they are unused: ALGO, ATOM, BCH, CRV, DOT, FIL,
  GRT, LDO, ONDO, PEPE, TAO.

## The proof (before merging)
| Test | Fixed input | Expected |
|---|---|---|
| 1. Off = today | `backtest` runs of `v8_12coins` (the size proof's run) and `v8_20coins`, window w30, 10,000 USD, Kraken's steps of 2026-12-03. Master's code (`03d5b154a4f`) against this branch, the block absent and `"on": false` | every file identical. Allowed differences, each named: `session.json`'s start time and commit, `summary.md`'s title (the run's name); with `"on": false` also the run's copy of `portfolio.json` (it carries the block), `session.json`'s key `coin_scaling` and `summary.md`'s portfolio line |
| 2. On | the same runs with the block on | every record identical (the same decisions); each coin's scale = master's × its scalar × the factor, to rounding; only the scales, the targets, the orders and the account change |
| 3. Suites | the bot's tests and the cards' tests, each run alone; new tests in `trading-bot/tests/test_live_coin_scaling.py` | all pass |

## The proof, run (2026-12-07; `coin_scaling_proof/coin_scaling_proof.py` runs, `coin_scaling_proof/compare.py` compares, `coin_scaling_proof/result.json`)
| Test | v8_12coins (180 instances) | v8_20coins (300 instances) | Verdict |
|---|---|---|---|
| 1. block absent | 199 of 201 files identical; differ: `session.json` (commit, start time), `summary.md` (title only) | 319 of 321; the same two, the same lines | pass |
| 1. `"on": false` | 198 of 201; differ: `portfolio.json`, `session.json` (+ `coin_scaling`, commit, start time), `summary.md` (title, portfolio line) | 318 of 321; the same three | pass |
| 2. on: records | 180 of 180 identical | 300 of 300 identical | pass |
| 2. on: first scales ÷ (master's × scalar × factor) | 1 − 1e-16 to 1 + 7e-16 | 1 − 4e-16 to 1 | pass |
| 2. on: every scale per USD of the account's total, same ratio | 1 − 1.4e-15 to 1 + 3.3e-15 | 1 − 2.7e-15 to 1 + 6e-15 | pass |
| 2. on: the first day's targets, same ratio | 1 − 2.3e-15 to 1 + 2e-14 | 1 − 4e-16 to 1 + 3.4e-14 | pass |
| 2. on: files that differ | `portfolio.json`, `session.json`, `summary.md`, `scales.csv`, `coins.csv`, `account.csv` (nothing else) | the same six | pass |
| 2. on: non-zero orders, master / on | 1,859 / 1,919 | 2,895 / 3,030 | more orders: bigger positions cross Kraken's step more often |
| 2. on: gain after costs on w30, master / on | 90.48 / 212.65 USD | −141.91 / −277.77 USD | about twice, both ways (one window: not a verdict on the change) |
| 3. Suites (each alone, 2026-12-07) | the bot's: **1,781 passed, 16 skipped, 0 failed** (7 min 51 s; 1,797 collected against master's 1,778: the 19 new tests, `test_live_coin_scaling.py`) | the cards': **374 passed, 2 skipped, 0 failed** (7 min 26 s) | pass |

The scales are compared per USD of the account's total after the first day because the total drifts: bigger
positions earn and lose more. The first scales use the same total (10,000) and the same records, so they are compared
directly.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-07 | Coin scaling as specified: an optional block, a switch `on`; absent or off = the previous logic | the operator | "Go. Let's make it parametrized so that we can switch it on/off and back to the previous logic if results are very much deviating" |
| 2026-12-07 | The values measured on active days (factor 1.608, default 1.28), with `"measured_on": "active days"` in the block | the operator, through the designer session | the coin factor measured on the days its strategies hold a position |
| 2026-12-07 | When the block is absent, `session.json` and `summary.md` record nothing new, so the files stay identical to before; when it is present (on or off), they record it | this build | the brief asks for both "off = identical files" and "record whether it is on"; this satisfies both |
| 2026-12-07 | The block filled by the live tool from the research's helper, for the coins traded; `--no-coin-scaling` for the file as before | the operator ("1 and 2"), through the designer session | one source for the numbers, measured on the coins actually traded |
