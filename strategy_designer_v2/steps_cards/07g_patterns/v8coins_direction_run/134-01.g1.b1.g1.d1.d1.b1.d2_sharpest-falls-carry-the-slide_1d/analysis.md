---
line: 7.g patterns
backtest: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6662 USD
---
## Findings
- **F1:** In calm markets, after a one-day fall of at least 2 usual daily moves two days earlier, the 10-day drift-removed move is graded by how far the close two days later sits below the fall day's close: deepest third -10.6 % (t -2.75, 16 cases on 12 days), middle third -4.0 % (t -1.52, 15 cases), rebounded third +0.9 % (t 0.32, 16 cases); Spearman rho 0.371, p 0.010, n 47.
- **F2:** The same grading holds at 20 days: deepest third -21.9 % (t -3.64, 13 cases on 9 days), middle third -15.2 % (t -1.87), rebounded third -5.7 % (t -1.47); rho 0.291, p 0.069, n 40.
- **F3:** The tested grading, by the fall's sharpness, points the wrong way. Among calm sharp falls at 20 days, the sharpest third returns -6.2 % and the mildest third -17.2 % (rho 0.246, p 0.117, n 42). This matches the verdict's main t of -0.876.
- **F4:** In calm markets the slide cases sit mostly in a falling trend. There they return -11.6 % over 10 days (t -3.07, 15 cases on 11 days) and -22.2 % over 20 days (t -3.43, 12 cases on 8 days). Rising (4 cases) and choppy (3 to 4 cases) are too thin to read. 10 of the 23 slide cases at 10 days fall in 2018.
- **F5:** The gradient comes from slide against rebound, not from depth within slides. Among slide cases alone the depth does not grade the later move (rho 0.134, p 0.54 at 10 days, n 23; rho -0.121, p 0.62 at 20 days, n 19).
- **F6:** A calm two-day slide with no sharp fall before it also declines: -5.5 % over 10 days (t -3.23, 78 cases on 51 days), against the calm grid's own -2.6 % (t -1.79, 194 cases). This goes against the brief's claim that such slides carry no decline.
- **F7:** The book traded in only 5 of 18 explore windows; 3 of them carry its gain (w9 0.98, w8 0.14, w12 0.21 summed daily returns), and w18 lost 0.02. Its 29 short trades returned a mean of +9.5 % and a median of +1.5 %, so a few large trades carry the book. This is why its Calmar is low.
- **F8:** Other angles stood out too little to count after this many looks. Sharp falls in rising agitated markets rebounded +11.0 % over 10 days (t 2.02, 9 cases); this is thin. Friday's day-mean return was +0.89 % (t 3.16, 310 days); this is already held as 045-01, the late-week gain. The coin's volatility quartile left the next 20 days flat across quartiles (+0.5 % to +3.0 %). The 5-day scaled return did not rank the next move in any regime (all p above 0.05 except rising unknown, p 0.031, n 84).

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1.d2.g1_slide-depth-sets-the-fall` (from F1, F2, F3, F4, F5): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits below that fall day's close, measured in usual daily moves, the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
