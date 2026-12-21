# The `paper` mode: the real clock and the real account, no order sent

(Stage 2, `02_bot_portfolio.md`; the third rung of `02_modes.md`; proposed 2026-12-03 and built at the operator's
"Parallelize" (go ahead in parallel). Stage 4's connectivity run uses it on the host. Words: `02_slice.md`,
`02_warm_up.md`, `02_target_per_coin.md`, `02_execution.md`, `02_clock.md`.)

## Business objective, one question
**On the real clock, does the bot fetch each hour's candles, decide on time, read the real account and compute the
orders it would send, with every decision the backtest's, before any order is sent?**

## What it is
`mock` with **two pieces made real: the clock and the account read**. The candles come from Kraken Futures every hour;
the account's total and positions are read from its API; the orders are computed and recorded, **not sent**. Since no
order is sent, the account's positions stay as they are (usually flat): each order is what `live` would send from the
account's actual position. That the account reaches its targets is proven in `backtest` and `mock`.

## The mechanism (`trading-bot/live/portfolio_paper.py`)
**At launch**
1. The run folder: created with its copies at the first start; at a restart the same folder, a new session, refused if
   the portfolio given differs from the copy (`02_portfolio_config.md`).
2. Each coin's hourly history fetched once from Kraken (`kraken.fetch_completed_candles`), recorded in `candles/`.
3. Each instance starts at the bar of its size forming at launch (launched at 14:20 UTC: 1h at 14:00, 4h at 12:00, 1d
   at 00:00 today) and is warmed with exactly its warm-up before it (`02_warm_up.md`); any instance not warmed: the
   run refuses to start, naming each.
4. The real account read; the scales set at once (`02_stop_restart.md`).

**Every hour, a few seconds after it** (3 s; Kraken publishes an hour's candle within 2 s)
1. Per coin, one request for the candles completed since the last one fed; if the hour's candle is missing, one retry
   5 s later; recorded in `candles/<COIN>.csv`.
2. The instances whose bar closed decide on their records.
3. The real account read (total and positions); at 00:00 the scales set from its total.
4. Per coin: target − the account's position, rounded to the step: the order, **recorded, not sent**
   (`coins.csv`: hour, decision time, coin, target, position, order, mark, sent = false).
5. `account.csv` (the total read) and `summary.md` (the status) rewritten.
A failed cycle (the exchange down) is logged; the next hour fetches everything since the last candle fed, so no bar is
skipped (its decision comes late; only the current target makes an order).

**At a stop (Ctrl+C, or `SIGTERM` from the service):** the records close; the closing orders computed and recorded, not
sent.

## The key
Reading the account needs a Kraken Futures API key with **read-only** permission, in the environment variables
`KRAKEN_FUTURES_API_KEY` and `KRAKEN_FUTURES_API_SECRET` on the machine that runs the bot (as the live branch), never in
git. Without them, `paper` refuses to start. There was none in the session that built it (2026-12-03): `paper` was tested on a simulated
clock with a fake Kraken; its first real run was stage 4's, on the host from 2026-12-06 (`04_hosting.md`).

## The proof of a paper run (`live/proof/portfolio_proof.py RUN_DIR paper`)
| Check | Pass |
|---|---|
| Decisions: the backtest engine replays the recorded candles (each instance from its warm-up start and its own cut-off; an unfinished last bar left out) | byte-identical, every instance |
| Timing: every cycle's decision time after its hour | at most 60 s |
| Completeness: hours missing between two cycles | 0 |
Positions and return are not `paper`'s to prove (no order sent).

## Tested (2026-12-03, offline)
`tests/test_live_portfolio.py::test_a_paper_run_decides_on_the_clock_and_replays_identically`: three v8 strategies
(1d, 4h, 1h) on BTC and ETH, launched at 14:20:07 on a simulated clock, 240 hourly cycles (10 days), a fake Kraken
serving the local hourly files up to the clock and a fake account (10,000 USD, flat): the cut-offs per bar size as
above; no candle fed before its hour ended; orders computed, none sent; the proof PASS (replay byte-identical, every
cycle within 60 s, no hour missing).

## Parked
- The account read failing at 00:00 (the scales then wait for the next read): to decide with stage 4's run.
- A cycle longer than an hour; the bot down for hours (the catch-up above; its effect on orders measured in stage 4).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | `paper` reads the real account and sends nothing | the operator | "test paper to test portfolio retrieval" (`02_modes.md`) |
| 2026-12-03 | Built in parallel with the running tests, on the mechanism proposed | the operator | "Parallelize" |
