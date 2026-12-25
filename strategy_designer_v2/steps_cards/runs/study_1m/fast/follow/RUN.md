# Dig 13, `follow`: Binance has moved; is Kraken late enough to be taken?
2026-12-25. Past public data only: no order, no connection, no key. Definitions, the line to read and the mark were committed before any Kraken price was put beside a move (`follow.py`); the clocks were tested first (`CLOCKS.md`).
Four coins: BTC, ETH, CRV, GRT. LDO, INJ and ATOM were planned, and left out by the study session after the first reading.

## The answer
**No.** When the Binance trade that completes the move prints, Kraken's best prices have already done 86 to 98 of 100 of it (middle move, by coin and size). Taking on Kraken 2 seconds later and leaving 60 seconds after loses 9 to 114 bps on average, on all 16 lines (4 coins x moves of 5, 10, 20, 50 bps). **Marks passed: 0 of 32.**
**Why (measured):** there is almost no delay left to take. On BTC and ETH the middle move earns -1 bp before fees: the loss is the 10 bps of fees. On CRV it is -12 and on GRT -24 before fees: Kraken's wide book, paid going in and coming out, and a price that does not go on.

## How late Kraken is
| coin | moves read | done when Binance's move completes | 0.5 s after | 2 s after | the slowest tenth, 2 s after |
|---|---|---|---|---|---|
| BTC | 229 | 96 to 98 of 100 | 100 to 102 | 99 to 102 | 73 to 84 |
| ETH | 215 | 96 to 98 | 97 to 102 | 97 to 103 | 76 to 83 |
| CRV | 276 | 87 to 97 | 93 to 103 | 89 to 105 | 22 to 77 |
| GRT | 283 | 86 to 89 | 93 to 100 | 90 to 100 | 46 to 70 |

Ranges are over the four sizes of move. In the middle move Kraken has done nine tenths BEFORE Binance's last trade of the move, on every line: both walk together, one tenth of a second apart. A few moves on CRV and GRT stay behind for long: on five lines of eight, one in ten has not done nine tenths after 20 s or more.

## What is left to take
Bought (or sold) at Kraken's best price shown 2 s after, out 60 s after, both fees paid; bps on the dollars put in, average (error); middle move. **A dollar traded loses half of it.**
| moves of | BTC | ETH | CRV | GRT |
|---|---|---|---|---|
| 5 bps | -10.3 (1.2); -9.9 | -10.9 (1.5); -9.1 | -18.6 (2.0); -20.0 | -35.3 (4.0); -28.5 |
| 10 | -12.0 (1.5); -11.5 | -13.7 (3.5); -10.9 | -22.8 (2.0); -22.8 | -35.5 (3.6); -33.8 |
| 20 | -9.2 (1.6); -9.5 | -11.9 (2.5); -12.2 | -28.3 (5.8); -21.9 | -31.5 (3.2); -30.9 |
| 50 | -15.1 (3.4); -16.4 | -25.9 (6.6); -18.9 | -51.7 (23.9); -32.0 | -113.9 (50.5); -45.9 |

- **Each year apart** (2024, 2025, 2026): under 0 on 48 of 48.
- **Clocks shifted by 1 s either way:** under 0 on 16 of 16, both ways.
- **Only when Kraken is seen 10 bps or more behind** the price to be paid, what someone who sees both would choose: 0 to 9 moves of 51 to 72 on each line. Only three lines have five or more: BTC 50 bps +1.5 (24.6), CRV 10 bps -15.2 (2.5), CRV 20 bps -17.2 (7.3). The other 13 cannot be read, which is an answer in itself: it hardly happens.
- **The second factor.** The moves are many (9 to 1,107 a day by line) and the size shown is 174 to 1,999 USD. It does not matter: the first factor is under 0. Following every move of one line would lose an account of 540 USD between 7 and 682 USD a day.

## Expected, and what happened
| | Expected | Happened |
|---|---|---|
| The design session | eaten by the 10 bps of fees on large coins | yes: -1 before fees, about -11 after |
| The design session | something left on small coins in agitated minutes | no: moves of 50 bps on agitated days, middle -42 on CRV, -46 on GRT, 6 of 100 over 0 (read by kind of day, not by minute) |
| Mine: BTC, ETH half in 0.5 s, nine tenths in 2 s | - | faster: both done before the move completes |
| Mine: small coins half in 1 to 2 s, nine tenths in 5 to 10 s | - | wrong, far faster; only the slowest tenth is that late |
| Mine: shorter in 2026 than in 2024 | - | not seen |
| Mine: under 0 for 5 to 20 bps, about -8 to -10 on BTC | - | yes, a little worse: -9 to -12 |
| Mine: 50 bps on small coins near 0 | - | wrong: far under |

## Limits
- **Moves thrown away:** 1,152 fetched, 1,003 read. 145 had a rebuilt book not proven (under 95 of 100 trades at the best price), 3 no book, 1 too short a habit. They are not spread evenly: ETH in 2026 keeps only 52 to 58 of 100, BTC on calm days of 2026 60. What those would say is not known. GRT and CRV keep 92 to 100.
- 36 days, 12 a year; moves of one day count as one reading for the error.
- The 50 bps averages on GRT and CRV are pulled by a few moves in crashes or thin minutes where the rebuilt book has holes; the middle move says the same with less noise.
- **Cells looked at:** 480 possible as stamped (4 coins; delays, ways out, sizes, all or seen behind), 286 with five moves or more. 3 over 0, none by 2 errors; all three are BTC 50 bps seen behind, on 5 to 7 moves: chance.
- We assume our order meets the price shown and moves nothing; funding is left out. The true result would be worse, not better, for the first.
- **Changed after the first look** (2026-12-24, about 22:15 Paris): the column "middle move; over 0" added; the least length of the habit lowered from 200 to 185 readings, since the shift of a second dropped every 60-second move on BTC and ETH; a crash on an empty book mended. No mark touched.
- A first reading was made with BTC and ETH one quarter to one third complete. The full data say the same.
- One move checked by hand (GRT, 2024-03-04).

## Facts
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| F1 | Kraken moves with Binance, not after it | 0.1 s behind on random windows; 86 to 98 of 100 of a move done when Binance's completes, 93 to 103 half a second later (middle move) | 2024, 2025, 2026 to 08; BTC, ETH, CRV, GRT; 36 days | guess: the same traders quote on both | the slowest tenth: 22 to 77 done after 2 s on CRV, GRT | Binance's price is a fair stand-in for Kraken's at one second or more, but for the width of the book | `follow/follow.md`, `clocks.md` |
| F2 | Taking on Kraken after a Binance move does not pay | -9.2 (1.6) to -113.9 (50.5) bps on the dollars put in, 16 lines of 16, 48 years of 48 | same | measured: -1 bp before fees on BTC, ETH (middle move); -12 on CRV, -24 on GRT | moves of 5 to 50 bps, entry 0.5 to 10 s after, out 10 to 300 s | closes the race against Binance for an ordinary account | `follow/follow.md` |
| F3 | Kraken seen 10 bps or more behind is rare, and does not pay where it can be read | 0 to 9 moves of 51 to 72 a line; CRV -15.2 (2.5), -17.2 (7.3); BTC +1.5 (24.6) | same | guess: when the book lags on a small coin, it is because nobody is there | 13 lines of 16 have too few moves | no reason to build a watcher of the gap | `follow/follow.md` |
