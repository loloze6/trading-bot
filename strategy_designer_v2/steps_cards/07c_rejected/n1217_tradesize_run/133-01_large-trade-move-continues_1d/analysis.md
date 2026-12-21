---
line: 7.c no effect
backtest: 133-01_large-trade-move-continues_1d
idea tested: 133-01_large-trade-move-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5733 USD
---
## Findings
- **F1:** Large-trade days do not continue. The strategy's 305 cases moved -1.10 % against the bet over 5 days (t -1.28, 280 days), and its 75 new bets split 38 short and 37 long with no significant follow-through at 1, 2, 3 or 5 days (|t| ≤ 1.04). Days whose average trade size was at least twice its 30-day norm were rare: 92 of about 5,840 moving days, 15 on the 5-day grid. The excess barely relates to the size of the day's move (correlation 0.04).
- **F2:** Down days carrying the strongest crowd signature reversed. In the top quintile of down days by crowd score (trade-count surge minus average-trade-size change, mean score 1.17), the down move was given back by 1.81 % over 2 days (directional -1.81 %, t -2.01, 307 cases) and by 0.75 % over 1 day (t -1.71, 592 cases). The three lower quintiles did not reverse at 2 days (+0.45 %, +1.25 %, -0.03 %); only the middle quintile also reversed (-2.10 %, t -1.16).
- **F3:** That rebound after a crowd-driven down day happened in choppy markets (-3.73 % over 2 days, t -2.43, 68 cases) and rising markets (-3.25 %, t -2.20, 109 cases), but not in falling markets (+0.97 %, t +1.07, 105 cases). It was strongest on XRP (-3.89 %, t -2.18, 70 cases), ZEC (-2.12 %, t -1.79) and DOGE (-7.02 %, t -1.30). It was negative in 2017, 2019, 2020 and 2021 and positive in 2018 (+1.63 %, t 1.22).
- **F4:** On up days the crowd signature does the opposite of the brief's claim: the stronger the trade-count surge with shrinking trade size, the more the rise continued. The next-day directional return rose across quintiles: +0.97 % (t 1.79) in the top quintile, +0.02 % in the fourth, -1.00 % (t -3.63) in the second. Over 5 days the top quintile was +4.76 % (t 1.10) against -1.37 % in the second.
- **F5:** Across all moving days, moves made on an average trade size slightly below its norm (excess between -0.3 and 0) continued by 2.96 % over 5 days (t 2.50, 445 cases). Moves in the excess band above 0.6 did not continue (-2.57 %, t -1.26, 49 cases). The continuation is not graded upward with trade size.

## Ideas
- `133-01.c1_crowd-selloff-rebounds-two-days` (from F2, F3): A coin's down day made while its number of trades jumps above its 30-day norm and its average trade size shrinks below its own 30-day norm is partly given back over the next 2 days. The larger the jump in trades and the shrink in trade size, the larger the rebound.
- `133-01.c2_choppy-crowd-selloff-rebounds` (from F2, F3): In a choppy market, a coin's down day made while its number of trades jumps above its 30-day norm and its average trade size shrinks below its own 30-day norm is partly given back over the next 2 days. The larger the jump in trades and the shrink in trade size, the larger the rebound.
- `133-01.c3_crowd-rally-continues-next-day` (from F4): A coin's up day made while its number of trades jumps above its 30-day norm and its average trade size shrinks below its own 30-day norm keeps rising over the next day. The larger the jump in trades and the shrink in trade size, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
