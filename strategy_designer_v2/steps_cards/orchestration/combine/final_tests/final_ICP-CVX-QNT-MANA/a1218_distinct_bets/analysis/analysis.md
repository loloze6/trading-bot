# The portfolio's analysis: a1218_distinct_bets, on the final records `final_ICP-CVX-QNT-MANA` (step 12; parts 1 to 4) (`orchestration/portfolio_analysis/card.md`)

34 strategies; 2052 days, 6521 coin-days of the portfolio (204817 strategy-coin-days). Contributions are sums of daily returns, in points (`common/contribution.md`): they add up to the portfolio's sum of daily returns, +30.3 % (difference 0.0e+00); chained, the daily returns give +33.4 %: the compounding gap is +3.0 %. Sharpe 0.703, yearly +5.3 %.

## 1. By period (`common/period.md`)

A weak window fails step 6's rule read on the window: Sharpe above 0.0 and Calmar above 0.75 (`06_profitability/helper/rule.yaml`). Step 6's other checks (one window left out, trades per day) need several windows or the trades: they do not apply to one window. Holding, the return and the deepest fall are shown, not ruled.

**Weak windows: 8 of 17:** w21 (2022), w23 (2023), w25 (2024), w26 (2024), w29 (2025), w30 (2025), w31 (2026), w32 (2026); stretches: 4.

Ranked from the weakest to the strongest (the number of the two checks passed, then Sharpe):

| Rank | Window | Weak | Sharpe | Calmar | Return | Sum | Holding | Sharpe - holding's | Deepest fall | Days |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | w23 (2023) | weak | -5.82 | -2.91 | -2.7 % | -2.7 % | -35.8 % | -3.40 | +2.7 % | 122 |
| 2 | w31 (2026) | weak | -4.02 | -2.64 | -3.1 % | -3.1 % | -12.3 % | -3.80 | +3.5 % | 119 |
| 3 | w30 (2025) | weak | -2.22 | -2.49 | -1.9 % | -1.9 % | -42.2 % | -0.73 | +2.2 % | 121 |
| 4 | w32 (2026) | weak | -2.05 | -1.62 | -2.2 % | -2.2 % | +2.7 % | -2.47 | +4.0 % | 122 |
| 5 | w21 (2022) | weak | -2.00 | -1.84 | -1.7 % | -1.7 % | -34.2 % | -0.72 | +2.8 % | 121 |
| 6 | w25 (2024) | weak | 0.05 | 0.06 | +0.0 % | +0.1 % | -17.9 % | 0.41 | +1.8 % | 120 |
| 7 | w26 (2024) | weak | 0.28 | 0.47 | +0.3 % | +0.3 % | -29.2 % | 1.33 | +1.8 % | 122 |
| 8 | w29 (2025) | weak | 0.30 | 0.55 | +0.3 % | +0.3 % | +9.9 % | -0.45 | +1.6 % | 122 |
| 9 | w28 (2025) |  | 1.38 | 4.96 | +1.5 % | +1.5 % | -39.4 % | 2.64 | +0.9 % | 119 |
| 10 | w20 (2022) |  | 1.75 | 4.66 | +1.9 % | +1.9 % | -63.8 % | 3.21 | +1.2 % | 122 |
| 11 | w18 (2021) |  | 1.86 | 28.94 | +17.8 % | +17.6 % | +233.0 % | -0.27 | +2.2 % | 121 |
| 12 | w27 (2024) |  | 1.90 | 4.64 | +3.3 % | +3.3 % | +92.5 % | -0.57 | +2.2 % | 121 |
| 13 | w24 (2023) |  | 2.42 | 5.67 | +3.7 % | +3.6 % | +96.7 % | -1.43 | +2.0 % | 121 |
| 14 | w22 (2023) |  | 2.62 | 8.83 | +2.1 % | +2.1 % | +55.3 % | 0.40 | +0.7 % | 119 |
| 15 | w19 (2022) |  | 3.03 | 14.20 | +3.0 % | +3.0 % | -57.2 % | 5.04 | +0.7 % | 119 |
| 16 | w17 (2021) |  | 3.08 | 16.97 | +2.6 % | +2.6 % | -35.6 % | 3.05 | +0.5 % | 122 |
| 17 | w16 (2021) |  | 3.09 | 9.63 | +5.9 % | +5.8 % | +1681.4 % | -2.12 | +2.0 % | 119 |

