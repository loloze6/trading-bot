---
line: 7.g patterns
backtest: 103-02_range-over-return-swing-rise_1d
idea tested: 103-02_range-over-return-swing-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3668 USD
---
## Findings
- **F1:** The tested width shows no grading on the explore half. On the 115 regime grid cases at offset 0, the 20-day-std-scaled range's top tercile has a drift-adjusted 5-day return of -0.78 %, against +0.45 % for the bottom tercile (Welch t -0.41, 35 cases per tercile). Across the five grid offsets the t runs from -0.41 to +2.89, with Spearman rho between 0.03 and 0.20, so the sign does not hold steady. This matches the idea's measured size: an unusual move of -0.89 % per case (t -1.09, 333 days), against a cost of 0.32 % per trade.
- **F2:** The strategy's own forecast does not grade the next 5 days either. Its terciles give -0.56 %, +2.15 % and -0.81 % drift-adjusted (top minus bottom t -0.09). The range scaled by its own 60-day mean runs the wrong way: +4.5 % in the narrowest third against -0.4 % in the widest (t -1.30).
- **F3:** What follows a wide day depends on its direction, which goes against the brief's claim of "either way". Wide days that closed up were followed by +7.6 % drift-adjusted (18 cases) and wide days that closed down by -3.8 % (34 cases), while narrow days gave +2.6 % and -1.5 %. Width signed by the day's direction separates -3.4 % from +2.9 % (t 1.52), which is not distinguishable from chance.
- **F4:** The strongest pattern, closeness of the close to its 20-day high, mostly comes from one grid. Its terciles give -5.9 %, +1.0 % and +4.9 % drift-adjusted (t 2.81, 36 to 37 cases each) on offset 0. On the other four offsets t is only 0.84 to 1.84. Scaled by the 20-day std it falls to t 1.34. It is also the effect the map already holds in rising agitated, long (034-01 "rising nearness to high rises", 034-01.b1, 034-01.e1).
- **F5:** Other angles show nothing beyond chance:
- **F6:** The book's gain rests on one window. Its daily returns sum to +1.40 in w16, against +0.11 in w14, +0.16 in w15 and -0.42 in w17, and it holds no position in the other explore windows. The regime covers only 19 % of the bars, giving 115 grid cases over 3 coins and 2 years (ETH +0.9 %, XMR +0.9 %, XRP -1.9 % drift-adjusted).

## Ideas
- No ideas: Over about ten angles on only 115 independent regime cases, nothing stood out from chance. The only pattern with t above 2 (closeness to the 20-day high, F4) is fragile across grid offsets and is already held in rising agitated long markets by 034-01 and its follow-ups. The direction-of-wide-day split (F3) is too weak (t 1.52) to propose.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
