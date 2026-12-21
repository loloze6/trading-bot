# The `mock` mode: the bot on Kraken's own candles, a past period played fast

(Stage 2, `02_bot_portfolio.md`; the second rung of `02_modes.md`; agreed with the operator 2026-12-03. Words:
`02_slice.md`, `02_warm_up.md`, `02_target_per_coin.md`, `02_execution.md`. Stage 5 (`05_mock_paper_trading.md`)
used it on the unseen months, 2026-09-01 to 2026-12-07.)

## Business objective, one question
**Does the bot, fed by the exchange's own candles through the function live will use, decide and trade on a past
period exactly as the backtest would on those same candles?**

## What it is
The `backtest` mode with **one piece made real: the prices come from Kraken Futures' API** (the hourly candles of each
coin's linear perpetual, `PF_<COIN>USD`), not from the research's files. The clock is simulated (a past period played
as fast as the machine allows) and the exchange account is simulated (`live/sim_account.py`: fills at the hour's close
with the backtest's costs). Every bar is built from hourly candles, as in live (no `own` setting).

## The mechanism (agreed)
1. **At the start, the candles are fetched once per coin** through the live function
   (`live/kraken.py`, `fetch_completed_candles`, page by page): every completed hourly candle from the earliest
   warm-up start of the portfolio's strategies to the end of the period; written to `candles/<COIN>.csv`.
2. **The hourly cycle runs on a simulated clock** (`02_clock.md`): at each simulated hour, every instance receives only
   the candles whose hour ended by then; the instances decide on their records; at 00:00 the scales are set; per coin,
   the order for target − position, rounded to the step, is filled in the simulated account.
3. **At the end of the period** every record closes its position and the account follows (`02_stop_restart.md`).

Why fetched once and not an hour at a time: a month on 25 coins would be 18,000 requests (slow; Kraken's request
limits); fetched once, a month runs in minutes. The real request every hour on the real clock is `paper`'s test.

## The period
`--days N`: the last N completed days before the launch (the period ends at the last 00:00 UTC). No date is written.
```
python main.py run_portfolio --portfolio portfolios/<name>/portfolio.json --run NAME --mode mock --days 30 \
    --start-value 10000
```
The warm-up before the period is fetched from the same API; an instance whose warm-up the exchange's history does
not cover, or not ready after it, makes the run refuse to start (`02_warm_up.md`).

## The proof (on the recorded candles)
**A rehearsal is reproduced on its recorded candles** (`session_01/candles/`), never on a new fetch of the same past: two
fetches can differ (Kraken's volume floats, e.g. `346.97` against `346.9699999999999`, on 5 of 24 coins in the stage 5
rehearsal's period, found 2026-12-18; `06_live.md`); nothing is rounded on fetch to hide it.
| # | What | Pass |
|---|---|---|
| P1 | each instance decides as the backtest: the backtest engine replays the session's recorded candles (from the same warm-up start, same cut-off), its per-bar record compared with the instance's `record.csv` | byte-identical, every instance |
| P2 | the account holds the targets | every coin within one step, every hour |
| P3 | the account earns rule 6 on the same records (each record x its weight x the coin's multiplier), the measured rounding to whole units subtracted (each coin's gap between target and position x the hour's price move, from the recorded candles; the operator, 2026-12-08) | the residual: the tolerance given to the proof (stage 5: 0.01 % a day, 0.5 point in total; `02_build.md`'s 0.05 % a day was set at 10,000 USD) |

**Open (found 2026-12-21):** the code passes P2 at **half** a step, not one (`live/proof/portfolio_proof.py`: the
largest gap at most 0.5 of a step; `05_mock_paper_trading.md` says half a step).

## The first test
The test portfolio of the backtest mode (`trading-bot/portfolios/v8_12coins/`: v8's 15 strategies on 12 coins), over
the last 30 days.

## Parked
- Comparing `mock` (futures candles) with `backtest` (spot files) on the same period: the research's hourly spot files
  end on 2025-12-31, so the last month has no overlap.
- A request every simulated hour (the live cadence): `paper` tests it on the real clock.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | The candles fetched once at the start through the live function, then served hour by hour | the operator | "Yes" |
| 2026-12-03 | The period as `--days N`, the last N completed days | the operator | "Yes" |
