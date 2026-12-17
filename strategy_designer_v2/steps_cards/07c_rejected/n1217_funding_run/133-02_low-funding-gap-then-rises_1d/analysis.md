---
line: 7.c no effect
backtest: 133-02_low-funding-gap-then-rises_1d
idea tested: 133-02_low-funding-gap-then-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3703 USD
---
## Findings
- **F1:** The effect points the opposite way to the idea at every horizon tested. The date-clustered slope of the excess return on the standardised funding gap (positive means funding below its 90-day average) is -0.009 at 3 days (t -1.23, 1273 cases, 159 days), -0.015 at 7 days (t -0.52, 544 cases, 68 days) and -0.019 at 14 days (t -0.40, 256 cases, 32 days). Step 5's own slope at 7 bars had t -0.35.
- **F2:** What the market did instead was continue the funding side. Funding below its average was followed by worse returns than usual and funding above its average by better ones.
- **F3:** The gap quintiles grade in this opposite direction, though no single quintile is sure.
- **F4:** The sign is not stable by window. At 14 days the slope is +0.092 in w15 (t 2.92) but -0.256 in w17 (t -3.58); at 7 days w15 is +0.043 (t 1.17) against w17 at -0.080 (t -1.47). The opposite effect is concentrated in w17, and a part of the data where the tested idea reliably holds does not show.
- **F5:** No regime rescues the tested idea. Every trend and agitation split has a negative 7-day slope (falling -0.046 t -0.85, choppy -0.023 t -0.89, rising -0.013 t -0.38; agitated -0.008 t -0.31, calm -0.015 t -0.23).
- **F6:** Funding below its average mostly follows a fall: the gap correlates -0.45 with the past 7-day return. Yet with that return in the regression, the gap's coefficient stays negative (-0.023 at 7 days, past return -0.010), so the opposite drift is not just the past move carrying on.
- **F7:** The book earned +3.0 % a year (Sharpe 0.25, 0.28 below holding's). The idea's unusual move was -0.21 % per case (t -0.45, 946 days) against a cost of 0.33 % a trade, so the long-on-low-funding side cannot pay.

## Ideas
- `133-02.c1_funding-gap-follows-crowd` (from F1, F2, F3, F6): The further a coin's average funding rate over the last day sits above its own average over the past 90 days, the more its price rises over the next 3 days. The further it sits below that average, the more its price falls.
- `133-02.c2_low-funding-keeps-falling` (from F2, F3, F6): The further a coin's average funding rate over the last day sits below its own average over the past 90 days, the more its price falls over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
