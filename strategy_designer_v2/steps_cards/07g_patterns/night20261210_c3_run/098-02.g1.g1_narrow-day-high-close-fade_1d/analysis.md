---
line: 7.g patterns
backtest: 098-02.g1.g1_narrow-day-high-close-fade_1d
idea tested: 098-02.g1.g1_narrow-day-high-close-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4446 USD
---
## Findings
- **F1:** In rising calm markets, on the non-overlapping 2-day grid (721 cases), the 2-day move after the close is lower than the coin's drift only when the day closed high in its range. Closes in the 4th fifth of the day's range (0.68 to 0.86) give -1.68 % (t -2.82, 144 cases) and the top fifth gives -0.96 % (t -1.55, 144). The three lower fifths give +0.52 %, +0.66 % and +1.10 %.
- **F2:** The give-back after a high close happens on days that are not wide. Days with close location ≥ 0.68 and a range at most 1.5 times its 20-day mean give -1.04 % over 2 days (t -2.12 with same-day cases summed; 204 cases on 142 days). The same high closes on wide days give +0.51 % (t 0.38, 45 cases). Wide days with lower closes rebound +2.76 % (t 2.43, 76 cases on 53 days).
- **F3:** Volume orders the move after up days in rising calm. Across volume quartiles against the 20-day average volume, lightest to heaviest, the 2-day move is -1.10 %, -0.58 %, -0.43 % and +1.45 % (about 84 cases each). On high-close days the three lighter quartiles give -1.33 %, -0.88 % and -2.03 % (the third with t -2.75), against +1.23 % for the heaviest.
- **F4:** The book's loss comes from its one-day trades. 68 short trades lasting under 1.5 days lose -2.74 % net on average, while the 166 longer trades earn +0.05 % (2-day trades +0.39 %, 132 trades). All 234 trades together average -0.76 % net, with 36 % winners, against an idea measured at +0.65 % unusual move per case.
- **F5:** The largest days and the strongest 10-day rises in rising calm are followed by gains, not give-backs. The top fifth of day range against its 20-day mean gives +1.94 % (t 2.38) and the top fifth of the 10-day return scaled by swing gives +1.88 % (t 2.17). This is continuation on the long side, which the regime map already holds (rising calm long, 23 strategies), so it is not a discovery for this short research.
- **F6:** The edge is not stable from year to year. The rising calm 2-day move averages +3.58 % in 2017 (46 cases) and -1.19 % in 2021 (185 cases), and many angles were examined (close location, range, 1-, 3- and 10-day returns, distance to the 20-day high, volume, gap, weekday, year). So the t-values of 2 to 3 above are modest evidence.

## Ideas
- `098-02.g1.g1.g1_thin-volume-high-close-fade` (from F1, F2, F3): In a rising, calm market, a day that closes in the upper part of its range on volume light against the coin's average volume of the past 20 days is followed by a fall over the next two days. The fall is larger the lighter that day's volume and the nearer its close sits to the day's high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
