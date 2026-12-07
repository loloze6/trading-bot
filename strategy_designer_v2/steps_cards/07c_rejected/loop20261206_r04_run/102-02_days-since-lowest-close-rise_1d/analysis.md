---
line: 7.c no effect
backtest: 102-02_days-since-lowest-close-rise_1d
idea tested: 102-02_days-since-lowest-close-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4110 USD
---
## Findings
- **F1:** Measured directly on the days since the last 30-day lowest close (k), inside falling agitated, the slope of the excess return on k is negative at every horizon: t -0.35 at 1 day (415 cases), -0.61 at 3 days (138), -1.50 at 5 days (82), -1.45 at 10 days (41) and -1.19 at 20 days (18). A longer-held low is followed by weaker returns, not stronger ones. The step-5 slope t of -0.00 came from a forecast that barely varied, not from a measured absence.
- **F2:** What the market did instead is the opposite grading, concentrated just after a fresh closing low. Nearness to the low, read as 1/(1+k), grades the excess return positively: t 2.05 over 5 days (82 cases) and t 4.22 over 10 days (41 cases). Log(1+k) gives t -2.03 and -2.92 on the same horizons.
- **F3:** The bars on or right after a fresh closing low (k ≤ 2) carry the gain. They earned +6.8 % excess over 5 days, against +1.9 % for k > 2 (Welch t 1.40, 10 against 72 cases). Over 10 days they earned +19.8 % against +1.6 % (Welch t 2.36, 7 against 34 cases). The k = 0 bucket alone earned +9.1 % over 5 days (6 of 7 up) and +34.7 % over 10 days (4 of 4 up).
- **F4:** The effect is in the time since the low, not in the distance above it. With both in one regression, nearness keeps t 2.19 at 5 days and t 4.19 at 10 days, while distance from the 30-day low has t 0.81 and 0.99. Distance alone has t -0.18 at 5 days and -0.92 at 10 days.
- **F5:** The evidence is thin and clustered. The near-low cases fall on only 6 days at 5 days and 3 days at 10 days, and their day-clustered t is about 1.0 on both. By window, the 5-day nearness slope is t 2.32 in w17 (37 cases), 1.71 in w13 and -1.27 in w10. By coin it is t 1.63 for BTC, 1.44 for LTC, 2.07 for XRP and -0.38 for ZEC.
- **F6:** The effect is specific to falling agitated. Outside that regime, the same nearness slope over 5 days is t -1.58 (1,057 cases), so the bounce right after a fresh closing low belongs to the agitated downtrend.
- **F7:** The idea's size cannot pay a trade. The total move is -0.02 % per case over 5 days, against a cost of 0.29 % per trade (-0.1 times the cost). Only the larger 10-day move after a fresh low (F3) is of a size that could cover it.

## Ideas
- `102-02.c1_fresh-closing-low-rebound` (from F1, F2, F3, F4, F6, F7): In a falling, agitated market, the fewer days have passed since the coin's daily close was last its lowest close of the past 30 days, the more its price rises over the next 10 days.
- `102-02.c2_fresh-low-five-day-rebound` (from F2, F3, F4, F5): In a falling, agitated market, the fewer days have passed since the coin's daily close was last its lowest close of the past 30 days, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
