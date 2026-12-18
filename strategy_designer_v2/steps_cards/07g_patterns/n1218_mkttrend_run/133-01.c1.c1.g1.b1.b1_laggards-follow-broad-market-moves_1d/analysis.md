---
line: 7.g patterns
backtest: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d
idea tested: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5260 USD
---
## Findings
- **F1:** In rising markets, every coin's next-3-day unusual move rises with the run's average 3-day move against its usual 3-day swing, whether or not the coin lagged. It goes from -2.32 % (t -1.33, 77 cases, 27 days) when that move is below -1.5 usual swings, to -0.63 % (t -0.69) when it is mildly negative and +0.14 % (t 0.11) when it is mildly positive. It reaches +2.64 % (t 2.28, 168 cases, 62 days) between 0.75 and 1.5 swings and +7.23 % (t 2.20, 114 cases, 41 days) between 1.5 and 2.5 swings. Above 2.5 swings it falls back to -0.37 % (71 cases). The regression slope on the signed market move is 86 bps per unit of swing (naive t 2.41, 1,156 cases).
- **F2:** The brief's catch-up is not in the bars. The coin's next-3-day return minus the market's shows no grading on the coin's 3-day gap to the market: across all coins the five gap quintiles give +0.03 %, +0.15 %, -0.20 %, -0.16 % and -0.07 %, with every t between -0.91 and 0.37. In rising markets after a broad rise above one usual swing, the coins that led moved further (+6.68 %, t 2.06, 96 cases) than the laggards (+2.31 %, t 2.02, 180 cases).
- **F3:** The tested laggards' signed unusual move depends on the trend. It is +1.81 % in rising markets (t 2.74, 788 cases, 418 days), +1.01 % in falling markets (t 2.12, 589 cases) and -0.17 % in choppy markets (t -0.31, 438 cases). Its size does not grow with the gap: the five |gap| quintiles give between +0.74 % and +1.69 %, with t from 1.25 to 1.82.
- **F4:** Inside rising markets, the continuation after a broad rise above one usual swing is not in calm periods. It is +5.38 % with agitated agitation (t 1.78, 121 cases) and +5.82 % with unsettled agitation (t 2.72, 83 cases), against -1.06 % in calm (t -1.35, 72 cases). Rising-calm laggards gave +0.52 % (t 0.89), against +1.75 % (t 2.27, 349 cases) in rising agitated.
- **F5:** The rising-market continuation is concentrated in a few years. After a broad rise above one usual swing it gave +5.83 % in 2017 (t 3.10, 84 cases) and +6.67 % in 2021 (t 1.45), but -0.11 % in 2020 (58 cases) and -1.34 % in 2016 (23 cases).
- **F6:** In falling calm markets the laggards moved the market's way by +1.70 % over 3 days (t 2.72, 315 cases, 168 days). They did so more than the coins that had followed (+1.83 %, t 2.87, against +1.00 %, t 1.46). The result was positive in 2018 (+2.64 %, t 2.41) and in 2019 (+1.71 %, t 2.36), but negative in 2020 (-3.13 %, 14 cases).
- **F7:** The book earned 4.3 bps a day against 31.7 bps for holding the coins, with a daily correlation of 0.09 to holding. Its measured edge per case is +0.40 % unusual against a trade cost of 0.32 %. The cases with a broad move of 0.75 to 2.5 usual swings (F1) carry 2.6 % to 7.2 % each, several times that cost.
- **F8:** Weekday showed nothing that stands out: the largest weekday t was 1.43 (Tuesday, +1.83 %). The breadth of the move (share of coins moving the market's way) did not grade the laggards' move: +3.20 % (t 2.24) under 60 % breadth, -0.12 % between 60 % and 80 %, +0.42 % between 80 % and 95 %, and +1.38 % (t 2.67) above 95 %. Given the number of angles read, only F1, F2, F3 and F6 stand clearly above chance, and F1's tail reversal and F5's concentration in a few years argue for caution.

## Ideas
- `133-01.c1.c1.g1.b1.b1.g2_calm-decline-laggards-follow` (from F3, F6): In a falling, calm market, when a coin's own 3-day move has fallen short of the run's coins' average 3-day move in that move's direction, the larger that average move is against its usual 3-day swing, the further the coin moves the market's way over the next 3 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.c1.g1.b1.b1.g1_broad-market-move-continues` (from F1, F2, F4, F7): In a rising, agitated market, the larger the run's coins' average 3-day move against its usual 3-day swing, the further each coin moves the same way over the next 3 days: up after broad rises, down after broad falls, whether the coin led or lagged.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
