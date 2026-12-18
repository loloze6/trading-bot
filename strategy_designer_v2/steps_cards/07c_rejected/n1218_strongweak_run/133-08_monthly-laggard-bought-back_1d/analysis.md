---
line: 7.c no effect
backtest: 133-08_monthly-laggard-bought-back_1d
idea tested: 133-08_monthly-laggard-bought-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4184 USD
---
## Findings
- **F1:** Across all coins, the 30-day lag gives nothing tradable at 7 days. The plan's measure has t 0.30. In my own measure, the laggard-side reversal product is +0.026 with t 1.10 (481 cases, 167 days), and the signed gap's correlation with the next 7-day excess return is only -0.063. The response is not graded: by 30-day-gap quintile the excess return runs +2.95 % (deepest laggards), -1.82 %, -1.73 %, +1.25 % and +0.30 % (strongest leaders), so only the deepest fifth bounces.
- **F2:** The laggard bounce appears only in an agitated market, and calm laggards keep slipping instead. Agitated laggards (gap scaled by the coin's own 30-day swing) score +0.075 with t 1.25 (124 cases) and an excess of +5.8 % over 7 days. Calm laggards score -0.012 with t -1.15 (145 cases) and an excess of -3.9 %. In the deepest laggard quintile the 7-day excess is +9.7 % in agitated markets (62 cases) against -3.4 % in calm ones (41 cases).
- **F3:** In a calm market the lag carries on, and more clearly at longer horizons. Over 14 days calm laggards score -0.029 (t -1.00, 59 cases, excess -7.1 %). Over 30 days they score -0.085 (t -2.19, 33 cases, excess -13.2 %). This is the only reading in either round with |t| above 2.
- **F4:** The test measured the idea at too short a horizon and too short a lookback. The signed gap's correlation with the next excess return goes from -0.063 at 7 days to -0.130 at 14 days (t -1.75) and -0.133 at 30 days (t -1.60). With a 60-day gap, laggards score +0.175 over 14 days (t 1.40, 117 cases, excess +5.6 %), and leaders fall back over 30 days (+0.109, t 1.80, 57 cases, excess -7.7 %).
- **F5:** The bounce is not stable across years. The 14-day laggard product has t -2.26 in 2018, -1.42 in 2019 and -1.39 in 2020, against +1.15 in 2017 and +0.57 in 2021. The 7-day product has t +1.60 in 2021 against -1.51 in 2019. The overall flat result mixes the opposite years.
- **F6:** At 7 days the move is too small to trade, even if it were real. The unusual move is +0.35 % per case (t 0.77), about 1.0 times the 0.34 % cost of a trade, and its strength is only 0.024 of the coin's usual 7-day move (14.54 %). The 14- and 30-day excess moves in F2–F4 are several times the cost of a trade.

## Ideas
- `133-08.c1_agitated-laggard-bought-back` (from F2, F1): In an agitated market, a coin whose 30-day return has fallen further below the average 30-day return of the other coins in its market rises over the next 7 days, and the wider that month-long gap, the larger the rise.
- `133-08.c2_calm-laggard-keeps-lagging` (from F3, F2): In a calm market, a coin whose 30-day return has fallen further below the average 30-day return of the other coins in its market keeps falling behind them over the next 30 days, and the wider that gap, the larger the further fall.
- `133-08.c3_two-month-leader-gives-back` (from F4, F6): A coin whose 60-day return has risen further above the average 60-day return of the other coins in its market falls back toward them over the next 30 days, and the larger that two-month lead, the larger the fall.
- `133-08.c4_two-month-laggard-catches-up` (from F4, F6): A coin whose 60-day return has fallen further below the average 60-day return of the other coins in its market rises over the next 14 days, and the wider that two-month gap, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
