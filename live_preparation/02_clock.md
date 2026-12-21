# The clock: one cycle per hour

(Feature B.6 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. It orders the steps of
`02_market_data.md`, `02_target_per_coin.md` and `02_execution.md`.)

## Business objective, one question
**In what order does the bot fetch, decide, size and trade, so that every decision uses only what has ended before it
and every order follows the decisions of the same hour?**

## The rebalancing rule (agreed)
The backtest's: a coin's position moves when one of its strategies' records trades; every coin gets its share back
once a day. With B.4 and B.5 it comes out of the arithmetic: the targets change only at a record's trade or at 00:00
(the scales), and every coin is compared every hour.

## The cycle (agreed), every hour
| # | Step | Card |
|---|---|---|
| 1 | a few seconds after the hour (UTC), for each coin: fetch the hourly candles completed since the last one fed (one retry if missing); record them | `02_market_data.md` |
| 2 | for each coin: hand its candles to every instance on it; each instance whose bar has closed (1h every hour; 4h at 00, 04, 08, 12, 16, 20; 1d at 00:00) decides on its record | `02_market_data.md`, `02_target_per_coin.md` |
| 3 | read the account's total and positions (every hour: the safety stop and the cap read it); **at 00:00 only:** set every record's scale for the day | `02_target_per_coin.md` |
| 4 | the cap on the targets (when `max_leverage` is given); for each coin: target − the account's position, rounded to the nearest step; a market order if not zero | `02_execution.md` |
| 5 | write the hour's records (candles, decisions, targets, orders, total); the safety stop's check; `alerts.json`; each strategy's record, after the orders | B.8, `03_safety_stop.md`, `06_live.md` |
Then wait for the next hour.

**Example, 00:00 UTC.** (1) 25 requests return the 23:00 candles. (2) On each coin the 1h, 4h and 1d instances close
their bars and decide. (3) The total is read, 10,000 USD: every record gets its scale. (4) Orders where a coin's
rounded difference is not zero. (5) Written. At 01:00: the same without step 3, and only the 1h instances decide.

## Why this order
- Decide (2) before the total (3): the scale uses each record's value after its decision, as the research's daily
  return uses each day's value after that day's trade.
- Orders (4) last: they follow the decisions of the same hour, never the reverse.
- A coin whose candle is still missing after the retry: its instances do not decide this hour; the next hour fetches
  everything since the last candle fed, so nothing is skipped.

## Per mode
`paper` and `live`: the real clock. `mock`: a simulated clock running the same cycle over recorded hours as fast as
the machine allows.

## Parked
- A cycle longer than an hour (to measure; v8: 335 instances, about 48 hourly). Measured on the host: decisions 16 to 28 s
  after the hour (`04_hosting.md`, check 4; `06_live.md`; the host; no record in the repository).
- The bot down for several hours: B.7.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Rebalance by the backtest's rule | the operator | "We should indeed follow the backtest rule" |
| 2026-12-03 | One cycle per hour: fetch, decide, (00:00: total and scales), orders, records | the operator | "Sounds good" |
