# The portfolio's analysis: a1218_today, on the final records `final_ICP-CVX-QNT-MANA` (step 12; parts 1 to 4) (`orchestration/portfolio_analysis/card.md`)

18 strategies; 2052 days, 6521 coin-days of the portfolio (105434 strategy-coin-days). Contributions are sums of daily returns, in points (`common/contribution.md`): they add up to the portfolio's sum of daily returns, +74.4 % (difference 2.2e-16); chained, the daily returns give +89.9 %: the compounding gap is +15.5 %. Sharpe 0.642, yearly +12.1 %.

## 1. By period (`common/period.md`)

A weak window fails step 6's rule read on the window: Sharpe above 0.0 and Calmar above 0.75 (`06_profitability/helper/rule.yaml`). Step 6's other checks (one window left out, trades per day) need several windows or the trades: they do not apply to one window. Holding, the return and the deepest fall are shown, not ruled.

**Weak windows: 10 of 17:** w19 (2022), w21 (2022), w23 (2023), w25 (2024), w26 (2024), w28 (2025), w29 (2025), w30 (2025), w31 (2026), w32 (2026); stretches: 5.

Ranked from the weakest to the strongest (the number of the two checks passed, then Sharpe):

| Rank | Window | Weak | Sharpe | Calmar | Return | Sum | Holding | Sharpe - holding's | Deepest fall | Days |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | w23 (2023) | weak | -4.65 | -2.69 | -6.3 % | -6.4 % | -35.8 % | -2.23 | +6.5 % | 122 |
| 2 | w31 (2026) | weak | -4.06 | -2.60 | -9.6 % | -10.0 % | -12.3 % | -3.84 | +10.2 % | 119 |
| 3 | w30 (2025) | weak | -2.68 | -2.49 | -8.0 % | -8.2 % | -42.2 % | -1.19 | +9.0 % | 121 |
| 4 | w21 (2022) | weak | -2.41 | -2.36 | -3.6 % | -3.7 % | -34.2 % | -1.13 | +4.5 % | 121 |
| 5 | w26 (2024) | weak | -1.78 | -2.34 | -3.5 % | -3.5 % | -29.2 % | -0.72 | +4.3 % | 122 |
| 6 | w28 (2025) | weak | -1.65 | -1.92 | -3.7 % | -3.7 % | -39.4 % | -0.39 | +5.6 % | 119 |
| 7 | w32 (2026) | weak | -1.19 | -1.42 | -5.1 % | -5.0 % | +2.7 % | -1.60 | +10.3 % | 122 |
| 8 | w25 (2024) | weak | -0.34 | -0.62 | -1.5 % | -1.3 % | -17.9 % | 0.02 | +7.3 % | 120 |
| 9 | w29 (2025) | weak | -0.13 | -0.33 | -0.7 % | -0.5 % | +9.9 % | -0.88 | +6.5 % | 122 |
| 10 | w19 (2022) | weak | -0.11 | -0.16 | -0.4 % | -0.3 % | -57.2 % | 1.90 | +6.8 % | 119 |
| 11 | w17 (2021) |  | 0.73 | 2.22 | +2.0 % | +2.1 % | -35.6 % | 0.69 | +2.8 % | 122 |
| 12 | w20 (2022) |  | 0.98 | 3.48 | +2.5 % | +2.6 % | -63.8 % | 2.44 | +2.2 % | 122 |
| 13 | w18 (2021) |  | 2.14 | 48.18 | +55.9 % | +51.6 % | +233.0 % | 0.01 | +5.8 % | 121 |
| 14 | w27 (2024) |  | 2.15 | 5.76 | +14.1 % | +13.8 % | +92.5 % | -0.32 | +8.5 % | 121 |
| 15 | w22 (2023) |  | 2.77 | 8.91 | +11.8 % | +11.5 % | +55.3 % | 0.56 | +4.6 % | 119 |
| 16 | w24 (2023) |  | 3.14 | 14.20 | +17.1 % | +16.2 % | +96.7 % | -0.71 | +4.3 % | 121 |
| 17 | w16 (2021) |  | 4.13 | 15.28 | +20.9 % | +19.3 % | +1681.4 % | -1.08 | +5.2 % | 119 |

