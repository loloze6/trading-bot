---
line: 7.b inconclusive
backtest: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues_1d
idea tested: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4231 USD
---
## Findings
- **F1:** Measured as the plan measures it (month down, 7-day non-overlapping grid, choppy agitated), the short-side unusual move is on the idea's side but small. It is +1.92 % with t 0.70 (37 cases, 28 days), and the total move is -0.14 %, so a short earns about nothing before costs. This matches step 5's weighted +1.20 % with t 1.07 (90 case-days).
- **F2:** The effect is not graded by the depth of the month's fall. The Spearman correlation of |30-day return| with the short-side excess is 0.07. Terciles give +1.0 %, +2.8 % and +2.0 % (12, 12 and 13 cases). Across all grid offsets, the shallowest quartile is -1.5 % (t -1.13) and the three deeper quartiles are +2.8 %, +2.0 % and +2.6 %. Step 5's supporting check (deeper half minus shallower half) is -4.1 %.
- **F3:** The small positive result is steady but never clear. On each of the 7 grid offsets the month-down cases give +0.2 % to +2.6 %, with t between 0.06 and 0.91 (37 to 47 cases each). It is not clearer at other horizons: 3 days +1.08 % (t 0.82, 96 cases), 14 days +1.13 % (t 0.17, 17 cases). Other lookbacks do no better: 7 days -1.8 %, 14 days +1.0 %, 60 days -1.1 %.
- **F4:** The effect sits where the losing month's last week bounced. Month-down cases whose past 7 days closed higher give +5.56 % short-side excess (t 4.23, 107 cases on 90 days, seven offsets pooled, so t is overstated by the overlap). Those whose last week fell too give -1.06 % (t -0.80, 174 cases).
- **F5:** The effect is uneven across coins. On all offsets, LTC gives +3.1 % (t 2.49, 78 cases), ZEC +2.2 % (t 1.29, 80) and ATOM +7.2 % (t 1.60, 19). BTC gives -1.1 % (t -0.59, 56) and DOGE -6.7 % (t -3.02, 13).
- **F6:** More data cannot fix the test. The plan already used all 19 coins and folds A to D, and the regime covers only 6 % of the coins' days (83 periods). So the shortfall is the effect's size and its missing grade, not too few cases.
- **F7:** The brief's continuation shows on the other side, outside this research's box. After a month up, the plan's short loses -8.2 % per week (t -1.86, 28 cases), and it loses on every offset (t from -1.21 to -2.18). That is a long-side effect, not a short one.

## Ideas
- `067-02.b1.b1.g1.b1.b1_losing-month-failed-bounce` (from F4, F1, F2, F3): In a choppy, agitated market, the deeper a coin's fall over the past 30 days, the more it falls over the next 7 days, only after the month has closed lower and its past 7 days have closed higher.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
