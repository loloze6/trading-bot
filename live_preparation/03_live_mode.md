# `live` mode: the bot sends its orders to Kraken

(Mechanism 3 of stage 3, `03_bot_parameters.md`; the fourth rung of `02_modes.md`. Words: `02_execution.md`,
`03_operations.md`.)
Status: **built** (2026-12-04, the operator's go "Go for all"): `live/portfolio_paper.py` (`send`, `_fill`,
`start_live`), `live/kraken.py` (`send_market_order`), `main.py` (`--orders on`); tested against a fake Kraken (below).
**Real orders sent since 2026-12-09 17:00 UTC** (stage 6, `06_live.md`; the host's run records are not in the repository).

## Business objective, one question
**Does the bot send to Kraken exactly the orders `paper` computes, record what Kraken did with each, and never send
an order by mistake?**

## Today (`paper`, built in stage 2)
Every hour `paper` reads the real account (its total and each coin's position), computes each coin's order (target −
position, rounded to the step) and records it in `coins.csv` with `sent = False`. `live` is `paper` plus **one** step:
the order is sent. Everything else (clock, candles, warm-up, records, size, safety stop) is the same code.

## The words
| Word | Meaning |
|---|---|
| **The trading key** | a Kraken Futures API key allowed to trade, **not to withdraw**; read from the two environment variables `paper` already uses (`KRAKEN_FUTURES_API_KEY`, `KRAKEN_FUTURES_API_SECRET`), never written to a file or a log |
| **An order** | one market order per coin and hour, for the rounded difference (`02_execution.md`) |
| **A fill** | what Kraken did with an order: the quantity filled, the average price, the fee; or a refusal and its reason |

## The mechanism
1. **The switch at launch:** `--mode live` is refused unless the command also says `--orders on`. Why: the only
   difference between `paper` and `live` is real money; one word typed on purpose separates them.
2. **Each hour, each coin with an order not zero:** a market order is sent (buy if positive, sell if negative), then
   its fill is read back and recorded: `sent = True` in `coins.csv`; the order's id, the quantity filled, the average
   price, the fee, or the refusal's reason in a file of their own, `fills.csv`, so `paper`'s files stay as they were
   (Kraken's reply carries no fee: the fee is empty in `live`, `06_live.md`).
3. **An order refused or partly filled needs no special case:** the next hour reads the real position again and the
   difference is ordered again (`02_execution.md`'s self-correcting rule). It is **counted**: `summary.md` shows, per
   coin, the hours in a row with an order not fully filled, so a coin that keeps failing is seen at once.
4. **The stop** (by hand, `SIGTERM`, or the safety stop) sends the closing orders: every record closes, so every
   coin's target is 0 and the order is minus the position; what is still open is sent again, at most 3 times 30 s apart.
   After `stop_keep`, no closing order is sent (`06_live.md`).
5. **The records' fills stay modelled** (the backtest's costs), the account's are real: the two are recorded side by
   side, so the daily comparison of stage 6 sees the real costs against the modelled ones.

## How it is tested before any real order
| Test | How | Expected |
|---|---|---|
| A. `paper` unchanged | the stage 2 paper test (simulated clock, recorded candles) | identical files |
| B. Orders sent as computed | `live` on the same simulated clock with a **fake Kraken** that fills every order at the hour's close | the orders sent equal `paper`'s computed orders, hour by hour; the fake account reaches the targets |
| C. Refused and partly filled | the fake Kraken refuses some orders and fills others by half | each recorded with its reason; the next hour orders the rest; the count in `summary.md` |
| D. The switch | `--mode live` without `--orders on` | refused before anything is fetched |
| E. The stop | Ctrl+C, `SIGTERM`, the safety stop during test B | closing orders sent, the fake account flat |
Kraken's public test environment was retired on 2026-07-14 (`live/kraken.py`); the first real order is therefore
stage 6's, at the smallest size, watched.

## The tests, run (2026-12-04; `trading-bot/tests/test_live_portfolio.py`)
A fake Kraken that keeps positions, fills market orders at once and can refuse or fill a part; v8's 074-01, 018-05 and
092-01 on BTC and ETH, 5 simulated days.
| Test | Result | Verdict |
|---|---|---|
| A. `paper` unchanged | the stage 2 paper test (10 simulated days, replay identical) passes; `paper`'s files keep their columns (`sent` False) | pass |
| B. Orders sent as computed | every order not zero sent once (`fills.csv` = `coins.csv`'s orders), each fully filled; after each hour every coin within half a step of its target; the stop's closing orders sent, the fake account flat | pass |
| C. Refused and partly filled | the first order refused ("insufficient margin": recorded, filled 0), the second half filled (recorded); the next hour orders the difference again; the account flat at the stop | pass |
| D. The switch | `--mode live` without `--orders on`: refused by the command (exit 2), before anything is fetched | pass |
| E. The stop | Ctrl+C / `SIGTERM` / the safety stop take the same `stop()` (tests of `03_safety_stop.md`); in `live` it sends the closing orders (test B) | pass |
Untested until stage 6: Kraken's real replies to an order (what `create_order` reports for a market order is recorded
as given; the next hour reads the real position whatever it says). Since tested live (`06_live.md`): the reply carries
no fee; an order worth under 0.01 USD is refused (`tooManySmallOrders`).

## Open, for the operator
| Point | Recommendation |
|---|---|
| One key for `paper` (read only) and another for `live` (trading)? | yes: two keys, the read-only one for stages 4 and 5, the trading one only from stage 6; both without withdrawal; restricted to the host's address if Kraken allows it (stage 4). Decided: L2, `06_live.md` (2026-12-08) |
| Kraken's smallest order in money (a minimum value, beside the step)? | I do not know: to read in Kraken's instrument list and add to the order's rounding if it exists. Known since 2026-12-18: 0.01 USD, built (`kraken.MIN_ORDER_VALUE`, `06_live.md`) |
| `live/kraken.py` uses the Windows certificate store (`truststore`) | stage 4: check on the host's system. The host runs since 2026-12-06; no card records the check; the code's comment still says "this PC's HTTPS needs the Windows certificate store" |

## What it does not do
Limit orders, the order in which coins are sent, a retry within the hour: parked (`02_execution.md`).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | Built as specified | the operator | "Go for all" |