By year (names only: windows grouped under their year; no rule reads a year):

| Year | Windows | Weak | Sum of daily returns |
|---|---|---|---|
| 2021 | w16, w17, w18 |  | +26.0 % |
| 2022 | w19, w20, w21 | w21 | +3.2 % |
| 2023 | w22, w23, w24 | w23 | +3.0 % |
| 2024 | w25, w26, w27 | w25, w26 | +3.6 % |
| 2025 | w28, w29, w30 | w29, w30 | -0.1 % |
| 2026 | w31, w32 | w31, w32 | -5.3 % |

## 2. By box (the coin's regime at the previous close, the side of the position held then)

Each cell: the contribution in points (the strategies with a contribution; the share of the portfolio's coin-days on which one of them held a position at the previous close, in the cell: a coin-day can be in several cells, one per strategy; 0 % for "no position at the close").

|  | every window |
|---|---|
| rising calm long | +2.7 (30; 4 %) |
| rising calm short | +0.4 (12; 3 %) |
| rising agitated long | -1.5 (27; 9 %) |
| rising agitated short | +0.6 (13; 7 %) |
| choppy calm long | +2.0 (28; 12 %) |
| choppy calm short | -0.6 (15; 9 %) |
| choppy agitated long | -1.8 (28; 8 %) |
| choppy agitated short | +1.2 (13; 7 %) |
| falling calm long | +2.1 (27; 25 %) |
| falling calm short | +2.1 (14; 24 %) |
| falling agitated long | +2.1 (27; 14 %) |
| falling agitated short | -0.4 (13; 13 %) |
| regime not ready | +24.6 (27; 20 %) |
| regime unknown | +1.9 (34; 24 %) |
| no position at the close | -5.0 (34; 0 %) |

Holding by the coin's regime at the previous close (the market's own move there: was there money to take?): the mean of the coins' daily returns on the portfolio's coin-days, in bps a day (the coin-days).

| Regime | Weak windows | The other windows |
|---|---|---|
| rising calm | -65.7 (126) | +97.2 (108) |
| rising agitated | -31.1 (285) | -88.0 (270) |
| choppy calm | -9.3 (376) | +61.6 (216) |
| choppy agitated | -46.0 (290) | -12.9 (157) |
| falling calm | -12.6 (1155) | +50.1 (372) |
| falling agitated | +17.0 (492) | -4.7 (339) |
| unknown | -9.8 (1152) | +77.1 (1183) |

## 3. By category (`common/idea_category.md`), the two questions that went with results first

**source of return**

|  | every window |
|---|---|
| none named by the config | +0.4 (2; 60 %) |
| reversal | +1.0 (7; 70 %) |
| reversal + seasonality | +7.7 (5; 94 %) |
| trend | +6.8 (11; 100 %) |
| trend + reversal | +2.9 (2; 88 %) |
| trend + seasonality | +11.5 (7; 68 %) |

**horizon**

|  | every window |
|---|---|
| days | +26.4 (26; 100 %) |
| weeks | +3.9 (6; 100 %) |
| within a day | -0.1 (2; 46 %) |

**information**

|  | every window |
|---|---|
| price | +10.9 (19; 100 %) |
| price + calendar | +17.0 (10; 96 %) |
| price + volume | -1.2 (2; 55 %) |
| price + volume + calendar | +2.2 (2; 38 %) |
| volume | +1.5 (1; 60 %) |

**compared with**

|  | every window |
|---|---|
| the asset's own past | +30.3 (34; 100 %) |

**method**

|  | every window |
|---|---|
| a statistical model | -0.2 (1; 19 %) |
| one rule | +3.4 (4; 100 %) |
| several rules combined | +27.1 (29; 100 %) |

**signal form**

