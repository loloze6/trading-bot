---
line: 7.g patterns
backtest: 105-02_fresh-lowest-close-rebound_1d
idea tested: 105-02_fresh-lowest-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5450 USD
---
## Findings
- **F1:** In falling agitated bars of the explore half, a fresh 30-day closing low (4 days old or less) beats an older one at every one of the 5 offsets of the non-overlapping 5-day grid. The fresh minus old excess 5-day return runs +2.6 to +7.2 points, with Welch t from 1.26 to 2.92 on 66 to 70 cases (10 to 16 fresh), and the Spearman correlation of recency with the excess is +0.12 to +0.27. So the tested grading points the same way, but on few cases.
- **F2:** Over 10 days the fresh-low advantage is larger and appears at all 10 grid offsets. The fresh minus old excess is +4.8 to +17.7 points, with t from 1.21 to 2.50 on 31 to 36 cases (3 to 9 fresh), and recency's Spearman correlation is +0.15 to +0.39 at every offset. The rebound after a fresh low keeps building past the tested 5 days.
- **F3:** The grading is not a depth or bounce effect. The bounce off the 30-day low gives thirds of 2.3 %, 3.7 % and 3.4 % (t 0.38), and the fall from the 30-day high gives 1.2 %, 4.8 % and 3.5 % (t 0.86). The 5-day and 20-day returns show nothing either (t 0.52 and -0.06). This is what the brief's theory requires.
- **F4:** The grading is at best weak at short horizons. At 1 day, fresh minus old is +0.07 points (t 0.13, 348 cases). At 3 days it is +0.5 to +2.3 points (t 0.38 to 1.67). So the repayment after a fresh low is not a next-day jump, and it shows from about 5 days on.
- **F5:** A swing that is widening, with the 20-day swing high against the 60-day swing, comes before larger rises in falling agitated bars.
- **F6:** The book's gain is broad but sits mostly in the regime itself, not in its timing.

## Ideas
- `105-02.g1_fresh-low-ten-day-rebound` (from F1, F2, F3, F4): In a falling, agitated market, the fewer days since the coin's lowest close of the past 30 days, the larger its rise over the next 10 days.
- `105-02.g2_widening-swing-decline-rebound` (from F5): In a falling, agitated market, the more the coin's 20-day swing has widened against its 60-day swing, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
