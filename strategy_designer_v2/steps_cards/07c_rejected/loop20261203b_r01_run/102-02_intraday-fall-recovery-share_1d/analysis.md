---
line: 7.c no effect
backtest: 102-02_intraday-fall-recovery-share_1d
idea tested: 102-02_intraday-fall-recovery-share
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4250 USD
---
## Findings
- **F1:** After a sharp intraday fall (open-to-low at least 5 %) in choppy agitated markets, the move runs against the idea. The more of the fall the close won back, the smaller the next day's excess return (slope −0.0209, day-clustered t −3.71, 243 cases on 166 days). The tested 3-day slope also leans negative (step 5: t −1.24, 128 cases on separate days; mine: −0.0225, t −1.33, 88 cases).
- **F2:** Splitting the same sharp-fall days by how much was won back gives the same picture. Days that closed in the lower half of the fall gained +2.06 % excess the next day (t 2.62, 135 cases, 94 days). Days that closed in the upper half lost −0.78 % (t −0.71, 108 cases, 84 days).
- **F3:** On those sharp-fall days, the next-day rise grows with the open-to-close fall measured against the coin's 20-day daily swing (slope +0.027, t 2.94, 231 cases, 159 days). By quartile of that fall, the mean excess return goes −0.95 %, −0.42 %, +0.84 %, +4.09 %.
- **F4:** The test measured where the effect has already faded. The recovery-share slope weakens from t −3.71 at 1 day to −0.43 at 2 days and −1.33 at 3 days. At 3 days, low-close days (+1.71 %, t 0.95) and high-close days (+1.34 %, t 0.77) cannot be told apart.
- **F5:** The same pull-back shows on every choppy agitated day, not only sharp-fall days, but only over one day. The next day's excess return rises with the size of the day's fall against its usual swing (slope +0.0096, t 2.37, 720 cases, 459 days at 1 day; t 1.35 at 2 days; t 0.44 at 3 days).
- **F6:** Where it holds (next-day mean, low close against high close):
- **F7:** The brief's own grading (lower-shadow length against the usual swing) is absent:

## Ideas
- `102-02.c1_unrecovered-sharp-fall-rebounds` (from F1, F2, F4, F6): In a choppy, agitated market, after a day that fell sharply from its open to its low, the closer the close sits to that low (the smaller the share of the intraday fall it won back), the larger the rise over the next day.
- `102-02.c2_open-to-close-fall-next-day-rebound` (from F3, F4, F5): In a choppy, agitated market, after a day that fell sharply from its open to its low, the larger the day's fall from open to close against the coin's usual daily swing over the past 20 days, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