|  | every window |
|---|---|
| breakout | +0.5 (1; 21 %) |
| none | +29.9 (33; 100 %) |

## 4. The crossings

### Weak windows against the other windows, by box (read first: every coin-day has a box)

|  | weak windows | the other windows |
|---|---|---|
| rising calm long | -0.5 (29; 2 %) | +3.2 (28; 2 %) |
| rising calm short | +0.2 (12; 2 %) | +0.2 (11; 1 %) |
| rising agitated long | -0.9 (26; 5 %) | -0.6 (26; 4 %) |
| rising agitated short | +0.1 (12; 4 %) | +0.5 (12; 3 %) |
| choppy calm long | -0.9 (28; 7 %) | +2.9 (27; 4 %) |
| choppy calm short | -0.8 (15; 6 %) | +0.2 (14; 3 %) |
| choppy agitated long | -1.5 (28; 5 %) | -0.3 (26; 3 %) |
| choppy agitated short | +0.4 (13; 4 %) | +0.8 (13; 2 %) |
| falling calm long | -0.9 (27; 18 %) | +3.0 (26; 7 %) |
| falling calm short | +0.9 (14; 18 %) | +1.2 (14; 6 %) |
| falling agitated long | +1.4 (27; 8 %) | +0.7 (26; 5 %) |
| falling agitated short | -0.8 (13; 8 %) | +0.3 (13; 5 %) |
| regime not ready | -2.6 (27; 8 %) | +27.2 (27; 12 %) |
| regime unknown | -0.8 (34; 14 %) | +2.7 (34; 10 %) |
| no position at the close | -4.3 (34; 0 %) | -0.7 (34; 0 %) |

### Box x source of return, every window

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| rising calm long | +0.1 (1; 1 %) | +0.3 (6; 1 %) | +0.6 (5; 2 %) | +0.6 (10; 3 %) | +0.1 (2; 3 %) | +1.0 (6; 1 %) |
| rising calm short |  |  | -0.1 (3; 2 %) | +0.3 (5; 2 %) | +0.2 (1; 0 %) | +0.0 (3; 1 %) |
| rising agitated long | +0.0 (1; 1 %) | -0.6 (5; 3 %) | +0.0 (5; 4 %) | -0.4 (8; 7 %) | -0.2 (2; 7 %) | -0.3 (6; 3 %) |
| rising agitated short |  |  | +0.5 (3; 4 %) | +0.4 (4; 5 %) | +0.0 (1; 0 %) | -0.3 (5; 2 %) |
| choppy calm long | +0.0 (1; 5 %) | +0.5 (6; 7 %) | +0.5 (5; 6 %) | +0.0 (9; 8 %) | +0.1 (2; 8 %) | +0.9 (5; 3 %) |
| choppy calm short |  |  | -0.0 (3; 5 %) | -0.4 (6; 5 %) | +0.1 (1; 3 %) | -0.3 (5; 2 %) |
| choppy agitated long | -0.8 (2; 3 %) | -0.4 (6; 3 %) | -0.3 (5; 4 %) | +0.1 (8; 5 %) | -0.2 (2; 4 %) | -0.2 (5; 2 %) |
| choppy agitated short |  |  | +0.2 (3; 3 %) | +0.4 (4; 5 %) | +0.0 (1; 2 %) | +0.6 (5; 2 %) |
| falling calm long | +0.1 (1; 10 %) | +0.1 (6; 7 %) | -0.1 (5; 13 %) | +0.8 (8; 17 %) | +0.2 (2; 8 %) | +1.0 (5; 6 %) |
| falling calm short |  |  | -0.2 (3; 12 %) | +1.1 (5; 19 %) | -0.1 (1; 14 %) | +1.4 (5; 6 %) |
| falling agitated long | +0.2 (1; 4 %) | +1.3 (6; 11 %) | +0.3 (5; 7 %) | +0.1 (8; 10 %) | -0.0 (2; 2 %) | +0.2 (5; 2 %) |
| falling agitated short |  |  | -0.4 (3; 5 %) | -0.3 (4; 11 %) | +0.1 (1; 9 %) | +0.1 (5; 2 %) |
| regime not ready | +1.0 (1; 20 %) | +0.6 (5; 20 %) | +5.6 (4; 20 %) | +7.3 (8; 20 %) | +2.7 (2; 20 %) | +7.5 (7; 20 %) |
| regime unknown | +0.2 (2; 16 %) | +0.7 (7; 22 %) | +1.7 (5; 22 %) | -2.2 (11; 21 %) | +0.0 (2; 22 %) | +1.5 (7; 22 %) |
| no position at the close | -0.2 (2; 0 %) | -1.5 (7; 0 %) | -0.6 (5; 0 %) | -1.1 (11; 0 %) | -0.0 (2; 0 %) | -1.5 (7; 0 %) |

