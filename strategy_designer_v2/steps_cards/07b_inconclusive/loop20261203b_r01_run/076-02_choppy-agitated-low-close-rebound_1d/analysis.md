---
line: 7.b inconclusive
backtest: 076-02_choppy-agitated-low-close-rebound_1d
idea tested: 076-02_choppy-agitated-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4109 USD
---
## Findings
- **F1:** In the choppy agitated regime of the explore half, the plan's cases (forecast > 0, which is exactly the 340 bars closing in the lower half of the range) gain +1.20 % over the coin's mean next day (t 2.53, cases of a day pooled). That is far above the full test's +0.35 % (t 1.55), so the full test's result sits on the idea's side but is diluted, presumably by weaker results in the windows held back.
- **F2:** Within those low-half cases, the rebound comes from wide days. Wide-range days that close deep in the range gain +2.79 % (t 2.89, 78 cases), while narrow-range days that close deep gain only +0.39 % (t 0.49, 75 cases). Split into terciles of the range, the gain rises from +0.31 % (t 0.56) to +0.83 % (t 1.67) to +2.43 % (t 2.14).
- **F3:** Measured as the close's fall below the day's high as a share of price, the choppy agitated next-day excess return is clear only in the top quintile. There the mean fall from the high is 13.8 % and the next-day gain is +2.32 % (t 2.37, 154 cases), and the two-day gain is +3.23 % (t 2.91). The bottom quintile (0.5 % below the high) loses 0.92 % (t -1.94), the middle quintiles sit near 0, and the Spearman correlation is 0.126 (p 0.0005).
- **F4:** The same top-quintile fall from the high gives -0.23 % (t -0.41) in choppy calm and +0.08 % (t 0.14) in rising agitated, against +2.32 % in choppy agitated. Likewise the low-half close gives -0.18 % (t -0.52) in choppy calm against +1.20 % in choppy agitated. The effect belongs to the brief's regime, as the brief claims.
- **F5:** Location alone grades weakly. Within the low half, the Spearman correlation of location with the next-day excess is -0.087 (p 0.11), and the bins of location from 0.3 to 0.5 swing from -0.23 % to +2.00 %. This matches the failed grading check (Welch t 1.46): the plan graded by where the close sits in the range, not by how far price fell into the close.
- **F6:** The large-fall cases are positive on all six coins (+0.47 % to +2.98 %), and the low-half cases are positive in every year from 2017 to 2021 (+1.03 % to +1.64 %). The effect is broad but small per group, with t from 0.4 to 2.0.

## Ideas
- `076-02.b1_wide-day-low-close-rebound` (from F1, F2, F3, F4, F5, F6): In a choppy, agitated market, a coin that closes near the bottom of a wide day's high-low range rises over the next day. The further its close sits below the day's high, as a share of its price, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
