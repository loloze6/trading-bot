# Stage 2, the bot runs a portfolio: the session's report (2026-12-03)

Branch `live-prep-bot-portfolio`, pushed; **nothing merged into master** (the operator's go, CLAUDE.md; merged
2026-12-04, `03_bot_parameters.md`). The session
closes here (the operator, 2026-12-03). The specification: `02_bot_portfolio.md` and its feature cards; the build and
its proofs: `02_build.md`.

## What was asked
"What must the bot have to run a portfolio (several strategies on several coins at once, at fixed weights, as the
research's portfolio is built), what exists today, what is missing?" The operator: detailed specification first,
standard, simple, clean; capabilities, not parameters (coins, weights, account size come from the launch file; stage 3
chooses them).

## The design, in five lines (agreed feature by feature with the operator)
1. **Two layers.** Below: one instance per strategy and coin, the backtest's own code unchanged, deciding on its own
   record (the backtest's simulated account). Above: the portfolio, which only adds.
2. **The slice and the weight** (`02_slice.md`): each coin gets account ÷ N; each strategy a fixed part of it, its
   weight (research rule 5, confirmed fixed in the code and in the data).
3. **One target per coin** (`02_target_per_coin.md`): each record's holding × a scale set daily at 00:00
   (weight × account ÷ N ÷ the record's value), added per coin: research rule 6 written as a position.
4. **One market order per coin, every hour** (`02_execution.md`, `02_clock.md`): target − position, rounded to the
   exchange's step; self-correcting at the next hour.
5. **Four modes, one real piece added at a time** (`02_modes.md`): `backtest` (research files) → `mock` (Kraken's
   candles, fast) → `paper` (real clock and account, no order) → `live` (orders).

## The cards (all in `live_preparation/`)
| Card | Feature | Status |
|---|---|---|
| `02_bot_portfolio.md` | the whole: mechanism, features' status, parked list, decisions, measured state of the code | in force |
| `02_slice.md` | slice, weight, part, what a strategy invests, the account's position | agreed |
| `02_portfolio_config.md` | B.1 the launch file: `portfolio.json` on top of unchanged strategy configs | closed |
| `02_market_data.md` | B.2 one hourly feed per coin, on the clock | closed |
| `02_warm_up.md` | B.3 exactly 2 × `required_bars` per instance, readiness on a copy, refuse to start | closed |
| `02_target_per_coin.md` | B.4 records, daily scale, target per coin | closed |
| `02_execution.md` | B.5 market orders, exchange step, every coin every hour | closed |
| `02_clock.md` | B.6 the hourly cycle | closed |
| `02_stop_restart.md` | B.7 close at stop, start flat at restart | closed |
| `02_records.md` | B.8 the run folder | closed |
| `02_modes.md` | B.9 the four modes | agreed |
| `02_backtest_mode.md`, `02_mock_mode.md`, `02_paper_mode.md` | the first three modes | built |
| `02_build.md` | each build step with its proof | the record |

## What was built (`trading-bot/`, the operator's go "Yes go for the test", then "Parallelize")
| Step | What | Proof |
|---|---|---|
| 1 | the operator's `live-kraken-futures` branch merged (two resolutions) | fixed backtests 40 of 40 files identical before and after; bot suite 1,708 passed; cards' suite 338 passed |
| 2 | the portfolio run in `backtest` mode (`live/portfolio.py`, `instance.py`, `sim_account.py`, `portfolio_run.py`, `tools/portfolio_from_research.py`, `proof/portfolio_proof.py`; `main.py run_portfolio`) | Tests 1 and 2 below |
| 3 | `mock` mode | the mock test below |
| 4 | instances computed in parallel in `backtest` and `mock` | 209 of 209 files identical to hour by hour (Test 2, full size) |
| 5 | `paper` mode (`live/portfolio_paper.py`; real account read, orders recorded not sent) | a 10-day run on a simulated clock: replay identical, every cycle within 60 s, no hour missed |
Final bot suite (2026-12-03): **1,723 passed, 8 skipped, 0 failed** (`tests/test_live_portfolio.py`: 15 tests).

## The results on v8 (15 strategies, 12 coins: AAVE, ADA, AVAX, BTC, DOGE, ETH, INJ, LTC, TRX, XMR, XRP, ZEC)
| Test | Decisions (P1) | Positions (P2) | Return before costs (P3) | Verdict |
|---|---|---|---|---|
| Test 1: research files, each strategy its own bar size, windows w27 to w30, a flat restart each | **720 of 720 records identical to the research's common records** | within half a step | 0.09 point over 16 months; every day within 0.005 % | pass |
| Test 2: bars built from hourly files, one continuous run | **180 of 180 byte-identical to the backtest engine** | within half a step | 0.07 point; every day within 0.005 % | pass |
| Mock: Kraken Futures' own candles, the last 30 days | **180 of 180 identical on replay** | within half a step | 0.002 point | pass |
**After costs (shown):** the account earns more than the research's arithmetic (Test 1: +25.16 % against +23.94 %):
netting the strategies' orders per coin cut turnover by 18 % and saved 1.11 % of the start in fees and slippage. P3
was first written after costs and failed its tolerance for that reason; the operator chose to compare before costs
on both sides (`02_build.md`).
**Speed:** Test 1 in 29.5 minutes in parallel (3 workers); Test 2 19 minutes (4 workers) against 67 hour by hour.

## Defects found and fixed during the build (each in `02_build.md`)
- The live branch did not run as merged (`DEFAULT_GAP_POLICY` replaced on master): the backtest's gap rule per bar size.
- The research's chart files come from `bars.csv` rounded to 6 decimals: the proof writes records the same way.
- A float remainder after closing a window stopped Test 1's first attempt: positions rounded after each fill.
- A record's start written `1000.0` instead of `1000` (3 records that never traded): the backtest's own number.

## Decisions of the operator (2026-12-03)
Build on the live branch (merged); capabilities, not parameters; one `portfolio.json` on top of unchanged strategy
configs, no per-strategy coins (the data and the warm-up decide which pairs can run); refuse to start when an instance
is not warmed; one hourly request per coin, on the clock; one record per strategy and coin, scaled daily; the
backtest's rebalancing rule; market orders, the exchange's own step, nearest; every coin every hour; close at stop,
start flat at restart; the run folder; four modes, `paper` reading the real account; backtest's two settings and
two tests; mock fetched once, `--days N`; P3 before costs; instances in parallel in backtest and mock; holdout not a
matter for these cards. The operator's remark on rule 5 (a weight per box) was sent to the research designer.

## Open, for the next session
Done since: `live` mode and the merge (2026-12-04, `03_bot_parameters.md`); a real `paper` run (from 2026-12-06,
`04_hosting.md`).

| Topic | Where |
|---|---|
| **`live` mode** (orders sent): the trading key, a refused or partly filled order, a safety switch at launch (e.g. `--orders on`), tests with a fake Kraken; first real orders only at stage 6 | `02_modes.md` |
| **Merge into master**: the operator's go, with `02_build.md` | CLAUDE.md |
| A real `paper` run: needs the read-only key on the host | stage 4 |
| Parked: funding recorded per coin; orders refused or partly filled; margin and leverage; a not-warmed instance left out instead of refusing; data missing for hours; resume by replay; a cycle longer than an hour | `02_bot_portfolio.md`, part C, and each card's "Parked" |
| For stage 3: the coins (the warm-up decides which can run: TAO short for one v8 strategy until about mid-February 2027), the account size (exchange steps from 0.003 to 7.16 USD), risk limits | `00_plan.md` |
