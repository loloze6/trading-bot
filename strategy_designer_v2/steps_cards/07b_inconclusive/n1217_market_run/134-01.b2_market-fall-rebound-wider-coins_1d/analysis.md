---
line: 7.b inconclusive
backtest: 134-01.b2_market-fall-rebound-wider-coins_1d
idea tested: 134-01.b2_market-fall-rebound-wider-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3714 USD
---
## Findings
- **F1:** On this record's explore half, the effect shows only in an agitated market: the forecast-weighted next-day excess return there is +1.29 % (t 2.44, 479 days, 1086 bars), while in a calm market it is −0.06 % (t −0.18, 608 days, 1187 bars), so the calm days dilute step 5's pooled measure (+0.27 %, t 1.51) below the bar.
- **F2:** Inside the agitated market the effect holds whatever the trend: falling agitated +1.38 % (t 2.22, 95 days), rising agitated +1.24 % (t 1.76, 363 days) and choppy agitated +1.34 % (t 1.42, 162 days), against falling calm −0.09 %, rising calm −0.46 % and choppy calm +0.25 %.
- **F3:** In the agitated market the effect is positive in every year: 2017 +0.74 %, 2018 +0.78 %, 2019 +0.52 %, 2020 +1.23 % (t 2.14) and 2021 +1.65 %; on single windows it is mixed (w11 −1.36 %, w18 −1.83 %, w14 +1.78 % with t 2.51).
- **F4:** In the agitated market the deepest falls carry the most: the top third of forecasts (mean 16.8) gives +1.87 % (t 2.51), the bottom third (mean 2.2) +0.84 %, the middle third −0.10 %; the slope is +0.90 % per 10 forecast points, correlation 0.083. The grading is present but not monotone.
- **F5:** The rebound follows the market's fall, not the coin's own: on market-fall days, the coins that fell more than the market rebound +0.52 % (t 1.80), those that fell less +0.48 % (t 1.68) and the middle third +0.33 %. After market up days the next-day excess is −0.36 % (t −1.93), against +0.47 % after down days.
- **F6:** The effect lives at the one-day horizon: the weighted excess has t 2.09 over 1 day (980 days), t 0.77 over 3 days (346 days) and t 0.55 over 5 days (226 days) on non-overlapping grids.
- **F7:** Pooled over every regime, the idea's size is too small to trade: a total move of +0.21 % per case against a trade cost of 0.34 % (0.6 times), and an unusual move of +0.08 % (t 0.49). The agitated subset's +1.29 % excess is several times that cost.
- **F8:** Folds A to D already cover all the available data, so more data cannot be added. The only way to sharpen the answer is to narrow the idea to the agitated market, where F1 to F4 locate it.

## Ideas
- `134-01.b2.b1_agitated-market-fall-next-day-rebound` (from F1, F2, F3, F4, F5, F6, F7, F8): In an agitated market, after a day on which the crypto market as a whole falls, the coin rises over the next day, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
