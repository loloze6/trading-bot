# The note on clocks (dig 13, 14), written before any price of one exchange was put beside the other's
2026-12-24, 20:58 Paris. Seen so far: the format of the files and the speed of the downloads. No price compared.

## How each source stamps its time
| Source | The stamp | Whose clock | Grain |
|---|---|---|---|
| Kraken Futures, `api/history/v3/market/<contract>/orders` and `/executions` | `timestamp` of the event: when the exchange placed, changed, cancelled or traded the order | Kraken's engine; not the moment a customer hears of it | millisecond |
| Binance perpetuals, archive `aggTrades` | `transact_time`: when the trade was made | Binance's engine; not the moment it is heard elsewhere | millisecond |
| Bitfinex, public trades (a third clock, for the test only) | time of the trade | Bitfinex's engine | millisecond |

Both are the exchange's own time, neither is a time of receipt. They are put side by side as they are: **no correction is applied.**

## What can go wrong
1. **The two clocks may differ by a constant or drift.** From prices alone, "Kraken follows by 0.3 s" and "Kraken's clock is 0.3 s late" cannot be told apart. Only bounds can: a signal cannot cross from one exchange to the other faster than light in glass; Kraken's engines, spot and derivatives, are at Equinix in London, and its page gives about 140 ms from there to Tokyo and back (docs.kraken.com, guides/general/colocation, read 2026-12-24): 0.07 s one way. Binance's engine is commonly said to be in Tokyo; I found no page of Binance that says it.
2. **Nobody sees a trade at its stamp.** Someone near Kraken hears of Binance's trade one crossing later, then must send. So "the price shown 1 second after Binance's print" is a price an ordinary account could hardly have; 2, 5 and 10 seconds are the honest ones.
3. **Trades against quotes.** Binance's file holds trades, Kraken's holds orders. Binance's best prices move a little before its trades show it: the lag measured is a little too short. The size of it is not known here.
4. **A move is dated by its end:** the first trade that is X bps away from the price w seconds before. Nothing after that trade is used to choose it.

## The test, on the data (`clocks.py`)
Random windows (plan.json), every day drawn, BTC and ETH, then GRT and CRV. Changes of price over 100 ms: Binance's last trade, Kraken's middle between best prices, Bitfinex's last trade (BTC, ETH). The lag is the shift, from -3 to +3 s by 0.1, at which the two changes are most alike.
**The clocks are trusted to a second if, on BTC and ETH:**
- the lag of Kraken behind Binance is between 0 and 1 s in the middle day, and in 9 days of 10;
- it does not wander: the middle lags of 2024, 2025, 2026 within 0.3 s of each other;
- three clocks agree: Kraken behind Binance = Kraken behind Bitfinex + Bitfinex behind Binance, within 0.3 s, in the middle day.
If one fails: said, and only what survives a shift of 1 second either way is written as seen.
**In every case** each figure of digs 13 and 14 is given three times: as stamped, with Kraken's times 1 second earlier, 1 second later. What holds as stamped only is not called seen.

## What an error of 1 second does, reasoned before
- Kraken's clock really LATE (its true times are earlier): what we call "1 second after" is sooner than that; the price shown is staler than the one to be had: the gain is too kind by up to a whole move, 5 to 50 bps. This is the dangerous side.
- Kraken's clock really EARLY: the lag looks shorter than it is; the gain is too harsh.

## What the test says (2026-12-24, 22:15 Paris; `clocks.md`)
| | BTC | ETH | GRT | CRV |
|---|---|---|---|---|
| random windows that count | 33 | 36 | 34 | 32 |
| Kraken behind Binance, middle | 0.1 s | 0.1 s | 0.1 s | 0.1 s |
| smallest, largest | 0.0, 0.2 | 0.0, 0.1 | -0.6, 0.6 | -0.1, 0.2 |
| 2024, 2025, 2026 | 0.1, 0.1, 0.1 | 0.1, 0.0, 0.1 | 0.1, 0.1, 0.1 | 0.1, 0.0, 0.1 |

**All marks pass: trusted to a second, and on this evidence to about a tenth or two.** Third clock, middle day: Kraken behind Bitfinex 0.0 s, Bitfinex behind Binance 0.1 s. It is weak alone: 13 BTC and 9 ETH pairs of windows with Bitfinex do not count (too few trades), and 7 of 26 on BTC fall outside 0 to 1 s.
What stays unproven: a constant error common to every day. It would have to be small: 0.1 s is already about the time a signal needs between the two cities, if Binance is in Tokyo. The three readings (as stamped, 1 s earlier, 1 s later) are kept.
Changed while running: one division by zero (a window with no likeness at all); no rule touched.
