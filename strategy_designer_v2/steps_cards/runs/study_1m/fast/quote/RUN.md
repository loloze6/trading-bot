# Dig 14, `quote`: seeing Binance, is one paid for waiting on Kraken?
2026-12-24. Past public data only: no order, no connection, no key. The rules were written and committed before any quote was simulated (`quote.py`).

## The answer
**No, on none of the seven coins, at none of the nine settings with an error small enough to tell.** Quoting 6 bps each side of Binance's price, known one second late, loses 7 to 17 bps a round (in and out, all fees paid). Before any fee it still loses 6 to 13 on six coins, and about 0 on ETH.
**Why (measured):** at the moment of a fill the price paid is 1 to 4 bps better than Binance's price; one second later that is gone, one minute later it is 1 to 10 bps against us. Whoever trades with us comes when the price is on its way through our order. That is before the 2 bps of the waiting fee.

## The figures (`quote.md`, `flow.md`)
| coin | half spread | trades a day on both sides; dollars | rounds a day | a round, bps (error) | before fees (plain average) | against Binance's price at the fill; 1 s; 60 s | Kraken 1 s earlier; later |
|---|---|---|---|---|---|---|---|
| BTC | 0.1 | 69,800; 253 M | 67 | -12.9 (2.0) | -8.4 | +1.1; -2.0; -10.3 | -10.0; too few |
| ETH | 0.3 | 53,800; 99 M | 196 | -7.0 (1.4) | -0.1 | +1.8; -0.3; -2.7 | -8.2; +4.6 (4.6) |
| GRT | 10.6 | 338; 84,000 | 109 | -17.4 (1.7) | -13.2 | +2.6; 0.0; -4.3 | -18.5; -16.4 |
| CRV | 4.0 | 6,950; 2.4 M | 529 | -13.4 (0.9) | -8.2 | +3.7; 0.0; -3.4 | -13.1; -11.7 |
| LDO | 7.9 | 1,260; 0.6 M | 204 | -15.5 (1.5) | -10.0 | +1.2; -1.8; -1.1 | -16.9; -13.9 |
| INJ | 4.4 | 4,630; 1.6 M | 342 | -13.1 (0.8) | -7.7 | +2.7; -0.2; -2.1 | -14.2; -10.7 |
| ATOM | 3.0 | 3,710; 1.0 M | 162 | -13.0 (0.9) | -6.2 | +3.3; +0.2; -2.3 | -12.4; -11.5 |

- **Both factors.** A round moves two dollars per dollar put in: per dollar traded the loss is half, 3.5 to 9 bps. What could pass at a fill, middle: 150 to 300 USD on the small coins, 1,000 on ETH, 5,000 on BTC. An account of 540 following the rule all day would lose 40 to 170 USD a day by coin; 10,000: 70 to 505; 100,000: 75 to 2,200. The ceiling does not matter: the first factor is under 0.
- **Withdrawing faster** (0.5 s against 2 s) changes 0 to 3 bps, in no steady direction. **Quoting wider** (12 bps) gives fewer rounds, not better ones, but for ETH: +0.3 (3.4) at 1 s, between -3.6 at 0.5 s and -4.9 at 2 s: chance.
- **What seeing Binance is worth:** quoting around Kraken's own price of a second before ("blind") loses the same, within 3 bps.
- **One round in four to one in two** finds its way out by waiting; the others are got rid of at market after 60 s. A patient way out does not save it: ten minutes after the fill the price is still 3 to 6 bps against us (errors 2 to 5).

