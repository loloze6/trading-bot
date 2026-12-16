---
line: 7.g patterns
backtest: 129-02_calm-uptrend-repeated-thin-up-days_1d
idea tested: 129-02_calm-uptrend-repeated-thin-up-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4451 USD
---
## Findings
- **F1:** The brief's thin-volume fade is not in these bars. In rising calm, up days on the explore grid sorted into thirds by volume against the prior 30-day mean show a short-side excess 5-day return of -0.46 % (29 cases) for the lightest third, -2.20 % (28) for the middle and -6.94 % (29) for the heaviest. Over 10 days the same thirds read -1.74 %, -4.39 % and -12.03 %. So light-volume up days are not followed by a fall, and heavy ones are followed by larger rises, which is the brief's own stated way of being wrong.
- **F2:** The strongest pattern seen runs against the short side. Cases closing within 2.7 % of their 20-day high (top fifth) had a short-side excess of -5.91 % over 5 days (t -2.13, 34 cases). The rank correlation of distance-to-high with short excess was -0.255 (p 0.0008) at 5 days and -0.289 (p 0.008) at 10 days. This is calm-rise continuation near the high, a long bet the regime map already holds (107-01.e1.e1, 110-03.e2.e1).
- **F3:** The only short-leaning pattern was a pullback inside the uptrend, and it is too weak to count. Cases whose 20-day return was negative had a short-side excess of +1.40 % over 3 days (70 cases on 51 days, t 1.78 with one day's cases summed), +1.44 % over 5 days (51 cases on 36 days, t 1.21) and +2.35 % over 10 days (25 cases, t 0.81). It also changed sign by year (2016 -5.98 %, 2020 -0.43 %, 2021 +4.07 % over 5 days) and by coin (XMR -0.71 %, ADA +4.10 %).
- **F4:** A sharp down day (bottom fifth of 1-day returns, -12.2 % to -2.6 %) was followed by a short-side excess of +3.68 % over 5 days (t 2.15, 40 cases, not grouped by day). When all down days are taken together, the 5-day short excess falls to +1.36 % (94 cases on 59 days, t 1.11).
- **F5:** Across the 208 rising-calm grid cases over 5 days, the short-side excess was -0.32 % (t -0.40). It swung by window (w15 -3.45 %, w18 +2.10 %) and by coin (ZEC -4.90 %, ADA +6.25 %), with no weekday group standing out given about 30 cases per weekday. I looked at 13 bar features in fifths, plus weekday, coin and window, at 3, 5 and 10 days.
- **F6:** The book lost money: Sharpe -0.93, yearly return -39.8 % over 3.96 years, 86 % of regime days in a position. The idea's unusual move was +0.52 % per case (t 0.98) against a total move of -0.20 % and a trade cost of 0.30 %, so the tested signal could not pay its costs.

## Ideas
- No ideas: After checking many angles, the only short-side pattern in rising calm, a 20-day pullback continuing down (F3, F4), does not stand out from chance (t at most 1.78 with each day's cases taken together, and its sign flips by year and coin). The clear patterns (F1, F2) point long, toward continuation the regime map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
