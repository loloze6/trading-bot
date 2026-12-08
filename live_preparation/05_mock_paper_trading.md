# Stage 5: the bot as it will trade, played fast on the unseen months (the mock)

(`00_plan.md`, stage 5. Words: `02_mock_mode.md` (the mock mode), `02_slice.md`, `02_target_per_coin.md`,
`02_execution.md`, `03_safety_stop.md`, `03_coin_scaling.md`; the research's shared definitions in
`strategy_designer_v2/steps_cards/common/`: `measures.md`, `contribution.md`, `sizing.md`, `leverage.md`.)  
Status: **specified and built 2026-12-08** (the operator's six decisions, "approve all six"); rehearsed in a design
session (`strategy_designer_v2/steps_cards/runs/STAGE5_MOCK_BUILD_RUN.md`); **the run itself: on the host, launched by
the hosting session** (the launch sheet below).

## Business objective, one question
**Before real money: how would the bot, exactly as it will trade (the final portfolio, the account's money, its stop
and its cap), have acted and earned on the months no research window used, and does it decide exactly as the backtest
on those same candles?**

## The words
| Word | Meaning |
|---|---|
| **The unseen months** | every day after the research's last window (`04_backtest/windows/research_2016.json` ends 2026-08-31): from 2026-09-01 to the day before the run. No research choice read them |
| **The mock run** | `main.py run_portfolio --mode mock` (`02_mock_mode.md`): Kraken Futures' completed hourly candles fetched once from the earliest warm-up start, then served hour by hour on a simulated clock to the bot's own code; a simulated account fills each order at the hour's close with the backtest's costs (`live/sim_account.py`) |
| **The final portfolio** | `trading-bot/portfolios/v8_24coins/portfolio.json`: v8's 15 strategies on the 24 tested coins; size 0.9357, coin scaling on (coin scalars 0.77 to 1.43, correlation factor 1.5633), the safety stop at a 40 % fall, the cap at 3 x the account |
| **The account's money** | 538 USD, the real account's amount (2026-12-08): 22.42 USD per coin (538 / 24) |
| **The replay** | `live/proof/portfolio_proof.py RUN replay`: the backtest engine replays the run's recorded candles for every strategy and coin; P1 its record against the bot's, byte for byte; P2 the account's positions against the targets; P3 the account's return against the records' arithmetic (rule 6) |
| **The expected range** | what every stretch of the same length earned in v8's records on these 24 coins at this file's sizing and account, after costs: its median, 10th and 90th percentiles (below) |
| **Holding the coins** | the same 24 coins, equal weight, rebalanced daily, on the same days (`measures.md`) |
| **The report** | `report.md` in the run folder, written by `live/tools/run_report.py` from the run's files only (below) |

## Today (2026-12-08, measured)
| Piece | State |
|---|---|
| The mock mode | built in stage 2 (`02_mock_mode.md`): 30 days, 12 coins, 2 workers in 10 minutes; replay 180 of 180 identical |
| Sizing, stop, cap in the mock | read from `portfolio.json` (`Portfolio.multiplier`, `live/safety.py`, `live/portfolio.py` `cap`) |
| The final portfolio | on master, 498e2eb7722 |
| Kraken from a design session | reachable (the instruments list and the hourly charts answered, 2026-12-08) |
| The host | 2 vCores, 4 GB; the `paper` run uses about 1.2 GB: one worker for the mock |
| The report | none before this card: `summary.md` gives the end total only |

## The operator's decisions (2026-12-08, "approve all six")
| # | Decision | The operator's choice |
|---|---|---|
| 1 | The period | every day after the research's last window: 2026-09-01 to the day before the run (98 days for a run on 2026-12-08) |
| 2 | The money | the account's real amount, 538 USD (`--start-value 538`) |
| 3 | The portfolio | `trading-bot/portfolios/v8_24coins/portfolio.json`, unchanged |
| 4 | The report | one standard tool writing a readable `report.md` from a run's files, reusable for stage 6's daily reading; the research's shared definitions so the numbers compare |
| 5 | The pass, written before the run | (a) must pass: the bot's decisions identical to the engine's (P1), with P2 positions and P3 return; (b) for reading only: the profit against the expected range |
| 6 | Where | on the host, one worker (`--workers 1`) |

## The run (the launch sheet)
Run on the host, from `trading-bot/`, with the bot's venv (`VENV_PYTHON`), after the branch carrying this card is on
the host. The period's length is computed from today's date (UTC):
```
cd trading-bot
DAYS=$(( ( $(date -u +%s) - $(date -u -d 2026-09-01 +%s) ) / 86400 ))      # 2026-09-01 to yesterday
RUN=stage5_mock_$(date -u +%Y%m%d)
VENV_PYTHON main.py run_portfolio --portfolio portfolios/v8_24coins/portfolio.json --run $RUN --mode mock \
    --days $DAYS --start-value 538 --workers 1
VENV_PYTHON live/proof/portfolio_proof.py live_runs/$RUN replay 0.0005 0.005
VENV_PYTHON live/tools/run_report.py live_runs/$RUN \
    --expected ../strategy_designer_v2/steps_cards/runs/stage5_mock/expected_range.json
```
(The rehearsal's duration and memory, below, say what to expect.) The run folder `live_runs/$RUN/` holds the files;
`report.md` is what the operator reads; `proof.json` the pass (a).

## The pass, written before the run
**(a) Must pass: the bot as the backtest.**
| # | What | Pass |
|---|---|---|
| P1 | every strategy on every coin decides as the backtest engine on the same candles (the replay) | **360 of 360** records byte-identical (15 strategies x 24 coins) |
| P2 | the account holds the targets | every coin within half a step, every hour |
| P3 | the account earns the records' arithmetic (rule 6 with the file's sizing), before costs on both sides | at most 0.05 % a day and 0.5 point in total (`02_build.md`) |
A failure of (a) is a defect of the bot: found and fixed before stage 6.

**(b) For reading only: the profit against the expected range.** No pass and no fail: a 98-day stretch is short and the
range is wide (below). The reading says where the run sits; a result far outside it (beyond the 10th or 90th
percentile) is looked into, not judged.

## The expected range (for (b))
v8's records on the 24 coins (step 9's common records; the final test's for XLM, SOL, UNI, LINK, SHIB), rule-5
weights, rule 6, at this file's sizing (each coin's multiplier: size x coin scalar x correlation factor), rounded to
Kraken's units at 538 USD (22.42 USD a coin), after the measured costs (taker fee + half the spread + the slippage at
the order size, the coin ranking's order books): the coin-choice tool's arithmetic
(`live_preparation/coin_choice/helper/backtest.py`), the multiplier taken from the file
(`strategy_designer_v2/steps_cards/runs/stage5_mock/expected_range.py`, its result `expected_range.json`). Every
stretch of 98 consecutive days, 2016-01-02 to 2026-08-31:

