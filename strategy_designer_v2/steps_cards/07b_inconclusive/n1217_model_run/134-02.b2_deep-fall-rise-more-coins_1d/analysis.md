---
line: 7.b inconclusive
backtest: 134-02.b2_deep-fall-rise-more-coins_1d
idea tested: 134-02.b2_deep-fall-rise-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3754 USD
---
## Findings
- **F1:** The effect is held almost entirely by the deepest falls: by quintile of the fall in 20-day standard deviations, the next-day excess return is -0.09 %, +0.07 % and -0.07 % in the three lowest quintiles, +0.32 % (t 1.06, 480 days) in the fourth and +1.27 % (t 2.09, 330 days) in the top one, and falls of more than 3 standard deviations are followed by +4.32 % (t 2.75, 34 cases).
- **F2:** The effect lives in agitated markets and is absent in calm ones. Weighted by the size of the fall, the next-day excess return is +0.71 % (t 1.92, 736 days) when agitated against +0.12 % (t 0.39, 676 days) when calm. Weighted by the forecast, it is +0.52 % (t 1.73) against +0.01 % (t 0.06). When agitated, it is positive in both halves of the explore windows: +0.37 % in w1-9 and +0.83 % in w10-18.
- **F3:** The test's result is on the predicted side but diluted. Its main measure is +0.145 % with a day-clustered t of 1.18 over 3,057 days. The unusual move per case is +0.03 % (t 0.29), so the many shallow falls, which carry nothing (F1), drown the few deep ones. The total move per case, +0.20 %, is under the 0.28 % cost of a trade.
- **F4:** The effect varies across periods, which adds to the noise. By year, the excess after falls is +0.89 % (t 2.53) in 2017 and +0.78 % (t 2.31) in 2021, but -0.29 % in 2018 and -0.26 % in 2019. Windows w8 (-0.64 %, t -2.09) and w11 (-0.67 %, t -2.23) go clearly the other way.
- **F5:** The premium is a one-to-two-day effect. On the non-overlapping grid, the top fall quintile is followed by +1.97 % (t 1.76) over 2 days, but only +0.26 % over 3 days and +0.10 % over 5 days.
- **F6:** The test already used every fold (A to D) and the 16 coins the data offers for them, so there is no more data to add.

## Ideas
- `134-02.b2.b1_agitated-deep-fall-rebound` (from F2, F1, F3, F4, F6): In an agitated market, the deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
