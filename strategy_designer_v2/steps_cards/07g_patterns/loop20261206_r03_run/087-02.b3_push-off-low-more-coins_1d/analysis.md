---
line: 7.g patterns
backtest: 087-02.b3_push-off-low-more-coins_1d
idea tested: 087-02.b3_push-off-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4280 USD
---
## Findings
- **F1:** The idea's own variable does not grade the move. Over 603 rising agitated grid cases (341 days), the 3-day excess return over the coin's drift by quintile of the 3-day push off the low runs +1.48 %, -0.71 %, -1.43 %, +2.28 %, +1.28 %. The Spearman rho of push against the excess is 0.042 (p 0.35, n 497), and the top push quintile's t is 1.03 at 3 days, 1.05 at 5 days and 1.36 at 10 days, so the step-5 slope of -0.47 is no accident of the threshold.
- **F2:** Where the close stands against its 20-day high carries more than the push does. Grid cases closing at a 20-day high (top quintile of distance to the 20-day high in 30-day swing units, 100 cases) earn +3.21 % excess over 3 days (t 2.61, hit 68 %), against -0.08 % for the other 503. The same cases earn +0.77 % at 1 day (t 2.07, 303 cases), +3.35 % at 5 days (t 1.62) and +4.99 % at 10 days (t 1.56).
- **F3:** The 20-day-high effect is not graded and is not broad. Split into thirds by how far the close breaks above the previous 20-day high, the excess is +0.79 % (t 0.46), +6.09 % (t 3.51) and +3.86 % (t 1.41), so it is not monotone. By year it rests on 2017 (39 cases, +4.60 %, t 3.65), with 2021 at t 1.41 and 2020 negative (8 cases). By coin it rests on BTC (41 cases, +3.48 %, t 3.44); ATOM is negative (6 cases).
- **F4:** A one-day rise large in swing units shows a weaker version of F2. The top quintile of the one-day return over the 30-day swing earns +2.66 % excess over 3 days (t 2.20, 100 cases), but rho is 0.041 (p 0.37) and the effect fades at 1 day (t 1.21) and 5 days (t 0.86).
- **F5:** The book's gain sits in a few days and in a few long trades. Its days in the top 5 % hold 3.05 times the total gain and its bottom 5 % -2.19 times, over 2,174 days. Trades of at most 3.5 days (169) net a mean of -0.29 %, while the 57 longer ones net +9.5 % to +13.0 %. Trade length reflects the price having continued, so this is hindsight, not a signal.
- **F6:** Calendar angles give no robust result. The only weekday with |t| ≥ 2 is Thursday (-1.76 %, t -2.08), which is one of about 30 cuts examined. Across 8 bar features × 5 quintiles × up to 4 horizons, plus weekday, year and coin, no Spearman rho has p under 0.12.

## Ideas
- No ideas: The only pattern near significance is the close at a 20-day high continuing (F2). It is not graded (F3), it rests on one year and one coin after about 30 cuts (F6), and it repeats what the map already holds in rising agitated long (034-01 nearness to high, 034-01.e1 breakout distance, 103-02.d1.e2 twenty-day strength). Meanwhile the brief's short-push variable shows no grading at any horizon from 1 to 10 days (F1, F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
