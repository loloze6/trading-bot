# The `backtest` mode: the new capabilities on the research's own data

(Stage 2, `02_bot_portfolio.md`; the first rung of `02_modes.md`; agreed with the operator 2026-12-03. Words:
`02_slice.md`, `02_warm_up.md`, `02_target_per_coin.md`, `02_execution.md`.)

## Business objective, one question
**Run on the research's own prices, does the bot's new portfolio layer reproduce the research exactly (each
strategy on each coin, and the portfolio's return), and does the path live will use (bars built from hourly candles,
one continuous run) work?**

## What it is
The bot's portfolio code, unchanged, with three pieces simulated: the prices come from the research's files in
`trading-bot/local_data/`, the clock runs as fast as the machine allows, and the exchange account is simulated (fills
at the hour's close with the backtest's costs: Kraken futures fee and the coin's slippage, `config/cost_model.json`;
the exchange's steps applied, as live). Everything else is the code that will trade: the instances and their records
(`02_target_per_coin.md`), the warm-up (`02_warm_up.md`), the hourly cycle (`02_clock.md`), the targets and orders
(`02_execution.md`), the stop and restart (`02_stop_restart.md`), the records (`02_records.md`).

## Its two settings (backtest mode only)
| Setting | Values | What it does | Reuses |
|---|---|---|---|
| **Bars** | `own` | each instance reads the research's file at its own bar size, `kraken_<COIN>_<bar>.csv` (daily, 4h, 1h): exactly the research's input | the backtest's own reading of the files |
| | `1h` | every instance reads the coin's hourly file and builds its bar from it, as live does | the bot's existing "fetch at one size, build another" (`DataManager`, `fetch_interval_seconds`, CUL-250) |
| **Period** | `windows` | the research's windows (`04_backtest/windows/research_2016.json`), named by number (`w27` to `w30`), each a start and a stop: warm-up before the window, flat at its start, every position closed at its end, the next window a new start (the restart rule, `02_stop_restart.md`): the research's own set-up | the restart rule |
| | `continuous` | one start at the first window's start, running to the last window's end | — |

Command (periods named by window, never by date, CLAUDE.md):
```
python main.py run_portfolio --portfolio portfolios/<name>/portfolio.json --mode backtest --run NAME \
    --bars own|1h --period windows|continuous --windows w27-w30 --start-value 10000
```
`--start-value`: the simulated account's total at each start (the research starts each strategy at 1,000; the
portfolio's result does not depend on it, except through the exchange's steps).

**As built (2026-12-03, `trading-bot/live/portfolio_run.py`):** each instance's warm-up is loaded from the day the
backtest computes (`run_backtest`: 2 × `required_bars` bars before the start, as a day), so its records can equal the
research's; its candles are the research's files, read as the backtest reads them (`fetch_historical_data`, local file
only). The exchange steps come from Kraken's instruments list at the run's start and are written in `session.json`.

## The two tests (agreed)
| | Test 1: the research reproduced | Test 2: the live path |
|---|---|---|
| Settings | `--bars own --period windows` | `--bars 1h --period continuous` |
| P1, decisions | for every strategy on every coin and window, the chart file made from its record by the research's own `chart_files.py` is **byte-identical** to the research's common record (`04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz`, that coin and window): same engine, files, config, warm-up and costs, no rerun of the research needed | every record identical to the backtest engine run on the same hourly file, over the same continuous span, from the same warm-up start (`run_backtest` with `fetch_interval_seconds` 1h) |
| P2, positions | after each hour's orders, every coin's position within one step of its target | the same |
| P3, return | the simulated account's daily return against rule 6 computed from the same records (`combine.py`'s arithmetic, the portfolio's weights and N) | the same |
| Reported (no pass) | the portfolio's measures on these windows (Sharpe, yearly, worst fall) | Test 2 against Test 1: what one continuous run and hourly-built bars change |
P1 must hold exactly. P2 and P3: the differences allowed are the rounding to the exchange's steps and the fees netted
per coin; their tolerance is written before the run (in the build's proof file).

**Open (found 2026-12-21):** the code passes P2 at **half** a step, not one (`live/proof/portfolio_proof.py`: the largest
gap at most 0.5 of a step); its own docstring still says one step.

## The test's coins and windows (measured from the research's records, 2026-12-03)
Every strategy trades every coin, and a start refuses an instance whose data or warm-up is missing (B.1, B.3). So
the test uses coins and windows where **all 15 v8 strategies** have a research record (the research's own data and
warm-up rule, `common/data_use.md` section 3) and that have hourly files (16 coins):
| Windows | Coins usable by all 15 strategies |
|---|---|
| w13 to w17 (2020 to 2021) | 6: BTC, ETH, LTC, XMR, XRP, ZEC |
| w22, w23 (2023) | 9 |
| w26 (2024) | 11 |
| **w27 to w30 (2024 to 2025)** | **12: AAVE, ADA, AVAX, BTC, DOGE, ETH, INJ, LTC, TRX, XMR, XRP, ZEC** (13 with NEAR from w29) |
| w31, w32 (2026) | none (the hourly files end before) |
**Recommended:** both tests on the 12 coins over w27 to w30 (four windows, contiguous): the most coins, the latest
research data. The test portfolio: v8's 15 strategies and weights, on these 12 coins (written by the tool of
`02_portfolio_config.md`).

## Parked
- A longer Test 1 (e.g. 6 coins over w13 to w30), if the first passes and more evidence is wanted.
- Instances left out window by window as the research does (instead of refusing): parked with B.3.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Both bar settings (`own`, `1h`) and both periods (`windows`, `continuous`) as backtest-mode settings; Test 1 own + windows, Test 2 1h + continuous | the operator | "Possibly both capability based on backtest parameters, then first test on daily data, second hourly"; "Same for second question with both capabilities and test 1 and 2" |
| 2026-12-03 | The backtest mode written up first | the operator | "Yes, write backtest mode up" |