By year (names only: windows grouped under their year; no rule reads a year):

| Year | Windows | Weak | Sum of daily returns |
|---|---|---|---|
| 2021 | w16, w17, w18 |  | +73.0 % |
| 2022 | w19, w20, w21 | w19, w21 | -1.4 % |
| 2023 | w22, w23, w24 | w23 | +21.2 % |
| 2024 | w25, w26, w27 | w25, w26 | +9.0 % |
| 2025 | w28, w29, w30 | w28, w29, w30 | -12.4 % |
| 2026 | w31, w32 | w31, w32 | -15.0 % |

## 2. By box (the coin's regime at the previous close, the side of the position held then)

Each cell: the contribution in points (the strategies with a contribution; the share of the portfolio's coin-days on which one of them held a position at the previous close, in the cell: a coin-day can be in several cells, one per strategy; 0 % for "no position at the close").

|  | every window |
|---|---|
| rising calm long | +4.5 (14; 3 %) |
| rising calm short | +1.1 (5; 1 %) |
| rising agitated long | -5.4 (12; 7 %) |
| rising agitated short | +0.7 (5; 4 %) |
| choppy calm long | +0.3 (14; 10 %) |
| choppy calm short | +0.2 (6; 5 %) |
| choppy agitated long | -4.7 (13; 5 %) |
| choppy agitated short | +1.7 (5; 4 %) |
| falling calm long | +4.7 (13; 16 %) |
| falling calm short | +4.8 (6; 15 %) |
| falling agitated long | +2.6 (13; 13 %) |
| falling agitated short | -2.0 (5; 8 %) |
| regime not ready | +75.4 (13; 20 %) |
| regime unknown | +4.3 (18; 24 %) |
| no position at the close | -13.9 (18; 0 %) |

Holding by the coin's regime at the previous close (the market's own move there: was there money to take?): the mean of the coins' daily returns on the portfolio's coin-days, in bps a day (the coin-days).

| Regime | Weak windows | The other windows |
|---|---|---|
| rising calm | -76.9 (149) | +161.0 (85) |
| rising agitated | -54.7 (428) | -72.6 (127) |
| choppy calm | -10.9 (420) | +83.8 (172) |
| choppy agitated | -46.4 (395) | +56.8 (52) |
| falling calm | -15.4 (1169) | +61.8 (358) |
| falling agitated | +13.6 (699) | -20.8 (132) |
| unknown | -5.5 (1211) | +77.0 (1124) |

## 3. By category (`common/idea_category.md`), the two questions that went with results first

**source of return**

|  | every window |
|---|---|
| none named by the config | -1.5 (2; 22 %) |
| reversal | -12.3 (4; 65 %) |
| reversal + seasonality | +1.4 (2; 44 %) |
| trend | +34.3 (5; 92 %) |
| trend + reversal | +21.5 (1; 56 %) |
| trend + seasonality | +30.9 (4; 54 %) |

**horizon**

|  | every window |
|---|---|
| days | +76.8 (14; 88 %) |
| weeks | +9.6 (2; 78 %) |
| within a day | -12.0 (2; 46 %) |

**information**

|  | every window |
|---|---|
| price | +55.9 (10; 96 %) |
| price + calendar | +30.0 (5; 59 %) |
| price + volume | -13.8 (2; 54 %) |
| price + volume + calendar | +2.3 (1; 35 %) |

**compared with**

|  | every window |
|---|---|
| the asset's own past | +74.4 (18; 98 %) |

**method**

|  | every window |
|---|---|
| one rule | +15.6 (3; 53 %) |
| several rules combined | +58.8 (15; 97 %) |

**signal form**

