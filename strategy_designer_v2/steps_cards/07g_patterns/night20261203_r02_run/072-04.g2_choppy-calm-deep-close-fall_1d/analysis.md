---
line: 7.g patterns
backtest: 072-04.g2_choppy-calm-deep-close-fall_1d
idea tested: 072-04.g2_choppy-calm-deep-close-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3993 USD
---
## Findings
- **F1:** The tested depth does not grade the fall in choppy calm. On the 3-day grid, depth's quintiles of excess return run -2.6 %, -1.7 %, +0.7 %, -0.6 % and -0.3 % from deepest to shallowest (Spearman rho +0.10, p 0.24, 134 cases). Its next-day rho is +0.009 (p 0.86, 403 bars), which agrees with step 5's slope t of +0.42 on 832 cases.
- **F2:** In choppy calm, the coin's next-day excess return falls as the close sits higher in the day's range. The close-location slope is -0.0088 per unit (t -0.99, 486 cases, 349 days) at one day and -0.032 (t -1.90, 244 cases, 176 days) over two days. The top tercile of close location averages -0.94 % the next day, against -0.31 % and -0.17 % for the lower two.
- **F3:** The same fade shows in the day's return and its upper wick, so it is tied to how strong the day's rise was. The 1-day return in units of the 20-day swing has a 2-day excess slope of -0.0115 (t -2.35, 202 cases, 139 days). The upper wick's share of the range has a positive slope (+0.021, t 2.10 at one day; +0.041, t 2.23 at two days), so a close with no rejection near the high is followed by the weaker return.
- **F4:** The high-close fade points the same way in most windows of choppy calm. The window-level Spearman of close location against the next day is negative in 8 of 9 windows: w3 -0.38, w7 -0.68, w10 -0.44, w12 -0.19, w13 -0.15, w14 -0.20, w18 -0.02, and only w8 positive at +0.19.
- **F5:** The fade is not specific to calm chop. In choppy agitated bars the close-location slope at one day is -0.032 (t -3.16, 619 cases, 477 days), and outside choppy markets it is -0.005 (t -1.33, 3722 cases).
- **F6:** Choppy calm itself leans down against the coins' normal drift. The day-clustered mean excess is -0.47 % at one day (t -2.03, 350 days), -0.90 % at two days (t -1.94) and -1.14 % at three days (t -1.74, 116 days). This holds in every year shown, 2016 to 2021, and for all four coins (-1.0 % to -1.6 % over 3 days). Being in this regime is a condition rather than a graded situation, so it cannot be an idea alone.
- **F7:** These patterns only marginally stand out from chance. About 35 slopes were tested across features and horizons, and the best t values are 2.1 to 2.35, close to the largest expected by chance. The support for F2–F3 rests on the agreement of several related measures (close location, wick, 1-day return) and on the window-level consistency in F4.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `072-04.g2.g1_choppy-calm-strong-close-fade` (from F2, F3, F4, F6, F7): In a choppy, calm market, the higher a coin closes within its day's range and the larger that day's rise against its 20-day daily swing, the more it falls over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
