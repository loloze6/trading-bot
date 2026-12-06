---
line: 7.d confirmed, not profitable
backtest: 103-02.g1_calm-chop-width-graded-rise_1d
idea tested: 103-02.g1_calm-chop-width-graded-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4824 USD
---
## Findings
- **F1:** Calmar failed (0.036) because of one long fall: on the explore half the book's deepest fall lasted 115 regime days, all in w18 (2021), and cost -30.0 % chained against -34.8 % for holding; w18 alone has 117 regime days at -26.5 bps a day, while every other window except w10 and w12 gained, for example w14 at +124 bps and w15 at +37 bps a day.
- **F2:** In that fall the book held positions long after the wide day that justified them. In-position regime days with no day wider than 0.3 above average in the last 5 days numbered 134, earning -9.3 bps a day against +24.4 bps for the coin. Across all bars, the book was in a position on 71 % of the days after the narrowest days (width ≤ -0.3, mean allocation 0.45), and the coin's next day after those days averaged -50 bps.
- **F3:** The effect is concentrated in the first days after a wide day and fades by day 5. A unit long held only the day after a wider-than-average day gave Sharpe 1.34, deepest fall -21.3 % and Calmar 3.57 (no cost, regime days). A long held for 3 days after a day with width above 0.3 gave Sharpe 1.46, deepest fall -23.0 % and Calmar 3.74. The same entry held for 5 days fell back to Sharpe 0.67, deepest fall -43.2 % and Calmar 0.58, against the actual book's Calmar of 1.20 and holding's 0.91 on the same days.
- **F4:** The move is graded by width and is far larger than a trade's cost of 0.35 % once the day is clearly wide. On the 5-day grid, the narrowest two fifths of days have excess returns of -3.7 % and -4.6 %, and the widest two fifths +2.2 % and +0.9 %. Days with width above 0.5 are followed by +0.64 % after 1 day, +1.32 % after 3 days and +2.85 % after 5 days (19 cases); days with width below -0.3 are followed by -2.70 % after 5 days. The idea's measured size over all positive-width cases is only +0.26 % total (t -0.48 on the unusual move), below the trade's cost.
- **F5:** The wide days that closed down carry most of the effect. Their excess 5-day return is +2.17 % (t 2.09, n 28), against +0.83 % (t 0.42, n 18) for wide up days. A down close alone is not the effect: narrow down days are followed by -5.72 % (t -3.13, n 25). The brief itself names this case ("a wide day that closed down is still followed by a rise").
- **F6:** A condition taken from the falls does not repair the book. Requiring a recent wide day plus a close within 10 % of the 20-day high lowers Calmar to 0.29 (mean 4.8 bps a day). And a shallow pullback without a wide day earns about nothing (-0.39 % over 5 days, n 34), so it adds no gain; it is left out.

## Ideas
- `103-02.g1.d1_calm-chop-width-short-lift` (from F1, F2, F3, F4): In a choppy, calm market, the next 2 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed; the widest days come before the strongest 2 days and an ordinary or narrow day before none of that rise.
- `103-02.g1.d2_calm-chop-wide-down-day-lift` (from F3, F4, F5): In a choppy, calm market, a day that closed down with a high-to-low range wider than the coin's average daily range of the past 20 days is followed by a rise over the next 3 days, the larger the wider that down day was against its 20-day average range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