|  | every window |
|---|---|
| none | +74.4 (18; 98 %) |

## 4. The crossings

### Weak windows against the other windows, by box (read first: every coin-day has a box)

|  | weak windows | the other windows |
|---|---|---|
| rising calm long | -2.9 (14; 2 %) | +7.3 (12; 1 %) |
| rising calm short | +1.0 (5; 1 %) | +0.1 (3; 0 %) |
| rising agitated long | -4.7 (12; 5 %) | -0.6 (10; 2 %) |
| rising agitated short | +0.7 (5; 4 %) | +0.0 (2; 1 %) |
| choppy calm long | -8.5 (14; 7 %) | +8.7 (13; 4 %) |
| choppy calm short | -0.7 (6; 4 %) | +1.0 (5; 1 %) |
| choppy agitated long | -5.4 (13; 5 %) | +0.7 (10; 1 %) |
| choppy agitated short | +2.2 (5; 3 %) | -0.5 (4; 0 %) |
| falling calm long | -7.2 (13; 11 %) | +11.9 (12; 5 %) |
| falling calm short | +4.7 (6; 12 %) | +0.1 (5; 3 %) |
| falling agitated long | +3.1 (13; 11 %) | -0.4 (12; 2 %) |
| falling agitated short | -1.3 (5; 7 %) | -0.7 (4; 1 %) |
| regime not ready | -4.7 (13; 8 %) | +80.1 (12; 12 %) |
| regime unknown | -4.9 (18; 16 %) | +9.2 (18; 8 %) |
| no position at the close | -13.9 (18; 0 %) | +0.0 (18; 0 %) |

### Box x source of return, every window

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| rising calm long | +0.0 (1; 0 %) | +0.4 (3; 1 %) | -0.1 (2; 0 %) | +2.4 (4; 3 %) | -0.0 (1; 2 %) | +1.7 (3; 1 %) |
| rising calm short |  |  | +0.3 (1; 0 %) | +0.6 (3; 1 %) |  | +0.1 (1; 0 %) |
| rising agitated long |  | -2.6 (3; 3 %) | +0.2 (2; 1 %) | -1.9 (3; 4 %) | -0.1 (1; 4 %) | -0.9 (3; 1 %) |
| rising agitated short |  |  | -0.3 (1; 0 %) | +1.7 (2; 4 %) |  | -0.7 (2; 0 %) |
| choppy calm long | +1.7 (1; 5 %) | -2.8 (3; 3 %) | -0.5 (2; 1 %) | -0.8 (4; 7 %) | +1.0 (1; 7 %) | +1.6 (3; 2 %) |
| choppy calm short |  |  | +1.0 (1; 1 %) | -0.8 (3; 4 %) |  | +0.1 (2; 1 %) |
| choppy agitated long | -2.3 (1; 1 %) | -2.4 (4; 3 %) | -0.5 (2; 1 %) | +1.3 (3; 3 %) | -0.6 (1; 2 %) | -0.2 (2; 1 %) |
| choppy agitated short |  |  | -0.0 (1; 0 %) | +1.1 (2; 3 %) |  | +0.6 (2; 0 %) |
| falling calm long | +0.0 (1; 0 %) | -1.6 (3; 6 %) | -0.7 (2; 2 %) | +6.0 (3; 10 %) | -0.6 (1; 7 %) | +1.6 (3; 4 %) |
| falling calm short |  |  | +0.1 (1; 1 %) | +2.8 (3; 14 %) |  | +1.9 (2; 2 %) |
| falling agitated long |  | +2.0 (4; 11 %) | +0.5 (2; 1 %) | +0.4 (3; 5 %) | -0.7 (1; 2 %) | +0.5 (3; 2 %) |
| falling agitated short |  |  | -0.4 (1; 0 %) | -1.9 (2; 8 %) |  | +0.2 (2; 1 %) |
| regime not ready |  | +1.9 (3; 20 %) | +0.8 (1; 20 %) | +28.9 (4; 20 %) | +20.1 (1; 20 %) | +23.7 (4; 20 %) |
| regime unknown | -0.0 (2; 16 %) | +1.0 (4; 22 %) | +1.9 (2; 16 %) | -2.7 (5; 21 %) | +1.3 (1; 14 %) | +3.0 (4; 22 %) |
| no position at the close | -0.9 (2; 0 %) | -8.2 (4; 0 %) | -0.8 (2; 0 %) | -3.0 (5; 0 %) | +1.1 (1; 0 %) | -2.2 (4; 0 %) |

