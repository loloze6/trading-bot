---
line: 7.c no effect
backtest: 047-02.b1_falling-agitated-daily-fall-rebound_1d
idea tested: 047-02.b1_falling-agitated-daily-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4193 USD
---
## Findings
- **F1:** Within falling agitated markets, in the explore half, the next-day excess return rises steadily with the size of the day's fall: by quartile of fall size (in units of the coin's 60-day daily swing) it is +0.26 %, +0.52 %, +1.47 % and +2.52 %, with t taken by day of 0.29, 0.59, 1.44 and 2.41 (29, 26, 24 and 24 days), and the fall-weighted t is 2.59 on 71 days. The full test, though, gives t 0.77 on 576 days, so the effect that shows here was diluted on the whole data.
- **F2:** After the largest quartile of falls, the rebound does not end after one day. The excess return over days 2–3 is +2.45 %, and the 3-day excess return on non-overlapping cases is +11.0 % with t 3.50. After the three smaller quartiles the 3-day excess is negative: −2.39 %, −2.20 % and −1.19 % (t −1.46, −1.50, −0.63).
- **F3:** Fall size ranks more closely with the 2-day forward return (Spearman 0.30) than with the 1-day return (0.25), so the reversal grows over a horizon longer than the plan's one day.
- **F4:** The next-day rebound after the largest-quartile falls is positive on every coin with cases: BCH +2.84 %, LTC +2.24 %, XRP +2.46 %, ZEC +3.68 % (t 1.8 to 2.2). By year it is uneven: 2019 +0.51 % (3 cases), 2020 +3.30 % (t 3.39), 2021 +1.96 % (t 0.91).
- **F5:** In falling agitated markets, the 2-day fall is also graded against the next 2 days' excess return: by quartile of 2-day fall size it is −4.31 %, −1.76 %, +1.92 % and +4.70 %.
- **F6:** Most of the cases the test counted are small falls, where nothing follows. Over its one-day horizon the test's unusual move is +0.01 % per case (t 0.04, 406 days) and its total move +0.11 %, against a trade cost of 0.33 %; the book sits in a position on 67 % of regime days, with a Sharpe of −0.13. By contrast, the largest-fall cases move +2.5 % in a day and +11 % over 3 days, many times the cost.
- **F7:** The rebound after the sharpest falls is not specific to this regime: outside falling agitated markets, the lowest quintile of daily return is followed by a +0.78 % next-day excess (t 3.39, 768 cases), against +2.16 % (t 4.49, 77 cases) inside the regime.

## Ideas
- `047-02.b1.c1_sharp-fall-three-day-rebound` (from F1, F2, F3, F6): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing, the larger its rise over the next three days.
- `047-02.b1.c2_two-day-fall-rebound` (from F3, F5, F6): In a falling, agitated market, the larger a coin's two-day percent fall, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