### Box x source of return, the weak windows only

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| rising calm long | -0.0 (1; 1 %) | -0.1 (6; 1 %) | -0.1 (5; 1 %) | -0.2 (10; 2 %) | -0.1 (2; 1 %) | -0.1 (5; 1 %) |
| rising calm short |  |  | -0.0 (3; 1 %) | +0.2 (5; 1 %) | +0.0 (1; 0 %) | +0.1 (3; 0 %) |
| rising agitated long | +0.0 (1; 1 %) | -0.3 (5; 2 %) | -0.2 (5; 2 %) | -0.1 (7; 4 %) | +0.0 (2; 3 %) | -0.3 (6; 2 %) |
| rising agitated short |  |  | -0.2 (3; 2 %) | +0.0 (3; 2 %) | +0.0 (1; 0 %) | +0.2 (5; 1 %) |
| choppy calm long | -0.0 (1; 3 %) | -0.1 (6; 4 %) | -0.2 (5; 4 %) | -0.6 (9; 5 %) | -0.1 (2; 5 %) | +0.1 (5; 2 %) |
| choppy calm short |  |  | +0.0 (3; 3 %) | -0.5 (6; 4 %) | +0.0 (1; 2 %) | -0.3 (5; 1 %) |
| choppy agitated long | -0.8 (2; 2 %) | -0.4 (6; 3 %) | -0.2 (5; 3 %) | +0.1 (8; 4 %) | -0.1 (2; 2 %) | -0.1 (5; 1 %) |
| choppy agitated short |  |  | +0.1 (3; 2 %) | +0.3 (4; 3 %) | -0.0 (1; 1 %) | +0.0 (5; 1 %) |
| falling calm long | -0.2 (1; 7 %) | -0.0 (6; 5 %) | +0.0 (5; 9 %) | -0.5 (8; 13 %) | -0.0 (2; 5 %) | -0.3 (5; 4 %) |
| falling calm short |  |  | -0.4 (3; 8 %) | +0.4 (5; 15 %) | +0.2 (1; 10 %) | +0.7 (5; 4 %) |
| falling agitated long | +0.2 (1; 2 %) | +1.1 (6; 7 %) | -0.0 (5; 4 %) | +0.0 (8; 6 %) | -0.0 (2; 1 %) | +0.1 (5; 1 %) |
| falling agitated short |  |  | -0.5 (3; 3 %) | -0.1 (4; 7 %) | -0.1 (1; 5 %) | -0.1 (5; 1 %) |
| regime not ready | -0.1 (1; 8 %) | -0.3 (5; 8 %) | -1.5 (4; 8 %) | -0.4 (8; 8 %) | +0.1 (2; 8 %) | -0.3 (7; 8 %) |
| regime unknown | +0.0 (2; 10 %) | +0.2 (7; 13 %) | +1.0 (5; 13 %) | -2.0 (11; 13 %) | -0.0 (2; 13 %) | -0.0 (7; 13 %) |
| no position at the close | -0.2 (2; 0 %) | -1.1 (7; 0 %) | -1.3 (5; 0 %) | -0.7 (11; 0 %) | -0.0 (2; 0 %) | -0.9 (7; 0 %) |

### Box x horizon, every window

