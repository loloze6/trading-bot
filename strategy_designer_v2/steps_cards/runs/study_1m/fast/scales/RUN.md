# Direction 1, scales (started 2026-12-23, 23:50 Paris)
Question: do the confirmed daily patterns also exist at 4 h, 1 h and 15 minutes, their lengths kept in bars, and do they pay there? Everything below stops at 2021-12-31.

## State (2026-12-24, 00:15 Paris)
**No final candidate. 2022 on was not read.** The nearest: a coin's own 16-hour move goes on (section 5), t 3.0 to 4.0 for 3.6 asked, closed by its own checks.
| Piece | Answer |
|---|---|
| Does a price behave alike at each scale | no: the clock decides, not the number of bars |
| Which moves will be large | yes, forecast handed over |
| The held patterns, scaled down | they pay at 4 h and 1 d only; at 1 h the falls bought back die one hour late, at 15 min nothing pays |
| Scales together | brings nothing that lasts |
| Our 25 coins | flatter these results: on coins never chosen the same rules earn a quarter to three quarters as much |

**Variants tried: 182** = 72 cells read before choosing rules + 70 (`patterns.py`) + 24 (`together.py`) + 1 + 3 + 4 + 7 + 1 (the checks). Bar at this count: t 3.6.

## 1. Alike at every scale? No (`fractal.py`; the table: `share/fractal_table.md`)
Asked before: 7 cells of 9 with one sign at the four scales. Found: **1 of 9** (Binance; Kraken, three scales: 6). Read one bar late:
| Next move after a move of the same length | 15 min | 1 h | 4 h | 1 d |
|---|---|---|---|---|
| 1 bar | comes back (t -8.7) | comes back (-3.7) | goes on a little (+1.5) | goes on a little (+0.8) |
| 16 bars | nothing (+1.5) | goes on (+3.0) | goes on (+3.1) | goes on (+2.4) |

- **Moves shorter than about 4 hours come back in part; moves of about 16 hours and more go on.** A pattern of N daily bars has no reason to work on N bars of 15 minutes: scaling down changes its sign.
- The strongest lead: after one large 4-hour bar UP, waiting 4 hours, the next 16 hours give +56, +91, +235 bps (bar of 1 to 2, 2 to 3, 3 or more usual moves; t 4.0, 4.4, 2.6), against 19 paid. Large bars DOWN: nothing. Part is these years' rise. These t are a little high (16-hour moves overlap from one day to the next), more so at 1 d with 4 bars.
- At 15 min the return is certain (t to -13 for a coin against the others) and tiny: 1 to 12 bps, under the 19 of a round trip. For direction 5.

## 2. Which moves will be large? (`share/large_moves.py`; numbers: `large_moves.json`)
Asked before: 35 of the 100 largest fifth found at 4 h on both venues. Found: **44.6 (Binance), 43.2 (Kraken)**; chance is 20. 2018 to 2021:
| Next | Largest found, of 100 | Average move everywhere | In the forecast's largest fifth | Right needed everywhere | There |
|---|---|---|---|---|---|
| 1 h | 47 | 0.86 % | 1.47 % | 61.1 | 56.5 |
| 4 h | 45 | 1.68 % | 2.77 % | 55.7 | 53.4 |
| 24 h | 41 | 4.28 % | 6.53 % | 52.2 | 51.5 |

"Right needed" is the arithmetic of 19 bps a round trip on a bet whose wins and losses have the same size. The last 24 hours' swing alone gives nearly all of it (46, 44, 40); hour and weekday add little.

## 3. The held patterns at four scales (`patterns.py`, all 70 lines in `patterns.md`)
The 10 most held that can be scaled (weekend and weekday ones cannot). **They were confirmed on all years, 2022 on included, so at their own scale a good figure proves nothing.** Before costs, bps a trade; a round trip costs 19:
| | 15 min | 1 h | 4 h | 1 d |
|---|---|---|---|---|
| Wide bar closing low, bought | 2.5 | 22.6 | 45 | 230 |
| Break of the last 6 bars' high on heavy volume, bought | 0.9 | 5.7 | 110 | 496 |
| Heavy up bar in a rise, bought | 2.7 | 26 | 152 | 890 |

- **15 min: none of 20 pays.** 1 h: only the falls bought before a large forecast move, on Kraken spot (t 4.4 and 4.3); on Binance t 2.2 and 1.8, and below zero one hour late (-1.3, -0.5). That is the bounce of thin trades: **not a pass** (`patterns.md` marks them, its test did not ask Binance one bar late).
- 4 h: the breakout (t 5.7; Binance 3.8) and two others pass, one bar late as good. The bot holds two of the kind already: correlation 0.33, +0.09 on its Sharpe.
- Used only before large forecast moves, a trade gains two to four times more, but there are fewer: t moves little.

