# Execution: bringing each coin's position to its target

(Feature B.5 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_target_per_coin.md`.)

## Business objective, one question
**How does the account come to hold, on each coin, the target the strategies' records give, with as few orders as
possible and no special case?**

## Today (2026-12-03; since 2026-12-04 `live` sends market orders: `03_live_mode.md`)
- The backtest fills every trade of a record at the bar's close, with the Kraken futures fee (5 bps) and the coin's
  slippage (`config/cost_model.json`, `MockExecutionHandler`), any size.
- The live branch sends no order (orders off; its steps 4 "orders logged" and 5 "real orders" not started).
- This branch's Binance order code (`execution/execution_handler.py`, `ExecutionHandler`) goes with the merge (removed
  2026-12-03, `02_build.md` step 1).

## The words
| Word | Meaning |
|---|---|
| **The account's position on a coin** | the signed quantity of the coin's linear perpetual `PF_<COIN>USD` the account holds (1 contract = 1 coin); Kraken Futures holds one net position per perpetual |
| **The coin's step** | the smallest quantity the exchange accepts for that coin (Kraken's instrument list, `contractValueTradePrecision`: e.g. 0.0001 BTC, 0.01 ZEC, 1,000 PEPE) |
| **The difference** | the coin's target (`02_target_per_coin.md`) − the account's position, rounded to the nearest step |
| **The minimum order value** | Kraken refuses an order worth less than **0.01 USD** (its "small order threshold"; found live 2026-12-18, `06_live.md`): in `paper` and `live`, such a difference is no order, as a difference under half a step is. The value is measured at the last completed hour's close, Kraken's at its mark: an order just above 0.01 USD (e.g. 0.0101) can still be refused once and is sent again the next hour, not a new fault. A coin with no price yet: the order is sent as without a minimum. `mock` (the rehearsal against Kraken) applies it too; `backtest` (the research engine) has none (the operator, 2026-12-18) |

## The mechanism (agreed)
1. **Every hour, after the bars of that hour are decided** (and at 00:00 after the scales are set), **for every coin**:
   the target, the account's position, the difference rounded to the **nearest** step (0.00072 → 0.0007;
   0.00076 → 0.0008). Before the difference, when `max_leverage` is given, the cap scales every target alike so that
   the positions stay at most `max_leverage` × the account (topic 70; `live/portfolio.py`, `cap`).
2. **One market order per coin** when the rounded difference is not zero and worth at least the minimum order value: buy if positive, sell if negative; a sell
   larger than the long turns the position short in the same order.
3. **Nothing else.** The target changes only when a record trades or at 00:00, and the position only when an order
   fills: comparing every coin every hour sends an order only where something changed, and catches up, at the next
   hour, an order that failed or a position changed by hand, with no special case.

**Example.** 15:00: BTC's target bought 0.00145 BTC, the account holds 0.00073: difference 0.00072 → **buy 0.0007 BTC
at market**. 16:00: difference 0.00002 → 0: no order. Had the 15:00 order been refused: at 16:00 the difference is
still 0.00072: the order is sent again.

## The four modes (`02_modes.md`)
The same steps 1 to 3; only who fills the order and where the total and the positions are read change.
| Mode | Orders go to | The total and the positions are read from |
|---|---|---|
| `backtest`, `mock` | a simulated exchange account, filled at the hour's close with the backtest's costs | that simulated account |
| `paper` | **nothing is sent**: the orders are computed and recorded | Kraken Futures' API (the real account) |
| `live` | Kraken Futures, market orders | Kraken Futures' API (`portfolioValue`, open positions: `live/kraken.py`, `account`) |
`paper` (revised 2026-12-03, `02_modes.md`): it reads the real account and sends nothing, so the real position stays as
it is; its orders are what `live` would send from the account's actual position. That the account reaches its
targets is proven in `backtest` and `mock`.

## Parked
- An order refused, partly filled, or the exchange down (beyond the next hour's catch-up). Built in `live` since: each
  recorded in `fills.csv` and counted in `summary.md`; at a stop, sent again up to 3 times (`06_live.md`, case 4).
- Margin and leverage: stage 3.
- The real fees and fill prices against the records': B.8.
- The order in which the coins' orders are sent; limit orders.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Market orders | the operator | "Market order" |
| 2026-12-03 | The smallest order is the exchange's own step; rounded to the nearest step | the operator | "Exchange own minimum"; "Yes" |
| 2026-12-03 | Every coin compared every hour, one order per coin for the rounded difference (self-correcting) | the operator | "Yes" |
| 2026-12-03 | `paper` fills its orders in a simulated exchange account at live prices; **replaced the same day**: `paper` reads the real account and sends nothing (`02_modes.md`) | the operator | "Yes"; then "test paper to test portfolio retrieval" |
