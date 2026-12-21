---
line: 7.b inconclusive
backtest: 134-01.d1_rising-market-shock-next-day-premium_1d
idea tested: 134-01.d1_rising-market-shock-next-day-premium
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5470 USD
---
## Findings
- **F1:** The slope fails because the test sized its forecast by a 60-bar standardisation, not by the shock itself, so the forecast does not track the shock size. On the 997 rising shock days the forecast correlates only 0.125 with |r|/s20. The next-day excess return regressed on the forecast has a t of 0.56, but regressed on |r|/s20 directly it has a t of 2.16 (slope 0.0159), and 3.09 with returns winsorised at 1/99 %.
- **F2:** The effect is graded in shock size, as the idea says. Across all rising days, the next-day excess return is about 0 for |r|/s20 under 1.5 (means +0.02 %, -0.10 %, +0.02 %, all |t| < 0.5). It is +2.45 % (t 1.46), +1.07 % (t 1.58) and +4.22 % (t 1.79) in the 1.5-2, 2-3 and 3+ buckets. The slope on |r|/s20 over all rising days has a t of 4.16.
- **F3:** The premium sits in the larger shocks. After winsorising, shocks of 1 to 1.5 usual days earn +0.04 % (t 0.12, 391 days), and shocks of 1.5 or more earn +1.08 % (t 2.78, 322 days). Large up days in that band earn +1.28 % (t 2.54) and large down days +0.76 % (t 1.23).
- **F4:** The mean is on the predicted side but short of a clear answer on this data. The main measure is +0.55 % per case (t 2.17, 1374 days). After winsorising it is +0.52 % (t 1.89, 571 days), and without DOGE it is +0.55 % (t 1.97). Every coin but TRX is positive, yet none reaches t 2 alone (for example ADA t 1.61, ZEC t 1.55, BTC t 0.31).
- **F5:** The effect varies across periods, so more data is what would settle it. By window group the winsorised mean is +0.83 % (t 2.05) in w1-w6, -0.45 % (t -0.60) in w7-w12 and +0.59 % (t 1.54) in w13-w18. Only 2017 reaches t 2 alone (+1.49 %, t 2.44).
- **F6:** The size covers the cost. The unusual move is +0.71 % per case (strength 0.112, t 2.24) and the total move +0.88 %, against a trade cost of 0.28 %, so a confirmed version of the idea could pay.

## Ideas
- `134-01.d1.b1_shock-premium-more-coins` (from F2, F4, F5, F6): In a rising market, the further the last day's move in absolute size exceeds the coin's usual day size, measured against its 20-day standard deviation of daily returns, the larger the coin's rise over the next day, whether that day went up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
