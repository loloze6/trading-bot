# Stage 5: paper trading, mocked and fast-forwarded

Status: open, to be discussed after stage 2 (the bot runs a portfolio), the operator, 2026-12-02.  
Where: `live_preparation/` (`00_plan.md`, stage 5).

## Business objective, one question
**Does the bot, running its live code as it will trade, take the same decisions as the backtest on the same days, so
that the backtest's results can be trusted for live trading, without waiting weeks?**

## What it would be (a first sketch, for the discussion)
- **A mocked market:** the real prices of a recent month, delivered to the bot's live code bar by bar, as the exchange
  would deliver them, but faster than real time (a month in hours).
- **Paper orders:** the bot places its orders against the mock, which fills them by the backtest's own rules (prices,
  costs), so that any difference comes from the bot's code, not from the fills.
- **The comparison:** day by day, the bot's positions and results against the backtest of the same strategies, same
  weights, same days. Expected: identical positions; results equal up to rounding.
- **What it tests:** the live code path (data feed, warm-up, state kept between bars, orders, several strategies on
  several coins at once), not the strategies' worth: that is the final test's job.

## Points to settle in the discussion
| Point | Why it matters |
|---|---|
| Which month | it must be after the last research window (unused by any choice) and outside the sealed holdout, read through the backtest's holdout guard |
| Hourly price files | they end on 2025-12-31 today: to refresh for the hourly strategies |
| Warm-up | the bot needs the history before the month (its stable bars: 475 days for a strategy naming the agitation, up to 1,320 for some books; topic 62, 2026-12-04), as the backtest loads it; the live launcher loads none today (`trading-bot/core/launcher.py`, warm-up TODO) |
| What the mock replaces | only the exchange connection; everything else is the code that will trade |
| Pass condition | written before it runs: e.g. the same positions on every bar, results within a stated tolerance |
| Where it runs | the same host as stage 4, or a session |

## Why it matters
A backtest and a live bot are two programs; a difference between them (a bar read late, a state lost, a warm-up
shorter) is found here in hours instead of in weeks of paper trading, and before money is at stake.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-02 | A mocked fast-forward month instead of weeks of paper trading; discussed once stage 2 is done; run in parallel with the connectivity run | the operator | "I would not wait weeks; mock and play fast forward paper trading on the last month" |