### Box x source of return, the weak windows only

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| rising calm long | +0.0 (1; 0 %) | -0.7 (3; 0 %) | -0.2 (2; 0 %) | -1.3 (4; 1 %) | -0.3 (1; 1 %) | -0.5 (3; 0 %) |
| rising calm short |  |  | +0.3 (1; 0 %) | +0.6 (3; 1 %) |  | +0.1 (1; 0 %) |
| rising agitated long |  | -2.3 (3; 2 %) | +0.2 (2; 1 %) | -1.4 (3; 3 %) | -0.1 (1; 3 %) | -1.2 (3; 1 %) |
| rising agitated short |  |  | -0.3 (1; 0 %) | +1.7 (2; 3 %) |  | -0.7 (2; 0 %) |
| choppy calm long | +0.4 (1; 3 %) | -2.4 (3; 2 %) | -0.3 (2; 0 %) | -3.9 (4; 4 %) | -1.7 (1; 4 %) | -0.5 (3; 1 %) |
| choppy calm short |  |  | -0.0 (1; 0 %) | -0.7 (3; 4 %) |  | +0.0 (2; 1 %) |
| choppy agitated long | -2.6 (1; 1 %) | -2.5 (4; 3 %) | -0.6 (2; 1 %) | +1.0 (3; 3 %) | -0.6 (1; 2 %) | -0.1 (2; 1 %) |
| choppy agitated short |  |  | +0.4 (1; 0 %) | +1.2 (2; 3 %) |  | +0.6 (2; 0 %) |
| falling calm long | +0.0 (1; 0 %) | -1.6 (3; 4 %) | -1.3 (2; 1 %) | -1.1 (3; 7 %) | -2.2 (1; 4 %) | -0.9 (3; 3 %) |
| falling calm short |  |  | -0.1 (1; 1 %) | +3.9 (3; 11 %) |  | +0.8 (2; 1 %) |
| falling agitated long |  | +2.3 (4; 9 %) | +0.5 (2; 1 %) | +0.4 (3; 4 %) | -0.7 (1; 1 %) | +0.5 (3; 1 %) |
| falling agitated short |  |  | -0.4 (1; 0 %) | -1.1 (2; 7 %) |  | +0.2 (2; 0 %) |
| regime not ready |  | -1.9 (3; 8 %) | -0.2 (1; 8 %) | -1.4 (4; 8 %) | -1.0 (1; 8 %) | -0.3 (4; 8 %) |
| regime unknown | +0.0 (2; 11 %) | +0.2 (4; 15 %) | +1.1 (2; 11 %) | -6.6 (5; 15 %) | +0.3 (1; 10 %) | +0.1 (4; 15 %) |
| no position at the close | -0.7 (2; 0 %) | -9.0 (4; 0 %) | -0.5 (2; 0 %) | -2.4 (5; 0 %) | +0.4 (1; 0 %) | -1.5 (4; 0 %) |

### Box x horizon, every window