|  | days | weeks | within a day |
|---|---|---|---|
| rising calm long | +2.2 (23; 4 %) | +0.5 (6; 3 %) | +0.0 (1; 1 %) |
| rising calm short | +0.2 (8; 2 %) | +0.2 (4; 2 %) |  |
| rising agitated long | -1.2 (22; 9 %) | -0.2 (4; 5 %) | -0.1 (1; 1 %) |
| rising agitated short | +0.9 (10; 5 %) | +0.2 (2; 5 %) | -0.5 (1; 0 %) |
| choppy calm long | +2.4 (22; 12 %) | -0.1 (5; 7 %) | -0.3 (1; 3 %) |
| choppy calm short | -0.1 (10; 7 %) | -0.5 (4; 5 %) | +0.0 (1; 0 %) |
| choppy agitated long | -1.7 (23; 8 %) | +0.1 (4; 3 %) | -0.2 (1; 1 %) |
| choppy agitated short | +0.9 (10; 6 %) | +0.1 (2; 5 %) | +0.2 (1; 0 %) |
| falling calm long | +1.7 (22; 24 %) | +0.6 (4; 9 %) | -0.3 (1; 4 %) |
| falling calm short | +0.3 (10; 21 %) | +0.7 (3; 19 %) | +1.1 (1; 0 %) |
| falling agitated long | +2.2 (22; 13 %) | +0.0 (4; 3 %) | -0.1 (1; 2 %) |
| falling agitated short | -0.3 (10; 12 %) | -0.2 (2; 11 %) | +0.1 (1; 0 %) |
| regime not ready | +21.1 (21; 20 %) | +2.8 (4; 20 %) | +0.7 (2; 20 %) |
| regime unknown | +1.6 (26; 24 %) | -0.2 (6; 16 %) | +0.5 (2; 14 %) |
| no position at the close | -3.7 (26; 0 %) | -0.1 (6; 0 %) | -1.2 (2; 0 %) |

### Box x horizon, the weak windows only

|  | days | weeks | within a day |
|---|---|---|---|
| rising calm long | -0.3 (22; 2 %) | -0.2 (6; 1 %) | -0.1 (1; 0 %) |
| rising calm short | +0.1 (8; 1 %) | +0.2 (4; 1 %) |  |
| rising agitated long | -0.8 (21; 5 %) | -0.1 (4; 3 %) | -0.0 (1; 1 %) |
| rising agitated short | +0.1 (9; 3 %) | -0.0 (2; 2 %) | -0.1 (1; 0 %) |
| choppy calm long | +0.1 (22; 7 %) | -0.8 (5; 4 %) | -0.2 (1; 2 %) |
| choppy calm short | -0.4 (10; 5 %) | -0.4 (4; 4 %) | +0.0 (1; 0 %) |
| choppy agitated long | -1.4 (23; 5 %) | +0.0 (4; 3 %) | -0.2 (1; 1 %) |
| choppy agitated short | +0.5 (10; 4 %) | +0.0 (2; 3 %) | -0.2 (1; 0 %) |
| falling calm long | -0.7 (22; 18 %) | -0.1 (4; 6 %) | -0.2 (1; 3 %) |
| falling calm short | -0.3 (10; 15 %) | +0.3 (3; 15 %) | +0.9 (1; 0 %) |
| falling agitated long | +1.4 (22; 8 %) | +0.0 (4; 2 %) | -0.1 (1; 1 %) |
| falling agitated short | -0.6 (10; 7 %) | -0.1 (2; 7 %) | -0.0 (1; 0 %) |
| regime not ready | -2.2 (21; 8 %) | -0.1 (4; 8 %) | -0.2 (2; 8 %) |
| regime unknown | -0.5 (26; 14 %) | -0.1 (6; 10 %) | -0.1 (2; 8 %) |
| no position at the close | -3.3 (26; 0 %) | -0.1 (6; 0 %) | -1.0 (2; 0 %) |

### Window x box (every window, for the stretch's shape)

