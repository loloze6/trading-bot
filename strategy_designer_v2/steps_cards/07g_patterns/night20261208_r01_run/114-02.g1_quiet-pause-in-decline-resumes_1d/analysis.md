---
line: 7.g patterns
backtest: 114-02.g1_quiet-pause-in-decline-resumes_1d
idea tested: 114-02.g1_quiet-pause-in-decline-resumes
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4114 USD
---
## Findings
- **F1:** In the falling regime, on the 10-day grid, the widest fifth of past 5-day closing ranges (mean 5.5 usual daily moves) was followed by a 10-day return 7.36 % below the coin's drift (t -3.92, 57 cases). The other four fifths sit between -0.87 % and +2.28 % (all |t| ≤ 1.07). The linear slope of the excess return on the range is -1.34 % per usual move (t -2.51, 282 cases). So the tested idea's reject (slope t -2.07) comes from wide weeks falling further, not from quiet weeks rising.
- **F2:** The wide-week fall is concentrated in falling calm: -9.83 % (t -3.94, 33 cases), against +1.68 % (t 0.72, 10 cases) in falling agitated. Falling agitated overall rose 3.60 % above drift (t 2.03, 74 cases), while falling calm fell 2.21 % below it (t -1.89, 175 cases).
- **F3:** The fall is stronger when the wide week itself went down: -10.85 % (t -3.64, 29 cases) against -3.73 % (t -1.80, 28 cases) when it went up. The 5-day return alone in usual moves is not graded: its lowest fifth gave +3.22 %, t 1.19.
- **F4:** The wide-week fall is not an artefact of one grid. The widest fifth's excess is negative on 9 of the 10 grid offsets, with t ≤ -2 on 4 of them (-7.36, -4.97, -5.59, -5.07 %). Its coins all point the same way except one single GRT case (ADA -9.1 %, BCH -9.9 %, BTC -5.4 %, LTC -4.9 %, XMR -10.1 %, ZEC -8.2 %).
- **F5:** The pattern leans on the explore half's 2018 bear: window w9 holds 26 of the 57 wide-week cases at -13.84 % (t -4.23) and w8 11 at -4.58 % (t -2.34). Window w17 points the other way: +6.68 % on 4 cases. The 2018 year alone was -5.08 % (t -2.82) across all falling cases, so the check half must carry it.
- **F6:** The brief's age claim does not appear. Across fifths of the falling state's age, the 10-day excess is +0.57, -1.48, +2.98, -5.00 and -0.28 %, with no ordering by age. The wide-week fall shows in the oldest declines too: over 80 days old, -10.93 %, t -3.84, 18 cases. The young declines (20 days or less) show it with only 5 cases.
- **F7:** Measured as the workflow measures size, F1's -7.36 % per case is about 25 times the 0.30 % cost of a trade. That makes the move large enough to pay if it holds. The tested quiet-week book's unusual move was only +0.65 % (t 0.95), which is why it lost (Sharpe -0.46).

## Ideas
- `114-02.g1.g1_wide-week-in-calm-decline` (from F1, F2, F4, F5, F7): In a falling, calm market, the wider the coin's closing range over the past 5 days measured in its usual daily moves over the past 30 days, the larger its fall over the next 10 days. A sudden widening of a quiet decline is the next leg down starting, not a flush that rebounds.
- `114-02.g1.g2_wide-down-week-continues` (from F2, F3, F5): In a falling, calm market, the larger the coin's 5-day fall measured in its usual daily moves over the past 30 days, the larger its further fall over the next 10 days, when that fall came with a wide 5-day closing range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
