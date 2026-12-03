---
line: 7.c no effect
backtest: 091-03_one-sided-rise-share-reverses_4h
idea tested: 091-03_one-sided-rise-share-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4201 USD
---
## Findings
- **F1:** The tested share of up bars has no effect and no grading. In the falling profile, after a rise over the past day, the short-direction excess return over the next 3 days (18 bars) is +0.36 % (t 0.52; 515 cases on 223 days). The correlation of the share with that return is 0.013. By band it is not graded: 5 or 6 up bars of 6 give −0.10 % (73 cases), 4 of 6 give +1.09 % (t 1.32; 218 cases), 3 or fewer give −0.21 % (224 cases).
- **F2:** In absolute terms the coin rose after these rises. The total short-direction move at 3 days is −0.82 % and at 6 days −1.62 % (262 cases). The small positive excess comes only from removing the coin's drift. It is no larger than after a falling-profile day that did not rise: +0.82 % excess (t 1.41) at 3 days and +1.74 % (t 1.48) at 6 days, with total −0.27 % and −0.44 %. So the profile, not the rise, carries the excess.
- **F3:** Measured over the next day (6 bars) instead of 3 days, rises in the falling profile fade. The excess is +0.51 % (t 2.41; 1483 cases on 641 days), against +0.26 % (t 1.60; 3632 cases) for rises outside the profile. The total move is only +0.08 %, below the 0.24 % cost of a trade.
- **F4:** The length of the unbroken run of rising 4h bars ending at the bar shows more than the share does. In the falling profile, over the next day:
- **F5:** Over the next 6 days (36 bars) the run fades more, though it is not graded beyond 2 bars. Run 0 gives +0.46 % and run 1 +0.01 %. Run 2 gives +3.41 % (t 2.03; 79 cases; total +1.06 %), run 3 +3.73 % (t 0.78; 17 cases) and run 4 or more +2.76 % (t 0.85; 18 cases). At the plan's 3 days, the same ordering is weaker: +0.29, −0.10, +1.48 (t 1.50), +2.09 (t 1.00) and +0.87 (t 0.59).
- **F6:** A larger rise in units of the coin's volatility does not fade more. Over the next day, the lowest tercile gives +0.18 % (t 0.54), the middle +0.90 % (t 3.06) and the highest +0.67 % (t 2.02). At 3 days the lowest tercile even continues up, at −1.30 % (t −1.22).
- **F7:** By coin at 3 days the results point both ways, and no coin reaches t 1.7. AAVE gives −3.16 % (23 cases), XMR −0.41 % (90) and ZEC −0.12 % (118). ADA gives +1.36 % (63), DOGE +2.18 % (34), TRX +2.27 % (19) and BTC +0.94 % (74).
- **F8:** Outside the falling profile, the one-sided rise does not fade either. At 3 days, 5 or 6 up bars of 6 give −0.21 % (t −0.24; 255 cases). At 6 days the total short-direction move is −3.46 % (610 cases): the coin keeps rising.

## Ideas
- `091-03.c1_up-run-fades-next-day` (from F4, F3, F1): In a falling market, the longer the unbroken run of rising 4-hour bars that ends at a bar, the larger the coin's fall over the next day.
- `091-03.c2_up-run-fades-over-week` (from F5, F4, F2): In a falling market, the longer the unbroken run of rising 4-hour bars that ends at a bar, the larger the coin's fall over the next six days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