|  | rising calm long | rising calm short | rising agitated long | rising agitated short | choppy calm long | choppy calm short | choppy agitated long | choppy agitated short | falling calm long | falling calm short | falling agitated long | falling agitated short | regime not ready | regime unknown | no position at the close |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w16 |  |  |  |  |  |  |  |  |  |  |  |  | +5.8 (24; 2 %) |  |  |
| w17 |  |  |  |  |  |  |  |  |  |  |  |  | +2.6 (26; 2 %) |  |  |
| w18 |  |  | -0.0 (17; 1 %) | +0.1 (5; 0 %) |  |  |  |  |  |  |  |  | +16.9 (27; 1 %) | +0.7 (9; 0 %) | -0.1 (25; 0 %) |
| w19 | +0.3 (20; 0 %) | +0.3 (10; 0 %) | -0.2 (5; 0 %) | +0.3 (5; 0 %) | -0.2 (17; 1 %) | +0.0 (10; 1 %) |  |  | +0.2 (3; 0 %) | +1.2 (7; 0 %) |  |  |  | +0.5 (32; 1 %) | +0.5 (32; 0 %) |
| w20 |  |  |  |  |  |  |  |  | -0.5 (14; 1 %) | +1.3 (13; 0 %) | +0.8 (20; 1 %) | -0.1 (9; 1 %) | +1.0 (24; 2 %) | -0.3 (32; 1 %) | -0.3 (31; 0 %) |
| w21 |  |  |  |  |  |  |  |  | -0.4 (19; 2 %) | +0.5 (12; 2 %) |  |  | -1.4 (26; 6 %) |  | -0.4 (31; 0 %) |
| w22 | -0.1 (15; 0 %) | +0.0 (5; 0 %) | +0.0 (11; 0 %) | +0.0 (4; 0 %) | -0.0 (8; 1 %) | +0.0 (3; 0 %) | +0.2 (22; 1 %) | +0.0 (9; 1 %) | +0.6 (14; 0 %) | +0.0 (5; 0 %) |  |  | +0.9 (26; 5 %) | +0.5 (33; 1 %) | -0.1 (32; 0 %) |
| w23 | -0.1 (7; 0 %) | +0.0 (8; 0 %) |  |  | -0.1 (11; 0 %) | +0.1 (10; 1 %) |  |  | -1.2 (22; 4 %) | +0.6 (14; 5 %) |  |  | -1.2 (27; 2 %) | -0.2 (33; 0 %) | -0.7 (33; 0 %) |
| w24 | +3.0 (27; 1 %) | -0.2 (6; 0 %) |  |  | +0.8 (26; 2 %) | +0.2 (11; 1 %) |  |  | +1.7 (23; 4 %) | -1.2 (13; 4 %) |  |  |  | -0.0 (32; 1 %) | -0.6 (32; 0 %) |
| w25 | -0.1 (5; 0 %) | +0.0 (3; 0 %) | -0.9 (26; 4 %) | +0.0 (12; 3 %) |  |  | +0.3 (26; 2 %) | -0.1 (13; 2 %) |  |  | +0.1 (9; 0 %) | -0.0 (5; 0 %) |  | +0.8 (33; 2 %) | -0.1 (32; 0 %) |
| w26 |  |  | +0.0 (15; 0 %) | +0.0 (8; 0 %) |  |  | -1.1 (28; 1 %) | +0.4 (12; 1 %) | +0.3 (21; 1 %) | +1.2 (13; 1 %) | +0.6 (26; 3 %) | -0.2 (11; 3 %) |  | -0.3 (34; 2 %) | -0.6 (32; 0 %) |
| w27 |  |  | -0.2 (24; 1 %) | +0.1 (8; 1 %) | +2.3 (26; 1 %) | +0.0 (7; 0 %) | +0.0 (8; 0 %) | -0.2 (2; 0 %) | +1.1 (25; 2 %) | -0.2 (12; 2 %) | -0.7 (24; 1 %) | +0.1 (11; 1 %) |  | +0.8 (34; 4 %) | +0.1 (34; 0 %) |
| w28 |  |  | -0.2 (22; 2 %) | -0.0 (10; 2 %) |  |  | -0.5 (21; 2 %) | +1.0 (13; 2 %) | -0.0 (5; 0 %) | +0.0 (5; 0 %) | +0.6 (25; 3 %) | +0.3 (13; 3 %) |  | +0.5 (34; 1 %) | -0.2 (33; 0 %) |
| w29 | -0.1 (27; 1 %) | +0.1 (10; 1 %) |  |  | +0.6 (27; 3 %) | -0.2 (13; 2 %) | +0.1 (15; 0 %) | +0.0 (2; 0 %) | +0.6 (24; 2 %) | -0.6 (14; 2 %) | +0.1 (9; 0 %) | -0.0 (1; 0 %) |  | +0.1 (34; 2 %) | -0.4 (33; 0 %) |
| w30 | -0.3 (22; 1 %) | +0.1 (9; 1 %) |  |  | -0.0 (26; 1 %) | -0.6 (15; 1 %) | -0.1 (21; 1 %) | -0.1 (10; 0 %) | -0.1 (18; 1 %) | +0.0 (14; 1 %) | +0.0 (20; 2 %) | +0.1 (10; 2 %) |  | -0.3 (34; 3 %) | -0.6 (34; 0 %) |
| w31 |  |  |  |  | -0.1 (6; 0 %) | -0.1 (3; 0 %) | -0.6 (25; 0 %) | +0.2 (10; 0 %) | -0.3 (24; 3 %) | -0.7 (13; 2 %) | +0.7 (25; 2 %) | -0.5 (13; 2 %) |  | -1.1 (34; 4 %) | -0.6 (33; 0 %) |
| w32 |  |  |  |  | -1.1 (28; 2 %) | -0.1 (13; 2 %) | -0.2 (6; 0 %) | -0.0 (2; 0 %) | +0.1 (26; 4 %) | -0.1 (14; 5 %) | -0.0 (7; 0 %) | -0.1 (3; 0 %) |  | +0.2 (34; 2 %) | -0.9 (34; 0 %) |

