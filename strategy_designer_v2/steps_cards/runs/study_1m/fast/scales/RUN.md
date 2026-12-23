# Direction 1, scales (started 2026-12-23, 23:50 Paris)
Question: do the confirmed daily patterns also exist at 4 h, 1 h and 15 minutes, their lengths kept in bars, and do they pay there? Everything below stops at 2021-12-31.

## State
| Piece | State |
|---|---|
| Does a price behave alike at each scale | done: no. The clock decides, not the number of bars |
| Which moves will be large | done: yes, forecast handed over |
| The confirmed daily patterns, scaled down | next |
| Scales together | to do |

**Variants tried (strategies judged): 0.** Measures looked at: 9 cells of past x next length at 4 scales, 4 size forecasts.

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

## For the other directions: `share/`
| File | Gives | Unit | Why it can't leak |
|---|---|---|---|
| `candles.py` | Binance spot candles, 15min to 1d, 2017-08 to 2021, 20 coins (run once to fetch, 25 s) | USDT; stamped at the bar's start | nothing after 2021-12 is fetched; a bar holds its own time only |
| `large_moves.py` | `expected(px, hours)`: size of the next move; `largest(S)`: in the largest fifth | fraction (0.01 = 1 %) | fitted on earlier years only; `test` changes the future and nothing before moves |
| `fractal_table.md` | follow-through or return by scale | F in %, t | a measure, to 2021 |

## Not looked at
Other clocks than 1, 4, 16 bars; volume beside the move; the five coins absent from Binance to 2021 (all listed later).
