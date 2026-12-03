# Backtest of 103-01.g2_wide-cluster-short-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g2_wide-cluster-short-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | -0.003683 | -1.904 |
| w15 | 21 | 0.120813 | 20.998 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.163958 | -25.824 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.068609 | 10.72 |
| w23 | 5 | 0.173213 | 44.545 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.076138 | -12.688 |
| w27 | 11 | 0.007117 | 2.996 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.040844 | 1.32 |
| w30 | 18 | 0.056556 | 1.57 |
| w31 | 3 | -0.073948 | -10.389 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 18 | 0.026368 | -4.83 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | 0.004747 | -7.862 |
| w22 | 30 | 0.015822 | 4.312 |
| w23 | 2 | 0.007581 | -0.775 |
| w24 | 12 | 0.015493 | 7.412 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.069045 | -9.725 |
| w30 | 13 | -0.014786 | -13.247 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.009587 | -0.888 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.009634 | -2.136 |
| w16 | 4 | 0.124876 | 5.421 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.009012 | 17.344 |
| w19 | 23 | 0.008979 | -9.665 |
| w20 | 3 | -0.053065 | 2.73 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.015575 | 1.169 |
| w25 | 4 | -0.035177 | -7.728 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.057099 | -9.015 |
| w30 | 2 | 0.018281 | -0.164 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.040673 | 16.549 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.044998 | -3.049 |
| w30 | 7 | 0.040895 | 0.881 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | 0.051885 | 16.833 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.04718 | 19.771 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.067295 | 10.981 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.024837 | -10.711 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 54.371 |
| w22 | 20 | 0.042547 | 9.663 |
| w23 | 6 | -0.135943 | -14.687 |
| w24 | 20 | -0.040313 | -2.242 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.112537 | 7.869 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.002448 | 3.497 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.067854 | -7.487 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.028553 | -1.642 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.098103 | -6.684 |
| w11 | 7 | -0.009227 | 2.478 |
| w12 | 9 | -0.038107 | -9.517 |
| w13 | 10 | 0.075146 | 24.89 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | -0.114208 | -17.125 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.018746 | -2.931 |
| w24 | 13 | -0.117488 | -7.522 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.126015 | 13.369 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | -0.109143 | -1.24 |
| w24 | 9 | -0.020926 | 2.105 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.008962 | -1.062 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.152066 | -12.214 |
| w30 | 13 | -0.068931 | -18.347 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.004079 | -0.425 |
| w14 | 4 | 0.314904 | 53.171 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.093322 | 6.41 |
| w18 | 26 | 0.049969 | 1.811 |
| w19 | 4 | -0.050699 | -2.642 |
| w21 | 0 | -0.253158 | 0.0 |
| w22 | 0 | -0.073351 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.083258 | -6.435 |
| w25 | 11 | 0.070733 | 10.947 |
| w26 | 5 | 0.014867 | 1.235 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.179512 | 39.588 |
| w30 | 9 | 0.137352 | 10.899 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.038293 | -3.389 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | -0.114129 | -8.138 |
| w13 | 14 | 0.001889 | 3.748 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.03161 | -7.091 |
| w19 | 13 | -0.104898 | -16.289 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 0 | 0.007184 | 0.0 |
| w22 | 17 | 0.158455 | 28.9 |
| w23 | 28 | 0.024873 | -6.023 |
| w24 | 15 | 0.015728 | 6.011 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | 0.097514 | 20.92 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.18881 | -18.467 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 1 | -0.044906 | 1.947 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.02459 | 16.884 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.178906 | 50.815 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.069834 | 8.632 |
| w30 | 9 | 0.020755 | -4.705 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.229897 | -26.264 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.05774 | -4.116 |
| w24 | 17 | -0.115629 | -8.343 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.128491 | 40.121 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.236646 | 39.845 |
| w30 | 4 | -0.342424 | 2.561 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.150589 | 33.683 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1472 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 21 | 0.702 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1443 | 0.225 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 8 | -0.747 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1452 | 0.208 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 20 | 1.560 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 21 | 0.702 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1423 | 0.206 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 8 | -0.747 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 20 | 1.560 % |