### Window x source of return

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| w16 | +0.3 (1; 2 %) | +0.4 (4; 2 %) | +0.5 (4; 2 %) | +1.8 (7; 2 %) | +1.0 (2; 2 %) | +1.8 (6; 2 %) |
| w17 | -0.0 (1; 2 %) | +0.3 (4; 2 %) | +2.5 (4; 2 %) | -0.3 (8; 2 %) | -0.0 (2; 2 %) | +0.1 (7; 2 %) |
| w18 | +0.6 (1; 1 %) | +0.6 (5; 2 %) | +4.4 (4; 2 %) | +5.3 (8; 2 %) | +1.8 (2; 2 %) | +4.9 (7; 2 %) |
| w19 | +0.0 (2; 1 %) | +0.1 (7; 1 %) | +1.5 (4; 2 %) | +0.4 (10; 2 %) | +0.1 (2; 2 %) | +0.9 (7; 1 %) |
| w20 | -0.0 (2; 3 %) | +0.1 (7; 3 %) | -0.6 (4; 4 %) | +1.3 (10; 4 %) | +0.1 (2; 4 %) | +1.1 (7; 3 %) |
| w21 | -0.1 (2; 6 %) | -0.1 (7; 6 %) | -1.4 (4; 7 %) | -0.2 (10; 7 %) | +0.2 (2; 7 %) | -0.1 (7; 6 %) |
| w22 | +0.3 (2; 6 %) | +0.0 (7; 6 %) | +0.9 (5; 7 %) | +0.7 (10; 7 %) | -0.3 (2; 7 %) | +0.5 (7; 7 %) |
| w23 | -0.2 (2; 4 %) | -0.5 (7; 4 %) | -1.4 (5; 7 %) | -0.5 (10; 7 %) | +0.1 (2; 6 %) | -0.3 (7; 5 %) |
| w24 | +0.3 (2; 4 %) | +0.7 (7; 4 %) | -0.4 (5; 7 %) | +0.9 (10; 7 %) | -0.0 (2; 6 %) | +2.1 (7; 4 %) |
| w25 | +0.1 (2; 3 %) | -0.3 (7; 4 %) | +0.4 (5; 7 %) | +0.2 (10; 7 %) | +0.0 (2; 6 %) | -0.3 (7; 5 %) |
| w26 | -0.6 (2; 4 %) | -0.0 (7; 6 %) | +0.1 (5; 7 %) | -0.4 (11; 7 %) | -0.0 (2; 6 %) | +1.3 (7; 4 %) |
| w27 | +0.1 (2; 5 %) | -0.1 (7; 6 %) | +0.6 (5; 7 %) | +0.9 (11; 7 %) | +0.5 (2; 7 %) | +1.3 (7; 6 %) |
| w28 | -0.1 (2; 3 %) | -0.1 (7; 5 %) | +1.7 (5; 7 %) | -0.1 (11; 7 %) | -0.1 (2; 6 %) | +0.1 (7; 4 %) |
| w29 | +0.0 (2; 4 %) | -0.1 (7; 4 %) | +0.2 (5; 7 %) | -0.1 (11; 7 %) | +0.0 (2; 7 %) | +0.3 (7; 4 %) |
| w30 | +0.0 (2; 4 %) | +0.3 (7; 5 %) | -0.4 (5; 7 %) | -1.4 (11; 7 %) | -0.1 (2; 6 %) | -0.4 (7; 4 %) |
| w31 | -0.3 (2; 4 %) | +0.3 (7; 6 %) | -0.9 (5; 7 %) | -1.2 (11; 7 %) | -0.2 (2; 7 %) | -0.7 (7; 5 %) |
| w32 | -0.1 (2; 4 %) | -0.5 (7; 4 %) | +0.1 (5; 7 %) | -0.4 (11; 7 %) | -0.1 (2; 6 %) | -1.1 (7; 4 %) |

