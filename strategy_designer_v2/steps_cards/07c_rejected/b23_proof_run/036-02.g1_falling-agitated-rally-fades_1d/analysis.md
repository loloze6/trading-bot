---
line: 7.c no effect
backtest: 036-02.g1_falling-agitated-rally-fades_1d
idea tested: 036-02.g1_falling-agitated-rally-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6164 USD
---
## Findings
- **F1:** The fade is not there: in falling agitated coins, up-days of at least one 30-day average range were followed over 3 days by an unusual move of -0.10 % (t -0.08, 21 cases on 14 days), close to the step-5 reading of -0.68 % in the short direction (t -0.77, 78 days); the coin did not fall.
- **F2:** Over longer horizons the same falling agitated up-days drifted up rather than down, but none of these readings is sure: +0.41 % over 7 days (t 0.12, 17 cases) and +2.7 % over 10 days (t 0.66, 18 cases).
- **F3:** In falling agitated coins, a positive 1-day return on the 7-day grid was followed by a 7-day unusual rise of +7.8 % (t 2.07, 24 cases on 15 days), against -3.3 % after negative 1-day returns (t -1.11, 16 cases); 3-day and 5-day rises gave +5.9 % (t 1.46) and +6.0 % (t 1.75) over 7 days.
- **F4:** The rise after these up-days does not grow with their size: inside falling agitated, the correlation of the scaled 1-day rise with the 7-day unusual move is -0.14, and step 5's larger-half-minus-smaller-half check is -3.5 %.
- **F5:** Across all regimes, 1-day rises above two average ranges were followed by a 3-day unusual rise of +7.4 % (t 1.80, 31 cases on 24 days), while rises of 1 to 1.5 ranges gave +0.02 % (t 0.02, 136 cases) and rises of 1.5 to 2 ranges gave -1.8 % (t -0.97); the rise therefore shows only at the largest sizes and is not graded smoothly.
- **F6:** Outside falling agitated, 1-day falls of at least one average range rebounded +1.07 % the next day (t 1.72, 170 cases on 92 days), and the rebound was gone by 10 days (-1.8 %, t -0.88).
- **F7:** The book's total move per case was -0.99 % in its direction, which is -3.1 times the 0.32 % cost of a trade, so this short could not pay at any sizing.

## Ideas
- `036-02.g1.c1_falling-agitated-rallies-continue-weekly` (from F1, F2, F3, F4): In a falling, agitated market, a coin whose 1-day return is large against its average daily high-to-low range over the past 30 days rises over the next 7 days, and the larger that range-scaled one-day rise, the larger the further gain.
- `036-02.g1.c2_range-scaled-up-days-continue` (from F5, F1): A coin whose 1-day return is large against its average daily high-to-low range over the past 30 days rises over the next 3 days, and the larger that range-scaled one-day rise, the larger the further gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
