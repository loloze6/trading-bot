---
line: 7.g patterns
backtest: 102-02_pullback-share-toward-mean_1d
idea tested: 102-02_pullback-share-toward-mean
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3840 USD
---
## Findings
- **F1:** Inside rising agitated markets the tested forecast grades the next 5 days slightly the wrong way: the in-regime grid cases' Spearman correlation with the coin-demeaned 5-day return is -0.08 (p 0.27, 203 cases), and the top third of forecasts trails the bottom third by 6.3 points (-2.40 % against +3.93 %, Welch t -2.08), which agrees with step 5's slope t of -1.59 and its unusual move of +0.05 % per case (t 0.06).
- **F2:** The book earns nothing distinctive in its regime: on 1,035 in-regime coin-days its mean daily return is +0.033 % (t 0.47), against +0.40 % for the coins themselves on the same days, so the pullback filter gave up most of the market's own rise.
- **F3:** The strongest pattern, a 3-day return that continues over the next 5 days (Spearman 0.167, p 0.020, 194 cases; bottom third -5.65 % against top third +1.89 % excess), depends on where the 5-day grid starts: offsets 1, 2 and 3 give -0.02, -0.05 and -0.03, and offset 4 gives 0.158. It also flips between windows w14 and earlier (-0.12, 75 cases) and later windows (+0.31, 119 cases), and it loses significance once the day's range and the 20-day volatility are added (t 1.55).
- **F4:** A wide day being followed by a weaker 5 days shows on the offset-0 grid only (Spearman -0.187, p 0.0075, 203 cases; widest third -3.39 % against narrowest third +3.52 % excess), and on offsets 1 to 4 it reads +0.03, -0.09, +0.06 and -0.10, none significant.
- **F5:** About 17 features were read across five grid offsets, and no pattern held across offsets and periods. The other readings are also within noise: by weekday, 25 to 35 cases per day with means from -4.2 % to +5.0 %; by window, means from -9.0 % to +4.9 % with 2 to 72 cases; by coin, LTC +1.9 %, XMR +0.9 %, XRP -1.9 % and ZEC -0.9 %.

## Ideas
- No ideas: Every pattern that looked significant (3-day continuation, wide-day weakness) disappears when the 5-day grid is shifted by a day or the windows are split, which is no more than chance after about 85 readings. The pullback-toward-the-mean effect points the wrong way and is within noise. The only continuation lead (F3) would also repeat the rising-agitated long continuation ideas the map already holds (103-02.d1.e2, 034-01.e1, 034-02).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