## Kraken's public limits (read 2026-12-24)
| Question | What is written | Where |
|---|---|---|
| Messages | 500 points in 10 s; sending, changing or taking back an order 10 each, a batch 9 + its size, "cancel all" 25: 5 a second one by one. Our rule needs 0.3 to 1.1 a second a coin | [rate limits](https://docs.kraken.com/exchange/guides/futures/ratelimits) |
| Orders to take are HELD | since 24 September 2026, on markets added in five steps to 17 December, an order that would take is held 20 ms before it is matched; waiting orders and withdrawals never. Live today on GRT, CRV, LDO, INJ, ATOM; not on BTC, ETH | [maker protection](https://docs.kraken.com/exchange/guides/futures/maker-protection), instruments' public list |
| Smallest order | one step of quantity: 0.0001 BTC, 0.001 ETH, 0.1 ATOM and INJ, 1 GRT, CRV, LDO | [instruments](https://futures.kraken.com/derivatives/api/v3/instruments); my reading of the step, no sentence found |
| Shortest life of an order, share of orders that must trade | **not found**. Layering and spoofing are forbidden, and Kraken may refuse orders | [trading rules](https://www.kraken.com/legal/exchangetradingrules) |
| Maker programme | by share of the exchange's waiting volume over 30 days, five steps; the thresholds are given on request only. By volume alone: waiting is free from 100 M USD in 30 days | [programme](https://www.kraken.com/pro/liquidity-provider-program), [fees](https://www.kraken.com/pro/fees) |
| Distance | beside the engine (London) 0.2 ms, a rented machine in London 2 ms, the United States 60, Tokyo 140, there and back | [colocation](https://docs.kraken.com/exchange/guides/general/colocation) |

**From an ordinary account?** The messages and the smallest order allow it. It is the money that does not: even with no fee at all, six coins of seven lose. The 20 ms help only who answers within 20 ms of the news; Binance's news needs about 70 to reach London if it is made in Tokyo. The data stop before that rule (2026-08-31): its effect is not measured.

## Expected, and what happened
| | Expected | Happened |
|---|---|---|
| The design session | positive before the queue, small in dollars | the first instant is positive (+1 to +4), nothing is left a second later. "Before the queue", everybody filled, was not computed |
| Mine: net between -4 and 0 a dollar | - | per dollar traded -3.5 to -9: worse than I said |
| Mine: half spread 3 to 8 on small coins | - | 3 to 11: right but for GRT |
| Mine: 3 to 6 bps against us after a minute | - | 2 to 4 on the small coins: a little less |
| Mine: withdrawing after 0.5 s helps by 1 to 2 bps | - | no steady help |

## Limits
- 242 windows proven of 252 (BTC 6 minutes, ETH 10, the others an hour), 36 days: BTC rests on 14 rounds, ETH on 63; the small coins on 201 to 831. The mark needs no fine reading: 0 of 7 passed.
- Looked at: 9 settings x 7 coins, and "blind"; one cell over 0 as stamped (ETH, +0.3 (3.4)); under the clock shifted by +1 s four more (three ETH, one ATOM), none with the other shift.
- A fill is counted only when proven: some real fills are missing. They are the ones where nobody came after us, perhaps the kinder ones (guess).
- Others' answer to our order is not seen, nor funding.
- The reading "by Binance's price" was added after the first run, because Kraken's middle jumps on wide books; it says the same.
- One round checked by hand (CRV, 2024-01-15).

## Facts
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| Q1 | Quoting both sides of Kraken around Binance's price does not pay | -7.0 (1.4) to -17.4 (1.7) bps a round, 7 coins of 7 | 2024, 2025, 2026 to 08; 36 days | measured: the price moves through the order | with no fee: still under 0 on six coins, -0.1 on ETH | close market making from here | `quote/quote.md` |
| Q2 | A waiting order's edge against Binance's price lives less than a second | +1.1 to +3.7 bps at the fill, -2.0 to +0.2 after 1 s, -1.1 to -10.3 after 60 s | same | measured | errors 0.4 to 2.3 | what a waiting order of the bot really costs: count 1 to 4 bps after a minute, beside its fee (another rule's orders may differ) | `quote/quote.md` |
| Q3 | Withdrawing in 0.5 s rather than 2 s changes nothing steady | 0 to 3 bps, both ways | same | guess: the news is there in 0.1 s (dig 13), all our delays are too slow | under 0.5 s not tried | no reason to buy speed of half a second | `quote/quote.md` |
| Q4 | Kraken now holds orders that take for 20 ms on the small coins | 20 ms; 5 of our 7 coins | from 2026-09-24, in steps | measured (its public list) | after our data | cost of taking may have changed since: compare the bot's own fills | Kraken's page |
