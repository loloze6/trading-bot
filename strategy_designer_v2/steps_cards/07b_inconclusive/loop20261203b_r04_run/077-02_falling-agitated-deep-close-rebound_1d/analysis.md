---
line: 7.b inconclusive
backtest: 077-02_falling-agitated-deep-close-rebound_1d
idea tested: 077-02_falling-agitated-deep-close-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3962 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the slope of the excess 3-day return on the forecast is negative: −0.00104, t −0.94, 150 grid cases. On all windows, the verdict reads +0.00076 with t 1.41. The grading changes sign between the halves, so the effect is mixed, not just small.
- **F2:** The rise itself is there; its grading is not. The excess 3-day return on in-regime grid bars averages +0.80 % (t 1.49, 150 cases), +0.99 % over 5 days (t 1.35) and +1.85 % over 10 days (t 1.85). By forecast quintile, the 3-day excess falls from +2.46 % at the shallowest quintile to +0.17 % at the deepest, the opposite of the idea's grading.
- **F3:** The deepest closes keep falling for a day before they rebound. The deepest forecast quintile's excess next-day return is −1.56 %, against −0.13 % to +0.37 % for the other quintiles, and the 1-day slope on the forecast is −0.00104 (t −1.63, 150 cases).
- **F4:** The grading shows at a longer horizon. The excess 10-day return on the raw depth (negated) has a slope of +0.0127 with t 1.87 (119 cases). The deepest depth quintile gains +9.36 % excess over 10 days, against −2.25 % to +5.17 % for the other four.
- **F5:** No coin or window carries the 3-day grading alone, which points to too few cases rather than one hidden pocket. Per coin, slope t values run from −1.04 to +0.19 (4 of 5 negative, 11 to 57 cases). Per window, they run from −1.04 to +1.94 (13 to 62 cases).
- **F6:** The regime is thin in this data. Only 152 grid cases fall in the falling agitated regime in the explore half (788 on all windows), and the regime covers 11 % of the coins' days. Yet the full test's slope sits on the idea's side, and its weighted mean excess is +0.52 %. More coins, from the 19 with data, would add cases without changing the idea.

## Ideas
- `077-02.b1_deep-close-rebound-more-coins` (from F1, F5, F6): In a falling, agitated market, the further a coin's close sits below its highest high of the past 20 days, measured in its standard deviation of daily returns over the past 20 days, the larger its rise over the next three days.
- `077-02.b2_deep-close-ten-day-rebound` (from F2, F3, F4): In a falling, agitated market, the further a coin's close sits below its highest high of the past 20 days, measured in its standard deviation of daily returns over the past 20 days, the larger its rise over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