| Stretches of 98 days | Number | Return p10 / median / p90 | Sharpe p10 / median / p90 | Worst fall p10 / median / p90 | Share that lost |
|---|---|---|---|---|---|
| All years | 3,767 | −2.7 % / +7.2 % / +33.1 % | −0.81 / 1.98 / 4.59 | 2.7 % / 5.3 % / 12.3 % | 19 % |
| From 2022 | 1,593 | −4.0 % / +3.0 % / +27.9 % | −1.50 / 1.02 / 3.99 | 3.1 % / 5.4 % / 10.7 % | 34 % |
| From 2022, after the engine's costs (what the mock charges) | 1,593 | −4.7 % / +2.0 % / +26.4 % | −1.84 / 0.74 / 3.84 | 3.3 % / 5.7 % / 11.1 % | 40 % |
| Holding the 24 coins, from 2022 | 1,593 | −41.8 % / −5.9 % / +60.3 % | −2.11 / −0.03 / 3.01 | 19.3 % / 30.3 % / 50.4 % | 58 % |

The whole span (10.6 years) at this sizing: Sharpe 2.20, worst fall 17.2 % (v8 in the research: Sharpe 2.16).  
Not in the range's arithmetic: the cap and the safety stop (the records have neither); 8.6 % of the held coin-days
round to no position at 22.42 USD a coin. 31 single days are missing between windows (a window's first day has no
return): a stretch is 98 days of returns.  
**Reading it in profit (538 USD):** from 2022, the median stretch earns about +16 USD, one in ten loses more than
about 22 USD, one in ten earns more than about 150 USD; one stretch in three loses.

## The report (`live/tools/run_report.py`)
**Why this name and place:** `live/tools/` holds the bot's tools run by hand on its files (`portfolio_from_research.py`);
the report reads a run of any mode (`backtest`, `mock`, `paper`, `live`), so it is named after the run, not the mock.
It reads only the run folder and writes `report.md` there (its test: every other file unchanged). It shows:
| Part | What | Definition |
|---|---|---|
| The result | start, end, profit, return, Sharpe, worst fall (daily values and every hour), days up and down; holding the coins beside it | `measures.md` (Sharpe: daily mean over deviation x sqrt 365); `leverage.md` 5 (fall) |
| Against the expected range | the range's percentiles beside the run's return, Sharpe, worst fall (`--expected`) | this card |
| The proof | P1, P2, P3 and PASS or FAIL, from `proof.json` when present | `02_mock_mode.md` |
| Per coin | what the account earned there (the cash its fills moved, plus the position left at the last mark; they add up to the account's change exactly), orders, traded, fees, slippage | |
| Costs and rounding | fees and slippage in USD and in % of the start; turnover; the coin-hours whose target rounded to no position; the mean gap left | `02_execution.md` |
| Per strategy | its contribution: weight x the coin's multiplier x the record's daily return / the number of coins, summed; the gap to the account's sum shown | `contribution.md`, `03_coin_scaling.md` |
| Orders, cap, stop | leverage every hour (mean, highest); the hours the cap acted and its smallest factor; the stop: tripped or not, the worst hourly fall against 40 % | `leverage.md`, `03_safety_stop.md` |
| Day by day | the account's value at each day's end, its return, holding's, the records' | |
Stage 6 reuses it on the live run (fills from `fills.csv`); its daily comparison with this run is stage 6's to specify.

## The rehearsal (design session, 2026-12-08)
(Filled after the rehearsal: `STAGE5_MOCK_BUILD_RUN.md`.)

## What this stage does not do
It does not judge the strategies (the final test did); it does not choose a coin, a size or a limit (stage 3 and the
operator did); it sends no order.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-08 | The six decisions above: the unseen months to the day before the run; 538 USD; v8_24coins; one report tool; the pass (a) replay P1 to P3, (b) against the expected range for reading only; on the host, one worker | the operator | "approve all six" |
| 2026-12-02 | A mocked fast-forward instead of weeks of paper trading; run in parallel with the connectivity run | the operator | "I would not wait weeks; mock and play fast forward paper trading on the last month" |
