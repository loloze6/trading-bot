---
line: 7.g patterns
backtest: 133-02_sustained-large-trades-extend-move_1d
idea tested: 133-02_sustained-large-trades-extend-move
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6518 USD
---
## Findings
- **F1:** The tested situation does not continue, and large average trades if anything give part of the move back. The step 5 size is -0.49 % per case over 5 days (t -1.57, 1,202 days, 1,711 cases). That is -1.4 times the 0.34 % cost of a trade. On the offset-0 five-day grid, the top fifth of same-day trade size relative to its 30-day norm gives a signed continuation of -0.48 % (t -0.48, 185 cases).
- **F2:** Three-day moves continue more when the average trade size is small. On the offset-0 five-day grid, the bottom fifth of trade size relative to its 30-day norm gives a signed 5-day excess continuation of +3.37 % (t 2.50, 186 cases), against -0.48 % in the top fifth.
- **F3:** The continuation rises with how far the 3-day mean of log trade size sits below its norm. The winsorised slope t on minus that mean is positive on every one of the five 5-day grid offsets: 4.05, 1.42, 2.67, 1.76 and 0.03 (874 to 923 cases each). The bottom fifth is clearest on offsets 0 and 2 (+3.64 %, t 3.42; +3.50 %, t 3.30) and near zero on offsets 3 and 4 (+0.27 %; +0.01 %). The grading is therefore real on some grids and flat on others.
- **F4:** The brief's "crowd" move continues rather than reverses, the opposite of the brief's claim. This is a move with trade count above its 30-day norm and trade size below its norm. At 5 days its signed excess is positive on all five grid offsets: +6.19 % (t 2.46, 203 cases), +2.03 % (t 0.96), +4.46 % (t 2.35), +3.28 % (t 1.61) and +1.62 % (t 1.19). The matching "large trades, fewer trades" cases give +0.00 % (t 0.00) on offset 0.
- **F5:** The crowd move's continuation grows with the horizon. At 10 days it is positive on all five offsets: +10.34 % (t 2.63, 106 cases), +4.83 %, +7.67 % (t 2.32), +3.92 % and +2.29 %. Its median is +2.96 % on offset 0, and 63 % of those cases are positive.
- **F6:** Over all cases, continuation rises with the crowd score (log trade-count ratio minus log trade-size ratio). By fifth from lowest to highest, the means are -0.42 %, +2.13 %, +0.32 %, +1.99 % and +5.23 %. The top fifth stays positive after winsorising (+3.23 %, t 2.55, 185 cases). Inside the crowd cases alone the slope is flat (t -0.34).
- **F7:** The small-trade continuation shows in both halves of the explored windows. The lowest trade-size fifth gives +5.31 % (t 3.83, 100 cases) in w15 and later. In w14 and earlier the fourth fifth gives +3.76 % (t 3.22, 78 cases). Over the same w14 and earlier, the largest trade-size fifth gives back -2.45 % (t -2.26, 105 cases).
- **F8:** The book has no regime where it pays. Its mean daily return is negative in 8 of the 10 regime labels, with no t above 1 (falling calm +4.7 bps, t 0.68). By weekday and by volatility tercile, the 5-day excess has no t beyond ±1.7. The crowd cases in a rising trend show +13.6 % (t 2.33, 76 cases), but only +6.35 % after winsorising, which is too few cases among too many angles to name a regime.

## Ideas
- `133-02.g1_small-trade-moves-keep-going` (from F2, F3, F7, F1): A coin's three-day move made while its average trade size over those days sits below its own 30-day norm continues in the same direction over the following 5 days. The further the average trade size has shrunk below its norm, the larger the continuation.
- `133-02.g2_crowd-burst-move-continues` (from F4, F5, F6): A coin's three-day move made while its number of trades rises above its own 30-day norm and its average trade size falls below its own norm continues in the same direction over the following 10 days. The larger the trade-count excess and the trade-size shortfall together, the larger the continuation.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
