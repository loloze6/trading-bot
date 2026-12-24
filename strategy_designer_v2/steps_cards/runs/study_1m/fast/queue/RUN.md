# Direction 28, queue: was the patient order filled?

**2026-12-24, 09:05 Paris. Outside one crash hour, waiting saves nothing: -0.5 ± 0.9 bp at 15 minutes. The written stop is not met to the letter, because that single hour carries the average (13.8 ± 14.3). My advice: close the subject, record nothing. The study session and the operator decide.**

## What was done
Direction 5's paper orders of 25 USD (its rules unchanged) on 60 past hours of Kraken Futures, 2024 to 2026-08, its 12 quietest of our 25 coins; 20 million order events; each fill proven by the order's place in the queue (`replay.py`, rules and stop committed before any cost; `plan.py`, the draw). Costs only, no strategy.
Proof of the rebuild: 98.3 of 100 trades happen at the best price rebuilt (95 asked for each coin-hour: 19 of 180 fail and are thrown away; put back, nothing changes).

## The written answer
Not moved, 15 minutes, all orders: saving **13.79 ± 14.27 bps**: "1 bp or more, NOT told from chance". No line of the 8 is told from chance.

## What it is made of (`after.py`, read AFTER the table, labelled so)
Saving against the market at once, bps, by the queue; at market at once costs 10.6 there:
| Waiting | All 60 hours | Without the crash hour | Its calm days | Its agitated days |
|---|---|---|---|---|
| 5 minutes, not moved | 7.5 ± 7.1 | 0.4 ± 0.4 | 0.2 ± 0.4 | 1.0 ± 0.8 |
| **15 minutes, not moved** | **13.8 ± 14.3** | **-0.5 ± 0.9** | -0.5 ± 1.1 | -0.1 ± 1.4 |
| 30 minutes, not moved | 18.3 ± 19.7 | -1.5 ± 1.3 | -1.4 ± 1.5 | -1.7 ± 2.2 |
| 60 minutes, not moved | 19.2 ± 23.2 | -4.0 ± 2.4 | -3.8 ± 2.8 | -4.8 ± 3.9 |
| 5 minutes, following | 12.8 ± 12.2 | 0.6 ± 0.3 | 0.7 ± 0.3 | 0.4 ± 0.7 |
| 15 minutes, following | 16.5 ± 17.1 | -0.6 ± 0.5 | -0.6 ± 0.6 | -0.7 ± 0.9 |
| 60 minutes, following | 20.3 ± 22.3 | -2.0 ± 0.8 | -1.9 ± 0.9 | -2.2 ± 1.1 |

- The longer the wait, the dearer: the orders left unfilled are those the price ran away from. The fee saved (3 bps) is eaten by them. Finding 5 said so for the bot's trades.
- Orders in the way of the last hour's move: -2.7 ± 2.0 at 15 minutes; against it: +1.8 ± 1.2. Neither is told from 0.

## Direction 5's doubt is settled, on quiet coins
| Its reading, the same orders, without the crash | Says more than the queue, 15 minutes |
|---|---|
| a fill as soon as the other side's price touches ours | +2.7 ± 0.4 bps: too kind |
| a fill by trades only | -0.8 ± 0.3: a little harsh, and much nearer |

Why: a post-only order would have met our price on 1,056 of 1,896 orders before a fill or the hour's end. The exchange refuses such an order; it is no fill. So its live figure "4.6 by touch, 7.4 by trades" should be read near 7.4.

## The crash hour (2025-10-10, 22:00 UTC): one case, not a measure
At market at once: about 2,400 bps on ALGO, 3,700 on LDO, 1,800 on ONDO: the books were nearly empty, and the exchange refused some orders because the market was post-only at times. If the bot sent a market order in such an hour and it were filled at those prices, it would lose about a fifth to a third of what it trades. **Read in the code of this branch: `trading-bot/live/kraken.py`, `send_market_order`, sends with no price limit, and no live file looks at the distance between buyers and sellers.** Not known: whether Kraken itself limits how far a market order may go (it may), and whether the host runs this same code. To be checked apart; nothing changed here.
Also there: 2,762 "trades" in the public history have no order behind them (LDO: 105 in one millisecond, 41 % from the price). Probably positions given over by the exchange. Whoever reads lows and highs of trades on that day should leave them out.

## Limits
Quiet coins only, the busy ones cannot be fetched; 25 USD; the bot's 16 to 28 seconds of delay not counted; 60 hours, 24 of them agitated. "Without the crash" was decided after seeing the result.
