---
line: 7.g patterns
backtest: 067-01.b1.g1.b2_choppy-calm-fall-continues_1d
idea tested: 067-01.b1.g1.b2_choppy-calm-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4111 USD
---
## Findings
- **F1:** In the explore half, choppy calm bars were followed by weaker 10-day returns than each coin's normal drift: the mean excess was -4.87 % per 10 days (t -2.98, 48 non-overlapping cases on 34 days, t -2.51 with each day's cases summed), and it was negative on all 10 grid offsets (-4.3 % to -6.2 %), so the short side's +2.46 % unusual move is mostly a regime-wide drift and not the depth of the fall.
- **F2:** Where the close sits in the past 30 days' high-low range ranks the next 10 days better than the 30-day return does: the bottom quartile of the range (position 0.05 to 0.32) was followed by -11.9 % excess (t -4.77, 9 cases), against -0.9 % to -3.2 % in the upper three quartiles; Spearman rho was 0.45 (p 0.006, 35 cases), and the day-clustered slope t was 2.85 on the base grid and positive on all 10 offsets (t 0.96 to 2.85).
- **F3:** The range-position grading holds on every coin on all choppy calm bars (overlapping, for information only): the lowest two fifths gave -11 % excess (67 and 66 bars), against about -0.7 % in the top three fifths, with BTC -14.4 %, LTC -14.8 %, ADA -7.0 % and XMR -3.0 % in the lowest fifth; most of it comes from w13 (-32.3 % on 23 low bars) and w18 (-6.3 % on 78 low bars against +0.4 % on the rest).
- **F4:** Even among coins whose 30-day return is already negative, a lower place in the 30-day range still meant a larger fall: the day-clustered t of the range position was 2.69 on the base grid, with 14 cases at a mean excess of -8.9 %, but only 1.07 to 2.02 on most other offsets, so the gain over the plain 30-day return is suggestive, not firm.
- **F5:** The plain 30-day return grades the next 10 days only weakly in the explore half: its slope t was 0.62 to 2.80 across the offsets (1.77 on the base grid), and its bottom quartile (-43 % to -9 %) gave -12.5 % excess (t -4.23, 9 cases). This is consistent with step 5's inconclusive slope (t -1.79 over all windows), so depth measured as a return is not the variable that carries the move.

## Ideas
- `067-01.b1.g1.b2.g1_choppy-calm-range-low-fade` (from F2, F3, F4, F1): In a choppy, calm market, the lower a coin closes within its own high-to-low range of the past 30 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
