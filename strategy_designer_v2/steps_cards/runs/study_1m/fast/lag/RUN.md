# Direction 11, `lag`: Kraken Futures behind the other markets (started and ended 2026-12-24)
**Answer: there is nothing to take.** Once a full minute has passed, what is left of Kraken Futures' delay is under 3 bps wherever it can be told from chance, except in one group of 2022, gone in 2023. No rule was written: **0 variants**. Days 2022-03-25 to 2024-12-31, 25 coins; 2025 on was neither fetched nor read.
**And a fault found on the way, wider than this subject:** in Kraken Futures' trade candles, the OPEN is the close of the candle before, an old trade (below).

## The measure (`measure.py`, marks committed before; tested on made-up prices with a known delay, `test_measure.py`)
After Binance's perpetual has moved over 5 minutes, bps in the way of the move (± error):
| Year, size of the move | Kraken's mark behind at once | It closes in the first minute | Left after one minute: 5 min / 60 min later | Entered at Kraken's first new trade: 60 min later |
|---|---|---|---|---|
| 2022, 40 to 80 | 1.1 | 0.9 | -0.5 / -0.7 | -0.5 ± 0.8 |
| 2022, 160 or more | 5.3 | 1.6 | -8.5 / -15.2 | -14.8 ± 7.4 |
| 2023, 40 to 80 | 1.8 | 0.8 | 0.3 / 0.7 | 0.1 ± 0.7 |
| 2023, 160 or more | 6.2 | 1.7 | -4.8 / -16.9 | -18.5 ± 5.5 |
| 2024, 40 to 80 | 0.6 | 0.4 | -0.2 / -0.8 | -1.1 ± 0.6 |
| 2024, 160 or more | 6.8 | 1.9 | -6.0 / -8.1 | -10.6 ± 5.3 |

And by how far Kraken's mark is from Binance, whatever the move:
| Year, distance | Closes in the first minute | Left after it, 60 min later | Entered at the first new trade |
|---|---|---|---|
| 2022, 80 or more (127 days) | 18.5 | **155 ± 40** | 131 ± 33 |
| 2023, 80 or more (214 days) | 68.9 | 20 ± 19 | 7 ± 21 |
| 2024, 40 to 80 (329 days) | 23.4 | 6.5 ± 5.0 | 3 ± 6 |
| 2024, 80 or more (157 days) | 81.7 | 28 ± 19 | -25 ± 13 |

- No cell passes the marks (15 bps, 3 errors, at the mark and at the first new trade, with its neighbour), in any year. No coin alone has 15 bps left after 5 minutes.
- The one large number, 2022's 80 bps or more, has no neighbour beside it (40 to 80: 20 ± 24) and is gone in 2023: it stops there by the rule written before.
- By traded value: small coins do not lag more in a way that is left (`measure.json`, `thirds`).
- After the largest moves, prices come back a little (8 to 17 bps in an hour) on both markets: that is the market, not Kraken, and it is under the cost.

## The fault: a Kraken Futures candle opens at the OLD trade (`candle_open.py`)
| Checked | Result |
|---|---|
| Minutes with a volume whose open is the close before (BTC, ADA, GRT, 2022 to 2024) | 100 of 100 |
| The repository's hourly files (`krakenfutures_*_price_1h.csv`), 7 coins | 100 of 100 |
| Against the executions themselves, 9 whole coin-days: open = the first trade of its minute | 1 to 7 of 100 |
| Low (high) = the lowest (highest) of the minute's own trades | 47 to 70 (38 to 62) of 100; with the old close added, the low is right 100 of 100 |
| Close = the last trade | 90 to 99 of 100 |

**So "the first trade after the signal" read as the next candle's open is the last trade BEFORE it.** My own first run had this fault: it showed 24.3 bps in place of -0.5 (2022, 40 to 80 bps) and 6.8 in place of -1.1 (2024).
Kraken SPOT's hourly files do not have it (2018 to 2021: open = the close before in 23 of 100 hours on BTC, 1 to 16 on ETH, ADA, LTC, AAVE, GRT): results to 2021 read there stand.
| Who reads it | What it changes |
|---|---|
| `learning/final.py`, `figures.first_trade` | its line "Kraken, first trade after the signal" (Sharpe 0.46 from 2022) is made on OLD trades. **This is the most likely reason for 0.46 against 1.13 at the mark:** the first NEW trade is, on average, at the mark (0.1 bps from it in the way of the last hour's move, middle coin) |
| `limits/final.py`, the reading on Kraken's own trades | the first minute's low can be a trade made before the order was placed: some fills may be false. Not counted here |
| Any pattern on Kraken Futures' hourly highs, lows or opens from 2022-03 (the `joined` series) | an hour's high or low is the old close in 5 (BTC) to 55 (ZEC) hours of 100 in 2024, 19 to 94 in 2022. Closes are the last trade, old on thin coins |

**How old the last trade is**, the middle coin: 29 bps from the mark in 2022, 19 in 2023, 10 in 2024 (BTC 4.4, 1.3, 0.8); minutes with a trade: 9, 10, 49 of 100.

## Not looked at
What needs less than a minute (not for this bot); Kraken's own quotes: its public history serves every order from 2022 on (`api/history/v3/market/<contract>/orders`), so true bid and ask could be rebuilt; 2025 on.