|  | days | weeks | within a day |
|---|---|---|---|
| rising calm long | +3.4 (11; 3 %) | +0.9 (2; 2 %) | +0.1 (1; 1 %) |
| rising calm short | +0.7 (3; 0 %) | +0.4 (2; 1 %) |  |
| rising agitated long | -3.6 (10; 6 %) | -0.8 (1; 2 %) | -1.0 (1; 1 %) |
| rising agitated short | +0.1 (3; 0 %) | +1.3 (1; 4 %) | -0.7 (1; 0 %) |
| choppy calm long | +3.5 (11; 10 %) | -0.5 (2; 6 %) | -2.8 (1; 3 %) |
| choppy calm short | +1.2 (3; 1 %) | -1.1 (2; 4 %) | +0.0 (1; 0 %) |
| choppy agitated long | -3.4 (11; 5 %) | +0.5 (1; 2 %) | -1.7 (1; 1 %) |
| choppy agitated short | +1.0 (3; 1 %) | +0.4 (1; 3 %) | +0.3 (1; 0 %) |
| falling calm long | +4.0 (11; 15 %) | +3.1 (1; 5 %) | -2.3 (1; 4 %) |
| falling calm short | +1.1 (3; 4 %) | +2.1 (2; 13 %) | +1.6 (1; 0 %) |
| falling agitated long | +4.0 (11; 13 %) | -0.2 (1; 2 %) | -1.1 (1; 2 %) |
| falling agitated short | -0.6 (3; 2 %) | -1.6 (1; 7 %) | +0.1 (1; 0 %) |
| regime not ready | +65.7 (10; 20 %) | +7.5 (1; 12 %) | +2.1 (2; 20 %) |
| regime unknown | +5.3 (14; 24 %) | -1.9 (2; 16 %) | +1.0 (2; 14 %) |
| no position at the close | -5.7 (14; 0 %) | -0.5 (2; 0 %) | -7.6 (2; 0 %) |

### Box x horizon, the weak windows only

|  | days | weeks | within a day |
|---|---|---|---|
| rising calm long | -1.5 (11; 2 %) | -0.7 (2; 1 %) | -0.7 (1; 0 %) |
| rising calm short | +0.6 (3; 0 %) | +0.4 (2; 1 %) |  |
| rising agitated long | -3.5 (10; 5 %) | -0.4 (1; 2 %) | -0.9 (1; 1 %) |
| rising agitated short | +0.1 (3; 0 %) | +1.3 (1; 3 %) | -0.7 (1; 0 %) |
| choppy calm long | -2.5 (11; 6 %) | -3.6 (2; 4 %) | -2.4 (1; 2 %) |
| choppy calm short | +0.2 (3; 1 %) | -1.0 (2; 4 %) | +0.0 (1; 0 %) |
| choppy agitated long | -4.0 (11; 5 %) | +0.4 (1; 1 %) | -1.8 (1; 1 %) |
| choppy agitated short | +1.4 (3; 1 %) | +0.5 (1; 3 %) | +0.3 (1; 0 %) |
| falling calm long | -6.1 (11; 10 %) | +0.5 (1; 3 %) | -1.6 (1; 3 %) |
| falling calm short | +0.1 (3; 3 %) | +3.4 (2; 11 %) | +1.2 (1; 0 %) |
| falling agitated long | +3.8 (11; 11 %) | -0.1 (1; 1 %) | -0.6 (1; 1 %) |
| falling agitated short | -0.4 (3; 2 %) | -1.0 (1; 6 %) | +0.1 (1; 0 %) |
| regime not ready | -2.2 (10; 8 %) | -0.8 (1; 4 %) | -1.7 (2; 8 %) |
| regime unknown | -2.4 (14; 16 %) | -2.6 (2; 11 %) | +0.1 (2; 10 %) |
| no position at the close | -4.9 (14; 0 %) | -0.4 (2; 0 %) | -8.6 (2; 0 %) |

### Window x box (every window, for the stretch's shape)

