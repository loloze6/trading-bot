---
line: 7.b inconclusive
backtest: 104-03.b1_wide-three-day-rise-continues_1d
idea tested: 104-03.b1_wide-three-day-rise-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3820 USD
---
## Findings
- **F1:** The tested result is on the side the idea predicts but short of the bar. The slope's t is +1.33 on 344 cases, and the top third of forecasts beats the bottom third by +0.88 %. On the explore half I rebuilt the same measure (rising agitated, close above 3 days ago, 5-day grid) and got a slope t of +0.81 on 89 cases, Spearman rho +0.099 (p 0.35), and a t of only 0.63 once the cases of each day are taken together (58 days).
- **F2:** Too few independent cases is the main reason the result is unclear. The record's explore half holds only 5 coins (LTC in 16 windows, XMR and ZEC in 7, XRP in 6, ADA in 1). Several brief coins are absent from the available data altogether (GRT, CRV, FIL, ATOM). The regime covers only 16 % of the coins' days, which leaves 89 up-stretch cases on the 5-day grid, spread over 5 years.
- **F3:** The effect is mixed across periods. On the 3-day grid the slope's t is +2.80 in 2021 (75 cases) and +2.98 in 2019 (10 cases), but −0.90 in 2020 (36 cases). On the 5-day grid by window it is −1.12 in w15 (12 cases) and −0.15 in w16 (41 cases).
- **F4:** The effect is mixed across coins, though the slope is positive on most of them. On the 3-day grid the slope is positive on all four coins (t +0.35 LTC, +1.40 XMR, +1.68 XRP, +0.80 ZEC). On the 5-day grid it turns negative on LTC (t −0.78, 39 cases), the coin with the most cases.
- **F5:** The plan's 5-day horizon is not where the effect shows most. On up-stretch cases the slope's t is +0.66 at 2 days, +2.02 at 3 days (153 cases), +2.25 at 4 days (106 cases), +0.81 at 5 days and −0.61 at 7 days. Even the 3-day effect is not monotone across terciles (+1.24 %, −0.37 %, +3.39 % excess).
- **F6:** Part of the multi-day stretch's signal is the latest single day's range. With the last day's range against its 20-day mean controlled for, the stretch's t falls from +2.02 to +0.56 at 3 days and from +2.25 to +1.85 at 4 days.
- **F7:** The idea's size cannot be told from zero, and the market's drift dominates. Per case the unusual move is −0.35 % (t −0.44, 357 days), against a usual 5-day move of 11.55 %. The total move is +0.46 %, against a cost of 0.31 % per trade. The book's Sharpe of 0.56 beats holding by only +0.13, and it fails the Calmar test at 0.38.

## Ideas
- `104-03.b1.b1_wide-up-stretch-more-coins` (from F1, F2, F3, F4): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the wider its high-to-low range over those 3 days against its average daily range over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
