---
line: 7.c no effect
backtest: 133-05.g1_funding-below-own-norm-rises_1d
idea tested: 133-05.g1_funding-below-own-norm-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5681 USD
---
## Findings
- **F1:** The tested effect is absent at every horizon. The slope of the coin's excess return on how far funding sits below its 60-day mean (in 60-day standard deviations) has a day-clustered t of -0.42 at 1 day (3257 cases), 0.47 at 3 days (1048), 0.26 at 5 days (632) and 0.72 at 10 days (312). The 5-day grid cases with funding more than one deviation below its mean have a mean excess return of -0.07 % (t -0.02, 37 cases). Step 5 gave a slope t of -0.088 on 2128 cases and an unusual move of -0.39 % (t -1.13).
- **F2:** The market ran the other way on the other side of funding. The further funding sat above its own 60-day mean, the more the coin rose. The above-side slope is positive at every horizon up to 10 days (t 0.37 at 1 day, 0.79 at 3, 0.98 at 5, 0.53 at 10). Cases with funding more than one deviation above its mean returned +5.5 % in excess over 5 days (t 1.07, 111 cases on 21 days), against a trade cost of 0.32 %.
- **F3:** Raw funding shows the same persistence. Over 5 days, the top fifth of funding returned +3.4 % in excess and the bottom fifth -2.1 %. Over 10 days, the top two fifths returned +8.0 % and +5.6 %, while the bottom three returned -3.4 % to -4.4 %. Crowded longs were followed by rises, not unwinds.
- **F4:** The persistence is clearest in falling markets. There, the above-side 5-day slope has t 1.76 (117 cases), against 0.98 in choppy markets (169 cases) and 0.64 in rising ones (341 cases).
- **F5:** High funding is only partly a past rise in price. Its z-score correlates 0.18 with the past 20-day return, and the past 20-day return alone has no slope (t -0.45 at 3 days). The above-side slope net of it keeps t 0.93 (1048 cases).
- **F6:** Nothing in the data holds coin by coin or window by window. The 5-day slope by window runs from t -0.02 to 0.96 (w15 to w18). By coin, only ADA approaches 2 (t 1.92 at 1 day, above side), while LTC, FIL and XMR are negative. The evidence for persistence is weak everywhere (every t below 2).

## Ideas
- `133-05.g1.c1_high-funding-persists-upward` (from F2, F3, F5): The further a coin's daily funding rate rises above its own average of the last 60 days, measured against its usual swing over that time, the more the coin's price rises over the next 5 days.
- `133-05.g1.c2_falling-market-funding-surge` (from F2, F4): In a falling market, the further a coin's daily funding rate rises above its own average of the last 60 days, measured against its usual swing over that time, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
