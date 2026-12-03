---
line: 7.e profitable but not proven
backtest: 103-02.g1.d1_calm-chop-width-short-lift_1d
idea tested: 103-02.g1.d1_calm-chop-width-short-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4537 USD
---
## Findings
- **F1:** On the 372 days of its choppy calm regime, the book's mean was 16.9 bps a day with a t of only 1.40, and its ten best days are 132 % of its summed daily return. Of its 19.7 bps gross gain, 9.1 bps come from the market's own rise and 10.5 bps from timing, so about half of what it earns is holding coins that drifted up.
- **F2:** The gain sits in one coin and one year. XRPUSD gives +0.60 of the roughly +0.80 summed book return over the coins' regime days (BCH -0.02, XMR -0.16). By year, 2020 gives +1.09, against -0.20 in 2019 and -0.26 in 2021, and windows w13 to w15 together give +1.09.
- **F3:** The width effect grows with the horizon. On in-regime non-overlapping cells, the Spearman correlation of the day's range excess with the coin's excess return is 0.10 at 1 day, 0.20 at 2 days (n 223) and 0.27 at 5 days (n 88). Wider-than-usual days are followed by +175 bps (wide, n 27) and +150 bps (very wide, n 19) of excess return over 5 days, against +114 and +94 bps over 2 days.
- **F4:** Most of the graded spread comes from narrow days falling. Days at least 30 % narrower than their 20-day mean range are followed by -245 bps over 2 days (t -2.65, n 52) and -403 bps over 5 days (t -2.03, n 19). Days below the mean are followed by -386 bps over 5 days (t -1.75, n 23).
- **F5:** The direction of the wide day matters, against the brief's "whichever way it closed".
- **F6:** The test's own size is small against the cost of a trade. The unusual move is +0.21 % per 2-day case (t 0.62) and the total move +0.40 %, against a cost of 0.35 % per trade. A 5-day hold after a wide day carries a total move of +330 bps per case (n 27).

## Ideas
- `103-02.g1.d1.e1_calm-chop-wide-down-day-lift` (from F5, F3, F6): In a choppy, calm market, a day whose high-to-low range is wider than the coin's average daily range of the past 20 days and that closes below its open is followed by a rise over the next 5 days. The wider the day against that average, and the further it closes below its open, the larger the rise.
- `103-02.g1.d1.e2_calm-chop-width-five-day-lift` (from F3, F4, F6): In a choppy, calm market, the next 5 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed. The narrowest days come before the weakest 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