## 4. Clock, own part, scales together (`together.py`, `together.md`; 24 variants)
- The breakout decided every hour or every 15 minutes with its clock lengths kept: t 5.1 and 2.2, against 5.7 every 4 hours. **Deciding more often adds nothing.**
- 1-hour falls bought only in a 5-day rise, or only in a 5-day fall: under zero one hour late on Binance. Breakouts only in a 60-day rise: no better than all.
- The coin's own part (its move minus the average coin's), followed, no net market: the 12 variants have t 1.9 to 4.2 on Kraken, 1.7 to 3.2 on Binance. The best (OWN16: past 16 h, held 16 h, only moves over 1 usual): t 4.15 and 3.24, as good one hour late, correlation with the bot 0.15, +0.24 and +0.20 on its Sharpe.

## 5. OWN16 on coins it had not seen (`unseen_coins.py`, `at_the_time.py`, `candidate.py`, `blend.py`)
| Coins | t | One hour late | Earned per dollar traded, bps (cost 9.5) |
|---|---|---|---|
| Our 25 (Kraken) | 4.15 | 4.31 | 41 |
| The 50 most traded others: asked 2.0, **fails** | 0.24 | 0.99 | 10.6 |
| The 25 most traded at the time, ours and others (chosen after that failure) | 4.02 | 4.05 | 29.8 |
| The same, its six neighbours held together: asked 3.6, **fails** | 3.00 | 3.07 | 33.1 |

On the 25 of the time it holds without its 10 best days (2.6), without any of its 10 best coins (3.6 at least), and adds 0.34 to the bot's Sharpe. It failed one check of four: 3 of its 6 neighbours reach t 2.5 (4.0, 2.7, 2.6, 2.4, 2.2, 1.7), 4 were asked. **The honest figure is the average, Sharpe about 1.6, not the 2.2 of the peak.** All its gain comes from the coins over the average; those under it earn nothing. In 2019 it earns nothing (0.05).

## 6. Our 25 coins flatter the results to 2021
They were picked as coins still alive and traded in 2026. Per dollar traded, bps, Binance, 2018-08 to 2021:
| Rule | On the 25 most traded of the time: t | Our coins there | The others there | Difference, 5 to 95 of 100 |
|---|---|---|---|---|
| 4 h breakout (the bot holds its kind) | 4.17 | 58 | 38 | -3 to 42 |
| Heavy up bar in a rise | 2.60 | 74 | 47 | -3 to 58 |
| Flat bar after a rise | 2.09 | 61 | 46 | -11 to 38 |
| OWN16 | 4.02 | 46 | 22 | 4 to 45 |

- The gain on the others is always lower; only for OWN16 is the difference beyond luck. Size counts too: on the 50 most traded others the breakout has t 1.96, 25 bps.
- Good for the bot: the breakout stands on a list one could have picked at the time. A caution: **figures to 2021 on our 25 may be too high**, those of every direction and of the bot's replay included. Not measured from 2022.
- Proposed for the five directions: an idea that passes on the 25 is also run on the 25 most traded of the time.

## For the other directions: `share/`
| File | Gives | Unit | Why it can't leak |
|---|---|---|---|
| `candles.py` | Binance spot candles, 15min to 1d, 2017-08 to 2021, 20 coins (run once to fetch, 25 s) | USDT; stamped at the bar's start | nothing after 2021-12 is fetched; a bar holds its own time only |
| `large_moves.py` | `expected(px, hours)`: size of the next move; `largest(S)`: in the largest fifth | fraction (0.01 = 1 %) | fitted on earlier years only; `test` changes the future and nothing before moves |
| `../unseen_coins.py`, `../at_the_time.py` | the 25 most traded coins of each day to 2021, dead ones included (`merged(bar)`, `members(px, bar)`; first `candles.py`, `unseen_coins.py fetch`, `unseen_breakouts.py fetch`, 4 minutes); without the 4 final coins | True / False by bar and coin | chosen on the 30 days before |
| `fractal_table.md` | follow-through or return by scale | F in %, t | a measure, to 2021 |

**For direction 5 (they fail on the fee, or wait for a return of the price):** at 1 h, `agit_down_bar`, `wide_low_close`, `heavy_low_close` of `patterns.py`, all or before a large forecast move. t at the maker cost, only if filled: 4.2 to 8.3 on Kraken, 2.3 to 4.3 on Binance. They fade within the hour: the order must be in place before. The return of 15-minute moves is under any cost but the maker's.

**A defect of `fast.py`, reported:** the per-trade "after costs" leaves out the exit's cost (9.5 bps too high for a trade that ends flat); Sharpe and t are right. Corrected in these tables.

## Not looked at
The own part with something beside the price (volume, funding, attention); groups of coins that move together (one leads, the others follow); the size forecast to set the size of the bot's own trades; the short side alone; anything after 2021.

## Next step I would take
The size forecast on the bot's own trades: it is the piece that is sure, and it needs no new bet. Finding 6 tried sizing by the recent swing without gain; choosing WHICH trades to take was not tried.