|  | rising calm long | rising calm short | rising agitated long | rising agitated short | choppy calm long | choppy calm short | choppy agitated long | choppy agitated short | falling calm long | falling calm short | falling agitated long | falling agitated short | regime not ready | regime unknown | no position at the close |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w16 |  |  |  |  |  |  |  |  |  |  |  |  | +19.3 (9; 2 %) |  |  |
| w17 |  |  |  |  |  |  |  |  |  |  |  |  | +2.1 (11; 2 %) |  |  |
| w18 |  |  | -0.2 (6; 0 %) | -0.0 (1; 0 %) |  |  |  |  |  |  |  |  | +51.0 (12; 1 %) | +0.9 (4; 0 %) | -0.1 (12; 0 %) |
| w19 | -1.4 (9; 0 %) | +0.0 (3; 0 %) |  | +1.7 (3; 0 %) | -2.6 (10; 0 %) | +0.9 (4; 0 %) |  |  |  | +2.1 (4; 0 %) |  |  |  | -0.0 (17; 1 %) | -1.0 (17; 0 %) |
| w20 |  |  |  |  |  |  |  |  | +0.1 (6; 0 %) | +2.3 (5; 0 %) | +1.1 (10; 1 %) | -0.8 (2; 1 %) | +2.1 (9; 2 %) | -1.5 (17; 1 %) | -0.8 (17; 0 %) |
| w21 |  |  |  |  |  |  |  |  | -1.8 (10; 1 %) | +1.2 (4; 2 %) |  |  | -2.2 (11; 6 %) |  | -0.9 (17; 0 %) |
| w22 | -0.3 (7; 0 %) | +0.0 (2; 0 %) | +0.1 (5; 0 %) | +0.0 (1; 0 %) | +0.3 (3; 1 %) | +0.0 (1; 0 %) | +0.5 (10; 0 %) | -0.1 (4; 0 %) | +3.2 (9; 0 %) |  |  |  | +5.6 (11; 5 %) | +1.7 (18; 1 %) | +0.2 (18; 0 %) |
| w23 | -0.3 (4; 0 %) | +0.1 (3; 0 %) |  |  | -0.4 (6; 0 %) | +0.6 (4; 1 %) |  |  | -3.0 (11; 3 %) | +1.6 (6; 3 %) |  |  | -2.5 (13; 2 %) | -0.1 (18; 0 %) | -2.3 (18; 0 %) |
| w24 | +7.6 (12; 1 %) | +0.0 (1; 0 %) |  |  | +0.3 (13; 2 %) | +1.0 (3; 0 %) |  |  | +7.5 (10; 3 %) | -1.1 (5; 2 %) |  |  |  | +0.9 (17; 1 %) | -0.1 (18; 0 %) |
| w25 | -0.1 (1; 0 %) | +0.1 (1; 0 %) | -2.7 (11; 4 %) | -0.9 (5; 2 %) |  |  | +3.0 (12; 2 %) | -0.2 (4; 1 %) |  |  | +0.1 (6; 0 %) | -0.1 (2; 0 %) |  | +0.9 (18; 2 %) | -1.5 (18; 0 %) |
| w26 |  |  | -0.1 (8; 0 %) | +0.1 (3; 0 %) |  |  | -4.6 (13; 1 %) | +1.1 (5; 0 %) | -0.5 (11; 1 %) | +2.1 (5; 1 %) | +0.5 (13; 3 %) | +0.2 (4; 2 %) |  | -1.2 (18; 2 %) | -1.1 (18; 0 %) |
| w27 |  |  | -0.5 (10; 1 %) | +0.0 (2; 0 %) | +8.1 (13; 1 %) | -0.1 (2; 0 %) | +0.2 (2; 0 %) | -0.4 (1; 0 %) | +1.1 (12; 2 %) | -1.1 (5; 1 %) | -1.6 (11; 1 %) | +0.1 (4; 1 %) |  | +7.2 (18; 4 %) | +0.8 (18; 0 %) |
| w28 |  |  | -1.9 (11; 1 %) | -0.3 (3; 1 %) |  |  | -1.5 (11; 1 %) | +1.2 (4; 1 %) | -0.0 (3; 0 %) | -0.0 (2; 0 %) | +0.6 (13; 3 %) | -0.3 (5; 2 %) |  | +0.5 (18; 1 %) | -2.0 (18; 0 %) |
| w29 | -0.4 (13; 1 %) | +0.3 (4; 1 %) |  |  | +1.3 (13; 2 %) | -0.8 (5; 1 %) | +0.2 (7; 0 %) | +0.0 (1; 0 %) | +0.5 (11; 2 %) | -2.0 (6; 1 %) | +0.6 (6; 0 %) |  |  | +0.9 (18; 2 %) | -1.1 (18; 0 %) |
| w30 | -0.8 (10; 0 %) | +0.5 (3; 0 %) |  |  | -3.2 (13; 1 %) | -1.4 (6; 1 %) | +0.6 (11; 0 %) | -0.1 (2; 0 %) | -1.0 (11; 1 %) | +0.4 (6; 1 %) | +0.7 (10; 2 %) | +0.3 (4; 2 %) |  | -3.0 (18; 3 %) | -1.3 (18; 0 %) |
| w31 |  |  |  |  | -0.3 (3; 0 %) | -0.0 (1; 0 %) | -2.5 (13; 0 %) | +0.3 (3; 0 %) | -2.0 (12; 2 %) | -0.6 (5; 1 %) | +0.8 (13; 2 %) | -1.4 (5; 1 %) |  | -2.8 (18; 4 %) | -1.3 (18; 0 %) |
| w32 |  |  |  |  | -3.2 (14; 2 %) | -0.0 (6; 1 %) | -0.7 (2; 0 %) |  | +0.6 (12; 2 %) | -0.1 (6; 3 %) | -0.3 (4; 0 %) | -0.0 (1; 0 %) |  | -0.1 (18; 2 %) | -1.3 (18; 0 %) |

