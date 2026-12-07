---
line: 7.e profitable but not proven
backtest: 103-01.b1_stretch-age-on-more-coins_1d
idea tested: 103-01.b1_stretch-age-on-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4149 USD
---
## Findings
- **F1:** On the 223 days of its regime in the explore half, the book earned 36.4 bps a day (t 2.04, Sharpe 2.61), while holding the same coins on the same coin-days earned 49.1 bps (Sharpe 2.35); 17.6 bps of the book's 36.4 come from the market's own rise (mean position 0.66 × each coin's mean daily return), leaving about 18.8 bps for timing. The book's Sharpe edge over holding comes from holding less than the full coin, not from earning more per day.
- **F2:** The gain sits in one period and a few days. Window w17 (2021) holds 184 of the 406 regime coin-days and 0.95 of the 1.77 summed book return (54 %). BTC and LTC together carry 1.41 of the 1.77. The 20 best of the 406 coin-days carry 1.50 (85 %) and the best 10 carry 0.93 (53 %).
- **F3:** Graded by the stretch's age (days in the current falling agitated run, counted from the window's start), the 5-day excess return over the coin's drift is clearly ordered. The young tercile (mean age 6 days) has −1.61 % (t −0.97, 26 cases), the middle (age 20) +1.46 % (t 0.83, 26), and the old (age 39) +6.04 % (t 2.87, 27 cases); Spearman of age against the 5-day excess is 0.28 (p 0.013, 79 cases). The effect sits in the oldest third, which a median split (step 5's t 1.55) dilutes.
- **F4:** The age grading grows with the horizon. Spearman of age against the excess return is 0.14 at 1 day (p 0.005, 406 cases), 0.22 at 3 days (p 0.009, 135), 0.28 at 5 days (p 0.013, 79), 0.45 at 10 days (p 0.004, 39) and 0.48 at 20 days (p 0.037, 19). At 10 days the old tercile beats its drift by +9.7 % (t 2.45) against −4.4 % for the young.
- **F5:** Depth and recent path do not grade the rebound, as the brief claims. Against the 5-day excess, depth below the 90-day high has Spearman −0.04 (p 0.71), days since the 30-day low −0.14 (p 0.23) and the 20-day return −0.003 (p 0.98). At 10 days the three are −0.07, −0.12 and −0.05, none significant, while age gives 0.45.
- **F6:** Step 5's size reading (unusual move −0.54 %, t −0.49, 100 cases; total move +0.12 %, 0.4 times the 0.29 % cost of a trade) counts cases at rises of a standardised forecast. That forecast is high early in long runs as well, so the reading mixes young and old stretches. The old tercile's +6.04 % over 5 days (F3) is about 20 times the cost.

## Ideas
- `103-01.b1.e1_stretch-age-ten-day-rebound` (from F3, F4, F5, F6): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.
- `103-01.b1.e2_stretch-age-twenty-day-rebound` (from F3, F4, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
