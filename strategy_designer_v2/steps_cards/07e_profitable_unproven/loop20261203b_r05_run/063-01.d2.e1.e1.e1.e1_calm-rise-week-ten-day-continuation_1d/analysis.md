---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d
idea tested: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4356 USD
---
## Findings
- **F1:** Most of the book's gain is the rising market's own rise, not timing. On the in-regime coin-days the book earns 18.2 bps a day, of which 15.8 bps is the market's rise and only 2.5 bps is timing (t 0.20, 956 coin-days), with an average long position of 0.53.
- **F2:** The short side loses and the long side carries the book. The 260 short coin-days lose 20.0 bps a day (sum -0.52) while the coin rose 69.8 bps a day; the 694 long coin-days earn 32.6 bps a day (sum +2.26). The book run long-only has a daily Sharpe of 1.52 against 1.23 for the actual book, and simply holding the coins on the regime's days has 1.90 (547 days).
- **F3:** The gain sits in one coin and a few days. BTC earns 1.94 against a book total of 1.74, while XRP loses 0.48 and XMR 0.18. The top 10 coin-days give 1.57 of the 1.74, and the top 30 (+3.41) are almost cancelled by the bottom 30 (-3.35).
- **F4:** The gain also sits in a few windows. w11 (+0.91), w14 (+0.88) and w3 (+0.81) carry it, while w15 loses 0.34 although its market part was +0.45, and w18 loses 0.13.
- **F5:** Inside the rising calm regime the coins rise strongly whatever the signal. The raw 1-day return is +0.43 % (t 3.00, 915 cases) and the raw 10-day return is +4.69 % (t 2.64, 85 cases). This is the drift the book's long tilt collects.
- **F6:** The excess 10-day return grows with the rise measured in the past swing, mainly at longer lookbacks and on the up side.
- **F7:** The forecast's quintiles are not monotone over 10 days. They read -1.23 %, +7.12 %, -0.55 %, +7.65 % and +8.32 % (about 19 cases each): a large prior fall is followed by little reversal and does not predict a fall, so the short half of the tested idea has no support.
- **F8:** How long the coin has been in the regime shapes the excess 10-day return, but not in a straight line. The age quartiles give -4.09 % (about 3 days in), +5.20 % (16 days), +5.43 % (36 days) and -0.10 % (73 days), with a linear t of -0.63.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation` (from F2, F6, F7): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swings, the more the coin rises over the next 10 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation` (from F5, F6): In a rising, calm market, the larger a coin's rise over the last 10 days measured in its usual 10-day swings, the more the coin rises over the next 10 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