### Window x source of return

|  | none named by the config | reversal | reversal + seasonality | trend | trend + reversal | trend + seasonality |
|---|---|---|---|---|---|---|
| w16 |  | +3.1 (2; 2 %) | +0.4 (1; 2 %) | +3.9 (2; 2 %) | +5.4 (1; 2 %) | +6.5 (3; 2 %) |
| w17 |  | +0.6 (2; 2 %) | +0.9 (1; 2 %) | -1.4 (4; 2 %) | +1.9 (1; 2 %) | +0.2 (3; 2 %) |
| w18 |  | +1.8 (3; 2 %) | -0.4 (1; 1 %) | +22.9 (4; 2 %) | +11.2 (1; 2 %) | +15.9 (3; 2 %) |
| w19 | -0.4 (2; 1 %) | -0.5 (4; 1 %) | -0.4 (1; 0 %) | +1.7 (5; 2 %) | -0.8 (1; 1 %) | +0.2 (4; 1 %) |
| w20 | +0.0 (2; 1 %) | -0.5 (4; 3 %) | -0.5 (1; 3 %) | +2.4 (5; 3 %) | -0.3 (1; 3 %) | +1.5 (4; 3 %) |
| w21 | +0.0 (2; 0 %) | -2.2 (4; 6 %) | -0.6 (1; 6 %) | -0.4 (5; 7 %) | -0.9 (1; 6 %) | +0.3 (4; 6 %) |
| w22 | +0.4 (2; 1 %) | -0.5 (4; 6 %) | +0.8 (2; 6 %) | +5.6 (5; 7 %) | +2.7 (1; 7 %) | +2.3 (4; 6 %) |
| w23 | -0.1 (2; 0 %) | -2.7 (4; 3 %) | -0.1 (2; 3 %) | -1.4 (5; 7 %) | -1.3 (1; 3 %) | -0.8 (4; 4 %) |
| w24 | +0.6 (2; 2 %) | +0.8 (4; 3 %) | +0.9 (2; 2 %) | +6.8 (5; 7 %) | +2.6 (1; 4 %) | +4.5 (4; 3 %) |
| w25 | +0.0 (2; 2 %) | -2.5 (4; 4 %) | +0.6 (2; 2 %) | +1.0 (5; 7 %) | +0.6 (1; 4 %) | -1.1 (4; 2 %) |
| w26 | -2.1 (2; 2 %) | -0.9 (4; 6 %) | +0.2 (2; 2 %) | -2.0 (5; 7 %) | -0.8 (1; 3 %) | +2.0 (4; 3 %) |
| w27 | +0.3 (2; 4 %) | +0.2 (4; 6 %) | +0.8 (2; 4 %) | +5.4 (5; 7 %) | +3.8 (1; 5 %) | +3.2 (4; 5 %) |
| w28 | -0.4 (2; 1 %) | -2.4 (4; 5 %) | +0.2 (2; 2 %) | -0.5 (5; 7 %) | -0.1 (1; 2 %) | -0.4 (4; 2 %) |
| w29 | +0.2 (2; 2 %) | -1.0 (4; 3 %) | -0.2 (2; 2 %) | -0.8 (5; 7 %) | +0.6 (1; 4 %) | +0.6 (4; 4 %) |
| w30 | +0.5 (2; 2 %) | -1.9 (4; 5 %) | -0.8 (2; 2 %) | -3.4 (5; 6 %) | -0.9 (1; 3 %) | -1.7 (4; 3 %) |
| w31 | -0.6 (2; 3 %) | -1.7 (4; 6 %) | -0.2 (2; 4 %) | -4.4 (5; 7 %) | -2.0 (1; 4 %) | -1.1 (4; 4 %) |
| w32 | -0.0 (2; 2 %) | -2.0 (4; 3 %) | -0.3 (2; 2 %) | -1.1 (5; 7 %) | -0.2 (1; 3 %) | -1.4 (4; 3 %) |

