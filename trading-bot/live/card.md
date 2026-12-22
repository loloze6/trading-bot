# Function card: the portfolio bot (`trading-bot/live/`)

Runs a research portfolio (several strategies on several coins, at fixed weights) in one Kraken Futures account, with
every strategy deciding exactly as in its backtest. Four modes, one more real piece in each: `backtest`, `mock`,
`paper`, `live`. Shaped after `strategy_designer_v2/steps_cards/HOW_WE_DESIGN_A_CARD.md`; sections that do not apply
say why. The business definitions and every decision are in the stage cards of `live_preparation/` (map below); this
card is the entry point for whoever opens the code.

Status (2026-12-04): `backtest`, `mock`, `paper` built and proven (stage 2, `live_preparation/02_build.md`); the size,
the safety stop, `SIGTERM` as a clean stop, one process per run and `live` mode built (stage 3, `03_size.md`,
`03_safety_stop.md`, `03_operations.md`, `03_live_mode.md`); no real order sent before stage 6.

## Business objective, one question
**Does the account earn what the research's portfolio earns, with every strategy deciding as in its backtest, and can
each mode be trusted before the next one adds a real piece?**

## Input
- A portfolio folder: `portfolio.json` (the coins, the strategies with their bar size and weight, the size) and the
  research's strategy configs, unchanged (`live_preparation/02_portfolio_config.md`, `03_size.md`); optionally the
  stop fall (`03_safety_stop.md`) and the coin scaling block (`03_coin_scaling.md`). Written from a
  research version by `live/tools/portfolio_from_research.py`, which also writes the sizing factors (the coin
  scaling block and `size`, from the research's helper and `--accepted-fall`; `--no-coin-scaling` for none:
  `live_preparation/03_coin_scaling.md`, `03_size.md`).
- The mode and the run's name, at launch.
- Prices: the research's files (`backtest`) or Kraken Futures' completed hourly candles (`mock`, `paper`, `live`); with
  the portfolio's field `price_series: joined`, Futures' price with Kraken spot's volume in every mode, the backtest's
  joined series (`02_market_data.md`, "The price series").
- The account: simulated (`backtest`, `mock`) or the real one, read with a key from the environment (`paper`, `live`).

## Output
A run folder `live_runs/<NAME>/` that a reader can audit hour by hour and replay (`02_records.md`); in `live`, the
account's real positions.

## What the bot is (the business definition, in five lines; the words: `02_slice.md`)
1. **Two layers.** Below, one instance per strategy and coin: the backtest's own code, deciding on its own simulated
   account (its record). Above, the portfolio, which only adds.
2. **The slice and the weight:** each coin gets the account ÷ N; each strategy a fixed part of it, its weight.
3. **One target per coin:** each record's holding × a scale set daily at 00:00 UTC (size × weight × account ÷ N ÷ the
   record's value; × the coin's scalar × the correlation factor when coin scaling is on), added per coin: the research's rule 6 written as a position.
4. **One market order per coin, every hour:** target − position, rounded to Kraken's step; self-correcting at the
   next hour.
5. **A stop closes everything; a start begins flat** (`02_stop_restart.md`); what happens in every operational case:
   `03_operations.md`.

## Commands
```
python main.py run_portfolio --portfolio P.json --run NAME --mode backtest --bars own|1h --period windows|continuous --windows wA-wB --start-value 10000
python main.py run_portfolio --portfolio P.json --run NAME --mode mock --days 30 --start-value 10000
python main.py run_portfolio --portfolio P.json --run NAME --mode paper          # needs the read-only key in the environment
python main.py run_portfolio --portfolio P.json --run NAME --mode live --orders on   # real orders: the trading key
python main.py live_check --symbol BTCUSD                                         # read-only: Kraken reachable, the key, the account
python live/tools/portfolio_from_research.py VERSION --coins "BTC, ETH" --out portfolios/<name>
```