### Window x horizon

|  | days | weeks | within a day |
|---|---|---|---|
| w16 | +4.6 (19; 2 %) | +0.5 (3; 2 %) | +0.6 (2; 2 %) |
| w17 | +2.8 (20; 2 %) | -0.1 (4; 2 %) | -0.1 (2; 2 %) |
| w18 | +15.2 (21; 2 %) | +2.1 (4; 2 %) | +0.3 (2; 2 %) |
| w19 | +2.6 (24; 2 %) | +0.1 (6; 2 %) | +0.3 (2; 1 %) |
| w20 | +1.1 (24; 4 %) | +0.1 (6; 4 %) | +0.7 (2; 3 %) |
| w21 | -1.5 (24; 7 %) | +0.1 (6; 7 %) | -0.3 (2; 6 %) |
| w22 | +1.9 (25; 7 %) | +0.3 (6; 7 %) | -0.1 (2; 6 %) |
| w23 | -2.7 (25; 7 %) | +0.2 (6; 7 %) | -0.2 (2; 3 %) |
| w24 | +2.6 (25; 7 %) | +1.0 (6; 7 %) | +0.0 (2; 2 %) |
| w25 | +0.2 (25; 7 %) | +0.2 (6; 7 %) | -0.4 (2; 2 %) |
| w26 | -0.3 (26; 7 %) | -0.1 (6; 7 %) | +0.7 (2; 2 %) |
| w27 | +2.2 (26; 7 %) | +1.2 (6; 7 %) | -0.0 (2; 3 %) |
| w28 | +1.7 (26; 7 %) | +0.1 (6; 7 %) | -0.3 (2; 2 %) |
| w29 | +0.8 (26; 7 %) | -0.4 (6; 7 %) | -0.2 (2; 2 %) |
| w30 | -1.1 (26; 7 %) | -0.6 (6; 7 %) | -0.2 (2; 3 %) |
| w31 | -2.1 (26; 7 %) | -0.4 (6; 7 %) | -0.6 (2; 3 %) |
| w32 | -1.5 (26; 7 %) | -0.4 (6; 7 %) | -0.3 (2; 2 %) |

Parts 5 and 6 (the supply and the direction) are not made on the final records: they steer the next run, and the final coins never steer the research (`orchestration/combine/card.md`, "The final test").