### Window x horizon

|  | days | weeks | within a day |
|---|---|---|---|
| w16 | +15.7 (7; 2 %) |  | +3.6 (2; 2 %) |
| w17 | +2.6 (8; 2 %) | -0.4 (1; 2 %) | -0.0 (2; 2 %) |
| w18 | +42.8 (9; 2 %) | +7.7 (1; 2 %) | +1.0 (2; 2 %) |
| w19 | -1.2 (13; 2 %) | +1.0 (2; 2 %) | -0.0 (2; 1 %) |
| w20 | +3.2 (13; 4 %) | -0.4 (2; 1 %) | -0.2 (2; 3 %) |
| w21 | -2.1 (13; 7 %) | +0.7 (2; 3 %) | -2.3 (2; 6 %) |
| w22 | +10.4 (14; 7 %) | +1.6 (2; 7 %) | -0.5 (2; 6 %) |
| w23 | -5.3 (14; 6 %) | +1.3 (2; 6 %) | -2.4 (2; 3 %) |
| w24 | +13.0 (14; 6 %) | +2.8 (2; 6 %) | +0.4 (2; 2 %) |
| w25 | +0.3 (14; 6 %) | +0.5 (2; 6 %) | -2.1 (2; 2 %) |
| w26 | -3.6 (14; 7 %) | -0.1 (2; 6 %) | +0.1 (2; 2 %) |
| w27 | +10.4 (14; 7 %) | +2.3 (2; 6 %) | +1.1 (2; 3 %) |
| w28 | -1.4 (14; 6 %) | +0.2 (2; 6 %) | -2.5 (2; 2 %) |
| w29 | +2.3 (14; 7 %) | -1.6 (2; 7 %) | -1.3 (2; 2 %) |
| w30 | -3.8 (14; 6 %) | -2.0 (2; 6 %) | -2.5 (2; 3 %) |
| w31 | -5.2 (14; 7 %) | -2.1 (2; 6 %) | -2.8 (2; 3 %) |
| w32 | -1.5 (14; 6 %) | -1.8 (2; 6 %) | -1.7 (2; 2 %) |

Parts 5 and 6 (the supply and the direction) are not made on the final records: they steer the next run, and the final coins never steer the research (`orchestration/combine/card.md`, "The final test").
