---
line: 7.g patterns
backtest: 098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d
idea tested: 098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4860 USD
---
## Findings
- **F1:** In rising calm bars (721 non-overlapping 2-day grid cases), the day's volume against its prior 20-day mean grades the next two days. The lightest fifth of days (ratio 0.15 to 0.52) is followed by an unusual move in the short direction of +203 bps (t 2.96, 132 cases). The heaviest fifth (ratio above 1.56) is followed by -162 bps (t -2.28, 131 cases). The middle fifths lie between -50 and +45 bps, and the Spearman correlation of log volume ratio with the short-side move is -0.13 over 656 cases.
- **F2:** The light-volume give-back does not need the tested idea's up day or strong close. In the lightest volume fifth, down days give +229 bps (t 2.02, 60 cases) and up days +182 bps (t 2.24, 72 cases). Closes in the upper half of the range give +183 bps (t 2.67, 81 cases) and closes in the lower half +236 bps (t 1.81, 51 cases). Lightness, not the strong close, carries the effect.
- **F3:** The strong-close and big-rise sides of the brief are not graded on their own in rising calm. Close-location fifths run -52, -66, -110, +168 and +97 bps, with only the fourth fifth reaching t 2.21. The rise against 20-day swing peaks in its fourth fifth at +153 bps (t 2.42), while its top fifth gives only +14 bps (t 0.20).
- **F4:** The tested book loses because of trades that do not last the two-day horizon. Trades held about two days average +0.32 % before fees (171 trades). One-day trades average -2.93 % (79 trades), trades of 2.5 to 4 days -2.14 % (36), and trades over 4 days -5.95 % (13). Over all 304 trades the mean is -1.09 % with a win rate of 37 %.
- **F5:** Volume thinness over five days grades the same way, but more weakly than the single day. The two lightest fifths of the 5-day volume ratio give +93 bps (t 1.46) and +106 bps (t 1.98). The two heaviest fifths give -47 bps each (t -0.81 and -0.52).
- **F6:** Across many other angles nothing else stands out at the level the number of looks requires. These included distance to the 20-day high, day width, gap, upper wick, 5- and 10-day scaled runs, weekday, coin, repeated signals and year. The largest of them were a long upper wick followed by -165 bps (t -2.14), weekday swings within ±155 bps at |t| under 1.6, and per-year volume fifths that change sign (2016 and 2017 negative, 2019 and 2021 positive).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `098-02.g1.g1.g1.b1.g2.g1.g1_calm-uptrend-thin-volume-fade` (from F1, F2, F3): In a rising, calm market, a day traded on volume light against the coin's average of the previous 20 days is followed by a fall over the next two days. The fall is larger the lighter that day's volume, whatever the day's direction or where it closed in its range.
- `098-02.g1.g1.g1.b1.g2.g1.g2_calm-uptrend-thin-week-fade` (from F5, F1, F4): In a rising, calm market, a stretch of five days traded on volume light against the coin's average of the 20 days before it is followed by a fall over the next two days. The fall is larger the thinner the five days' volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
