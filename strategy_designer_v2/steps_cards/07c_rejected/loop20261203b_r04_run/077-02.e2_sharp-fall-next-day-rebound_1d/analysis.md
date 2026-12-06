---
line: 7.c no effect
backtest: 077-02.e2_sharp-fall-next-day-rebound_1d
idea tested: 077-02.e2_sharp-fall-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4273 USD
---
## Findings
- **F1:** The test read the wrong horizon. In falling agitated markets, the one-day fall in 20-day standard deviations does not grade the next day's excess return (day-clustered slope t 0.60, 168 non-overlapping down-day cases on 75 days, matching step 5's t 0.72 on 1187 cases). It does grade the excess return over the next two days (slope +5.1 % per unit, t 2.74, 76 cases, 31 days) and the next three days (slope +8.0 % per unit, t 2.82, 45 cases, 24 days).
- **F2:** The gradient over two and three days comes from the large falls. Split into terciles of fall size, the two-day excess return is −1.73 % for small falls, +0.80 % for mid and +4.27 % for large (t 1.94; strength 0.50 of the coin's usual two-day move; total move +4.9 %). Over three days it is −2.72 %, −0.64 % and +5.79 % (t 1.77; total +6.7 %). The large-fall move is more than ten times the 0.33 % cost of a trade.
- **F3:** The two-day gradient holds in every slice, though the slices are small. Its correlation with fall size is positive on all 5 coins of the explore half (0.02 to 0.75, 8 to 29 cases each) and in every year (0.86 in 2019, 0.28 in 2020, 0.59 in 2021). It stays positive on the other grid offset (t 1.50 at h2; 1.05 and 1.25 on the h3 offsets), so it is not one grid's accident.
- **F4:** The fall over the last two days, measured in usual two-day moves, grades the next two days' excess return even more clearly than the one-day fall (slope t 3.99, 73 cases, 36 days). Over three days its slope is t 1.85.
- **F5:** The rebound is specific to agitated markets, as the brief's theory says. In falling calm markets, falls of any size are followed by continued underperformance with no gradient: mean excess −0.12 % at one day, −0.76 % at three days and −2.10 % to −3.26 % at five days (t down to −2.47), with slope t between −2.13 and +0.59. Choppy agitated markets show a similar two-day gradient (t 3.26), but that regime is off this research's box.

## Ideas
- `077-02.e2.c1_sharp-fall-two-day-rebound` (from F1, F2, F3, F5): In a falling, agitated market, the larger a coin's one-day fall, measured in its 20-day standard deviation of daily returns, the larger its rise over the next two days.
- `077-02.e2.c2_two-day-slide-rebound` (from F4, F2, F5): In a falling, agitated market, the larger a coin's two-day fall, measured in its usual two-day move (its 20-day standard deviation of daily returns scaled to two days), the larger its rise over the next two days.
- `077-02.e2.c3_sharp-fall-three-day-rebound` (from F1, F2, F3): In a falling, agitated market, the larger a coin's one-day fall, measured in its 20-day standard deviation of daily returns, the larger its rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