## The code, file by file, and the card that specifies it
| File | What it does | Card (`live_preparation/`) |
|---|---|---|
| `portfolio.py` | reads `portfolio.json` and refuses what cannot run; the arithmetic: scale, target, order | `02_portfolio_config.md`, `02_target_per_coin.md`, `02_execution.md`, `03_size.md` |
| `instance.py` | one strategy on one coin: the backtest's strategy, decision code, record and bar builder (`build_book`) | `02_warm_up.md`, `02_target_per_coin.md` |
| `sim_account.py` | the simulated exchange account (`backtest`, `mock`): fills at the hour's close with the backtest's costs | `02_execution.md` |
| `portfolio_run.py` | modes `backtest` and `mock`: warm-up, the hourly cycle, the records; instances in parallel | `02_backtest_mode.md`, `02_mock_mode.md`, `02_clock.md`, `02_records.md` |
| `portfolio_paper.py` | modes `paper` and `live`: the real clock, the real account read; orders computed and recorded (`paper`) or sent and their fills recorded (`live`) | `02_paper_mode.md`, `03_live_mode.md` |
| `safety.py` | the safety stop (the account's fall from its highest value), one process per run (a lock), `SIGTERM` as Ctrl+C | `03_safety_stop.md`, `03_operations.md` |
| `kraken.py` | Kraken Futures: completed candles, the account's value and positions, each coin's step; keys from the environment only; `check`, the read-only connectivity check (`python main.py live_check --symbol BTCUSD`) | `02_market_data.md` |
| `candles.py` | the candles a live run decides on, at its start and each hour: Kraken Futures' own, or the joined series | `02_market_data.md` |
| `tools/warm_up_history.py` | the history a portfolio on the joined prices warms up on, in its folder | `02_market_data.md` |
| `tools/portfolio_from_research.py` | a portfolio folder from a research version | `02_portfolio_config.md` |
| `proof/portfolio_proof.py` | the replay proof: the backtest engine on a session's candles against its records | `02_build.md` |
| `proof/backtest_fingerprint.py` | the backtest unchanged by shared-code changes: fixed backtests compared file by file | `02_build.md` |
| `validation/reading.md` | the measured facts of the earlier one-strategy live path (the live branch, 2026-11-18; removed 2026-12-04, `run_portfolio` does its job), e.g. Kraken publishes an hour's candle within 2 s; kept as history | (git history: this card before 2026-12-04) |

## Storage and naming
The run folder: `02_records.md` (committed: the portfolio's copies and `summary.md`; local: the sessions). Portfolio
folders: `trading-bot/portfolios/<name>/` (`v8_12coins`: the stage 2 tests' portfolio).

## The AI
None: the bot calls no model.

## Quality criteria (each proven, `02_build.md`, `03_size.md`)
1. **Same decisions as the research:** every record identical to the research's own (Test 1: 720 of 720) or byte-
   identical to the backtest engine on the same bars (Test 2: 180 of 180).
2. **Same positions:** each coin within half a step of its target.
3. **Same return before costs:** within 0.1 point over 16 months.
4. **No lookahead:** only candles whose hour has passed; the account read after the decisions.
5. **Backtest unchanged** by shared-code changes.
6. **A mode replays identically** (`mock`, `paper` on a simulated clock).

## Fixed inputs
`portfolios/v8_12coins` (v8's 15 strategies on 12 coins), the research's windows w27 to w30, the research's price
files; Kraken's last 30 days for `mock` (recorded in the run).

## Variants compared
Hour by hour against instances in parallel (identical files, 4 times faster); see `02_build.md`.

## Who judges the output
The operator, from each run's `summary.md` and the build's proofs.

## Done when, with its status
| Mode or mechanism | Done when | Status |
|---|---|---|
| `backtest` | Tests 1 and 2 pass | done (2026-12-03) |
| `mock` | replay identical | done (2026-12-03) |
| `paper` | a 10-day simulated run replays identically; a real run reads the account | offline done; real run: stage 4 (key and host) |
| size | runs without it identical; at 0.5 every target half | done (2026-12-04, `03_size.md`) |
| coin scaling | absent or off: files identical to master; on: the same records, each coin's scale × its scalar × the factor | built 2026-12-07, `03_coin_scaling.md` (proof); not merged |
| safety stop, operational cases | it trips at its fall and the run cannot restart; without it, files identical; `SIGTERM` a clean stop; a second process refused | `03_safety_stop.md` (proof), `03_operations.md` |
| `live` | `03_live_mode.md`'s tests with a fake Kraken; first real orders at stage 6 | built and tested on a fake Kraken (2026-12-04) |

## What this function does not do
It does not choose strategies, weights, coins or sizes: the research and the operator do.
