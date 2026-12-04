---
line: 7.c no effect
backtest: 106-02_down-day-range-push-rebound_1d
idea tested: 106-02_down-day-range-push-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3961 USD
---
## Findings
- **F1:** Inside choppy agitated, on the 3-day grid, the size of a down day's fall against its 20-day range did not grade what followed: the excess 3-day return by fall quintile was +2.62 %, −3.62 %, +0.16 %, +3.08 % and +0.06 % (20 cases each, every t under 1.6), and the correlation of the fall with the excess return was +0.09 at 3 days and −0.07 at 5 days.
- **F2:** Down days that closed lowest in their 20-day range did not rebound. Their excess return was −0.23 % at 3 days and −1.43 % at 10 days (t −0.63, 37 cases). Down days in the middle of the range did better, with +3.29 % at 3 days and +18.1 % at 10 days (18 cases).
- **F3:** The market did the opposite of the theory on the 60-day range. Across all 231 grid cases in the regime, the higher the close sat in its 60-day high-to-low range, the larger the excess return. The Spearman correlation was +0.24 at 3 days, +0.23 at 5 days and +0.23 at 10 days. The bottom quartile returned −2.30 % at 3 days and −1.47 % at 5 days; the top quartile returned +3.08 % (t 1.68) and +5.22 % (t 2.07, 31 cases) over the same horizons.
- **F4:** The prior 20-day return pointed the same way. Its Spearman correlation with the excess return was +0.21 at 1 day, +0.18 at 5 days and +0.22 at 10 days. Its bottom quartile returned −2.64 % at 5 days, against +8.46 % (t 3.18) for the third quartile and +2.05 % for the top quartile. In the theme's situation, losers kept lagging rather than repaying.
- **F5:** Down days did not rebound more than up days. The excess 3-day return was +0.50 % after down days (t 0.50, 100 cases) and +1.27 % after up days (t 1.11, 131 cases). This contradicts the brief's claim that the effect is stronger after down days.
- **F6:** The one rebound the data shows on down days depends on where the day closed within its own bar. Down days that closed near their own low (bottom tercile of close location) returned +4.10 % at 3 days (t 1.97) and +6.74 % at 10 days (t 1.85, 33 cases). The middle and top terciles returned −1.90 % and −0.34 % at 3 days.
- **F7:** The result rests on 6 coins and differs between them. XMR's down days returned +5.76 % at 3 days (t 2.36, 12 cases), XRP's returned −4.97 % (8 cases), and BTC and LTC each returned −0.79 %.

## Ideas
- `106-02.c1_range-position-continuation` (from F3, F2, F4): In a choppy, agitated market, the higher a coin's close sits in its 60-day high-to-low range, the larger its rise over the next 5 days.
- `106-02.c2_down-day-closes-at-low` (from F6, F1): In a choppy, agitated market, on a down day, the closer the close sits to the day's own low within the day's high-to-low span, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
