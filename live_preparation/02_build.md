# Stage 2: the build, step by step, with each step's proof

(The operator's go, 2026-12-03: "Yes go for the test", after features B.1 to B.8 and the `backtest` mode were agreed:
`02_bot_portfolio.md`. Shared code (`trading-bot/`): each step's proof below, as CLAUDE.md asks; merging into master
stays the operator's go.)

## Step 1: the live branch merged (`live-kraken-futures` into `live-prep-bot-portfolio`)
**What changed.** The operator's live mode (one strategy, one coin, Kraken Futures) joins this branch:
`trading-bot/live/` (runner, kraken, proof), `live_runs/` (its three paper runs' settings and summaries), and its
changes to shared files: `core/launcher.py` (`build_risk_and_forecast_managers` as a function), `core/trading_bot.py`,
`data/data_manager.py` (`ingest_completed_rows`), `execution/execution_handler.py` and `execution/portfolio_info.py`
(the Binance live code removed), `main.py` (`run_live`, `live_check`), `config/settings.py`, `requirements.txt`
(`python-binance` and `python-dotenv` removed, `truststore` added).
Since (the clean-up, 2026-12-04, `03_bot_parameters.md`): `live/runner.py`, `run_live` and the three paper runs'
folders removed; `build_book` is in `live/instance.py`.
Two resolutions: `.gitignore` (both sides' lines kept); `live/runner.py` takes the backtest's gap rule for its bar size
(`default_gap_policy(interval)`; master had replaced the fixed `DEFAULT_GAP_POLICY` since the live branch was made).

**What it changes elsewhere.** Nothing a backtest reads: the proof below. The research's helpers do not import the
removed Binance code (the cards' suite passes). A Binance live run (`main.py run_bot`) no longer exists (it was not
usable: `02_bot_portfolio.md`, E.2).

**Proof (2026-12-03, pinned venv).**
| Check | Before (this branch) | After (merged) | Result |
|---|---|---|---|
| Fixed backtests, file by file (`live/proof/backtest_fingerprint.py`: BTCUSD daily, two fold-A windows; hourly candles combined into daily) | run | run | 24 of 24 files identical; allowed differences: `created_utc`, `git_sha`, `run_id` |
| Fixed backtests of v8's 4h strategy (092-01) and one 1h strategy (018-05) on BTCUSD, window w28 (scratch script, same compare) | run | run | 16 of 16 files identical; the same allowed differences |
| Bot suite (`cd trading-bot && pytest -q`) | 1,702 passed, 8 skipped | 1,708 passed, 8 skipped (the 6 live tests added) | 0 failed |
| Cards' suite (`pytest -q strategy_designer_v2/steps_cards`) | | 338 passed | 0 failed |

## Step 2: the portfolio run in `backtest` mode (built 2026-12-03)
**What was built** (all new, in `trading-bot/live/`; no shared file changed beyond `main.py`'s new command):
| File | What it is |
|---|---|
| `portfolio.py` | the portfolio file read and refused with every cause (`02_portfolio_config.md`); the three pure functions: scale, target, order (rounded to the nearest step) |
| `instance.py` | one strategy on one coin: the backtest's own pieces (`runner.build_book`), fed through the live path (`ingest_completed_rows`); what the portfolio reads from its record (coins held, value) |
| `sim_account.py` | the simulated exchange account of `backtest` and `mock` (cash, one position per coin, fills with the coin's slippage and the fee) |
| `portfolio_run.py` | the hourly cycle (`02_clock.md`) and the `backtest` mode (`02_backtest_mode.md`: bars `own`/`1h`, period `windows`/`continuous`) |
| `kraken.py` | + `instrument_steps`: each coin's step from Kraken's public instruments list |
| `tools/portfolio_from_research.py` | a portfolio folder from a research version (configs copied unchanged; bar from the plan's `data-bar`) |
| `proof/portfolio_proof.py` | P1 (against the research's records, or the engine's), P2, P3 |
| `main.py` | `run_portfolio` (only `--mode backtest` accepted until the next modes are built) |
The test portfolio: `trading-bot/portfolios/v8_12coins/` (v8's 15 strategies and weights; the 12 coins of
`02_backtest_mode.md`).

**A trial first** (2 strategies, one daily and one hourly, on BTC and ETH, window w28; scratch run): P1 4 of 4 records
identical to the research's; P2 the largest gap left 0.494 of a step; P3 119 days, daily difference at most 0.000018,
cumulative 2.6048 % against rule 6's 2.6065 %. Found on the way: the research's chart files are made from the engine's
`bars.csv`, which rounds to 6 decimals (`reporting/run_artifact.py`, `write_bars_csv`); the proof writes our records the
same way before comparing (the instance's own record is byte-identical to the engine's `portfolio_states.csv`).

**Tolerance, written before the tests run** (P1 must hold exactly; P2 by construction):
- P3, each day: |the account's return − rule 6's| at most **0.0005** (0.05 %). Why: rounding to the step leaves at most
  half a step per coin (BTC: about 5 USD at 100,000 USD; on a 10,000 USD account a 5 % day moves it 0.0025 %), and the
  netted fees only lower the account's costs.
- P3, over the whole test: |the account's cumulative return − rule 6's| at most **0.005** (0.5 point).

## Step 3: the `mock` mode (built 2026-12-03, while Tests 1 and 2 run)
**What was built:** `live/portfolio_run.py`, `run_mock_mode` (the candles of every coin fetched once through the live
function `kraken.fetch_completed_candles`, recorded in `candles/<COIN>.csv`, served hour by hour on a simulated clock;
the same cycle and simulated account as `backtest`); the one-start code takes its candles from a function, so both
modes share it; `live/proof/portfolio_proof.py` kind `replay` (the backtest engine on the recorded candles, its
per-bar record against each instance's, byte for byte); `main.py run_portfolio --mode mock --days N`.
**Proof so far:**
| Check | Result |
|---|---|
| A real mock run: 2 strategies (074-01 daily, 018-05 hourly) on BTC and ETH, the last 10 days, Kraken Futures' candles (scratch run) | P1 4 of 4 records byte-identical on replay; P2 the largest gap left 0.474 of a step; P3 9 days, daily difference at most 0.000002, cumulative 0.0236 % against rule 6's 0.0234 %: PASS |
| `tests/test_live_portfolio.py`: + a mock run offline (a fake Kraken serving the local hourly files; nothing served after the period's end; replay identical) | 12 passed |

**Test 1, first attempt (2026-12-03): stopped at the second window's start** (`KeyError 'AAVEUSD'`). Window w27 had
run: its P1 read 180 of 180 records identical to the research's. The defect: closing a window's positions could leave
a float remainder (e.g. 1e-17 coins) in the simulated account, which the next start then valued before any price of
that coin was known. Fixed in `live/sim_account.py` (a position is rounded to 12 decimals after each fill, as the
exchange holds whole steps; the account keeps each coin's last price) with its test (13 passed). Test 1 rerun from
the start; Test 2 (one start) was not affected and kept running.

## Step 4: the instances computed in parallel in `backtest` and `mock` (the operator's go, 2026-12-03: "Yes, parallelize after the tests")
**What changed** (`live/portfolio_run.py`): an instance never reads the account, so in `backtest` and `mock` a start
can compute every instance through the whole start first, one worker process per core (pass 1), then run the same
hourly cycle on their decisions (pass 2: each decision applied at the hour of the candle that closed its bar; the
marks from the same candles). `--workers` (default: the machine's cores; `1`: the instances fed hour by hour inside the
cycle, the shape `paper` and `live` use). The cycle's code (scales, targets, orders, records) is the same in both.
**Proof so far:** a small run (2 strategies, 2 coins, windows w28 and w29), hour by hour and with 2 workers: 17 of 17
files byte-identical (records, trades, scales, coins, account; `session.json` apart from its start time); kept as a
test. The full proof (Tests 1 and 2 rerun in parallel, compared file by file with their hour-by-hour runs) once they end.

## Test 1 (2026-12-03): the research reproduced, v8's 15 strategies on 12 coins, windows w27 to w30
Run in parallel (3 workers), 29.5 minutes: `trading-bot/live_runs/test1_v8_12coins_w27-w30/` (its summary committed;
the sessions on the machine). The account: 10,000 → 12,511.49 USD.
| Check | Result | Tolerance (written before) | Verdict |
|---|---|---|---|
| P1 decisions | 720 of 720 records (180 instances x 4 windows) identical to the research's common records, line by line | exact | pass |
| P2 positions | the largest gap left: 0.4999 of a step (XRPUSD) | at most 0.5 | pass |
| P3, each day | 483 days; the largest daily difference 0.000245, the mean 0.000022 | at most 0.0005 | pass |
| P3, cumulative | the account +25.16 %, rule 6 +23.94 %: 1.22 points | at most 0.5 point | **fail** |
**Why P3's cumulative check fails (measured):** the account nets the orders of the strategies on each coin; it traded
466,994 USD against 566,493 USD for the records' own trades at their scale (82 %), and so paid 505.6 USD of fees and
slippage against 617.1 USD: 111.5 USD saved, 1.11 % of the start, in the account's favour. The rest (about 0.1 point)
is rounding. The tolerance's reasoning ("the netted fees only lower the account's costs") was right in direction but
did not size the effect; the result stays a fail against the tolerance written before the run. Proposed to the
operator: P3 against rule 6 recomputed with the account's own costs, so that only rounding remains.

## Test 2 (2026-12-03): the live path, every bar built from hourly files, one continuous start over w27 to w30
Run hour by hour (one process), 67 minutes: `trading-bot/live_runs/test2_v8_12coins_w27-w30/`. The account: 10,000 →
12,532.82 USD.
| Check | Result | Tolerance | Verdict |
|---|---|---|---|
| P1 decisions | 177 of 180 records byte-identical to the backtest engine's (`run_backtest`, hourly candles combined); the 3 others (never traded) equal in every value, written `1000.0` where the engine writes `1000` | exact | values pass; the writing fixed (below) |
| P2 positions | the largest gap left: 0.4999 of a step | at most 0.5 | pass |
| P3, each day | 486 days; the largest daily difference 0.000246, the mean 0.000022 | at most 0.0005 | pass |
| P3, cumulative | the account +25.33 %, rule 6 +24.12 %: 1.21 points | at most 0.5 point | **fail**, as Test 1: the netting's saved fees |
**Fixed:** a record now starts at the backtest's own number (`DEFAULT_INITIAL_BALANCE`, `1000`) instead of `1000.0`
(`live/instance.py`). Test 2 rerun in parallel with the fix (4 workers), to be compared file by file with this run.

## P3 redefined (the operator, 2026-12-03: "Recommended one"): before costs on both sides
The account and rule 6 compared before costs (each side's own fees and slippage added back), so that the netting's
saving no longer counts as a difference and only rounding remains; the comparison after costs is still shown. The same
tolerance (0.0005 a day, 0.005 in total). Recomputed on the two runs:
| Run | P3 before costs (the pass) | P3 after costs (shown) | Verdict |
|---|---|---|---|
| Test 1 | 483 days; daily max 0.000051; cumulative 30.70 % vs 30.60 % (0.09 point) | 25.16 % vs 23.94 % | **pass** (P1, P2, P3) |
| Test 2 | 486 days; daily max 0.000047; cumulative 30.88 % vs 30.81 % (0.07 point) | 25.33 % vs 24.12 % | P2, P3 pass; P1's 3 records written `1000.0`: fixed, its parallel rerun to confirm |

## Test 2 rerun in parallel (4 workers), 19 minutes (hour by hour: 67): `live_runs/test2p_v8_12coins_w27-w30/`
- The 3 records written `1000.0` are now byte-identical to the engine's: **180 of 180 records byte-identical**.
- Against the hour-by-hour run, file by file: 203 of 209 files identical; 6 differ: the 3 records (the `1000` writing)
  and `scales.csv`, `coins.csv`, `account.csv`, whose values differ by at most 0.00000000001 USD. Cause: the
  hour-by-hour run started before two fixes of the day (the account's position rounded after each fill, the record's
  start written `1000`), the parallel run has both; so this comparison mixes two code versions. A clean comparison
  (the hour-by-hour run again, with today's code) is running: `live_runs/test2s_v8_12coins_w27-w30/`.

## Step 5: the `paper` mode (built 2026-12-03, in parallel with the runs: "Parallelize")
`trading-bot/live/portfolio_paper.py` (launch, the hourly cycle on the clock, the stop; the real account read through
`kraken.account`, two requests for all coins), `main.py run_portfolio --mode paper` (refused without the read-only key),
`portfolio_proof.py` kind `paper` (replay per bar size's cut-off, timing, completeness). Test: a 10-day paper run on a
simulated clock with a fake Kraken and a fake account: PASS (`02_paper_mode.md`, "Tested").

## Step 4's full proof (2026-12-03): Test 2 hour by hour with today's code, against Test 2 in parallel
`live_runs/test2s_v8_12coins_w27-w30/` (one process, 67 minutes) against `live_runs/test2p_v8_12coins_w27-w30/` (4 workers,
19 minutes): **209 of 209 files byte-identical** (180 records, their trades files, scales, coins, account;
`session.json` apart from its start time). The parallel computation of the instances changes nothing.

## The mock test (2026-12-03): v8's 15 strategies on 12 coins, the last 30 days, Kraken Futures' own candles
`live_runs/mock_v8_12coins_last30d/` (2 workers, 10 minutes; the candles fetched once through the live function). The
account: 10,000 → 10,067.05 USD.
| Check | Result | Verdict |
|---|---|---|
| P1 decisions | 180 of 180 records byte-identical to the backtest engine replaying the recorded candles | pass |
| P2 positions | the largest gap left: half a step | pass |
| P3 before costs | 29 days; daily max 0.000055; cumulative 0.989 % vs 0.987 % | pass |
| P3 after costs (shown) | 0.676 % vs 0.645 % (the netting's saving) | |
