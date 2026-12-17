---
line: 7.d confirmed, not profitable
backtest: 135-01.d2_heavy-falls-rebound-in-declines_1h
idea tested: 135-01.d2_heavy-falls-rebound-in-declines
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5861 USD
---
## Findings
- **F1:** The book is not trading the idea: inside falling agitated it is long on 80.2 % of the regime's bars (7221 bars), but the forecast is positive on only 45.1 % of them. Its 320 trades last a median of 71 hours, and only 28.8 % close within the idea's 48 hours. Most of the time the book holds the coin, so its Sharpe tracks holding's (Sharpe minus holding's -0.016).
- **F2:** On the regime's non-overlapping 48-bar grid, the bars with a fall (forecast > 0) earn +1.96 % over holding (total +2.57 %, win 63 %, t 2.28, 76 cases on 60 days). The bars in the same regime with no fall earn -0.20 % over holding (total +0.40 %, t -0.24, 77 cases on 53 days). The regime alone is not the effect. The extra hours the book holds after the two days carry nothing beyond holding.
- **F3:** The fees are not what loses: the trades average +3.19 % before fees and +3.08 % after. The case's total move (+0.80 %) is 2.3 times the 0.34 % cost. The shortfall against holding comes from exposure on no-signal bars (F1, F2), not from costs.
- **F4:** Inside the regime, the grading is weak, and its strength sits at the top of the forecast. By forecast band, the excess over holding is +2.2 % (0-2), +1.1 % (2-5), +0.1 % (5-10) and +4.3 % (10-21; t 2.33, 17 cases). The three by three table of fall size against volume shows no monotone pattern: the heavy-volume column reads deep +2.2 %, mid +0.8 %, small +4.1 %. So size by forecast gives little; time in the market is the lever.
- **F5:** The effect rests on 2020 and 2021. Signal cases earn -0.53 % over holding in 2019 (22 cases), +2.57 % in 2020 (t 2.18) and +3.33 % in 2021 (t 1.96).
- **F6:** The same deep heavy fall outside the regime is mixed. It earns +1.7 % over holding in choppy agitated (17 cases, against -0.9 % for that regime's other bars). It loses in rising calm (-1.3 %, 12 cases), rising agitated (-0.4 %, 16 cases) and falling calm (-0.2 %, 37 cases). The rebound belongs to the agitated, non-rising markets, and the samples outside falling agitated are too thin to widen the regime.

## Ideas
- `135-01.d2.d1_heavy-fall-two-day-hold` (from F1, F2, F3): In a falling, agitated market, a 24-hour fall rebounds over the next two days, larger the bigger the fall against the coin's usual daily swing over the past 30 days and the heavier its 24-hour volume against the coin's average day over the past 30 days, held for those two days only and out of the market once two days pass without a new fall.
- `135-01.d2.d2_strongest-heavy-falls-only` (from F2, F4, F1): In a falling, agitated market, a 24-hour fall rebounds over the next two days, and the rebound is carried by the falls that are largest and heaviest together against the coin's usual daily swing and average day over the past 30 days, held for two days only.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
