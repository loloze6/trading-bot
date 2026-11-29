---
line: 7.g patterns
backtest: 093-02_choppy-far-below-high-fall_1d
idea tested: 093-02_choppy-far-below-high-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5930 USD
---
## Findings
- **F1:** In the choppy profile, the raw percent distance of the close below its 30-day closing high grades the drift-removed 5-day return (slope +3.94 % per 10 points of distance, day-clustered t 2.10, 2.47 with 1 %-tails clipped, Spearman 0.21 with p 0.003; 203 non-overlapping cases on 109 days), but outside it there is no grading (slope -0.18 %, t -0.29; 1150 cases on 315 days), so the effect lives in the choppy market only.
- **F2:** Over 10 days the same choppy grading is larger (slope +6.13 % per 10 points, t 2.14, 2.47 clipped, Spearman 0.28 with p 0.005; 98 cases on 54 days), while over 3 days it is absent (slope +0.33 %, t 0.59; 369 cases), so the move builds over a week or more rather than within days.
- **F3:** The choppy grading runs in both directions: the third of cases furthest below the high (mean distance -32.3 %) returns -4.70 % beyond drift over 5 days (t -2.52, 68 cases), and the third nearest it (mean -2.9 %) returns +2.99 % (t 1.12, 67 cases); 6 of the 7 coins with at least 10 choppy cases show a positive correlation (0.23 to 0.32, ATOM -0.07).
- **F4:** The tested book was short only and lost: 589 short trades with mean net -6.51 % (median -4.98 %), Sharpe -0.33, yearly -7.2 %, its worst 5 % of days summing to 6.3 times its total result; the coins' normal drift against the short was -0.66 % per case and the step-5 size was only +0.08 % (t 0.18), far below the 0.37 % cost of a trade.
- **F5:** The step-5 slope on the forecast standardised against its own last 60 values was weaker (t 1.52 on 1140 cases) than the slope on the raw percent distance in F1 (t 2.10, 2.47 clipped), consistent with the standardisation blurring the grading, which sits in the deep tail of the absolute distance (F3).
- **F6:** In choppy markets the past 5-day return also points the same way (quintiles -4.79 %, -5.54 %, -0.84 %, +6.31 %, +7.78 % beyond drift over 5 days), but its slope does not stand out (t 1.60, 1.91 clipped; 210 cases), and there is nothing outside choppy (t -0.68); no weekday effect survives drift removal and day clustering (all |t| under 1.3).

## Ideas
- `093-02.g1_choppy-month-high-distance-both` (from F1, F2, F3, F4): In a choppy market, a coin's place against its highest close of the past 30 days grades its next 10 days in both directions: the further its close sits below that high, the larger its fall over the next 10 days, and the nearer it sits to that high, the larger its rise.
- `093-02.g2_choppy-deep-gap-ten-day-fall` (from F1, F2, F3, F5): In a choppy market, the further a coin's close is below its highest close of the past 30 days, measured in percent, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
