# Backtest of 133-03.b1_broken-tested-low-more-coins_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1_broken-tested-low-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | -0.027877 | -2.99 |
| w2 | 20 | 0.083183 | 2.831 |
| w3 | 27 | -0.151714 | -39.833 |
| w4 | 18 | 0.008461 | -33.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 8 | 0.010674 | 15.078 |
| w9 | 6 | 0.0742 | 27.441 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.042407 | 2.972 |
| w12 | 6 | -0.110979 | -0.909 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.062001 | -23.307 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.03927 | -6.172 |
| w19 | 13 | -0.108408 | -5.246 |
| w20 | 3 | 0.022844 | 6.428 |
| w21 | 15 | -0.130378 | -26.606 |
| w22 | 11 | -0.083667 | -2.435 |
| w23 | 17 | -0.136016 | -29.648 |
| w24 | 16 | -0.065751 | -41.867 |
| w25 | 21 | -0.061314 | -39.465 |
| w26 | 17 | 0.080223 | 38.994 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.074535 | -10.443 |
| w29 | 5 | 0.020128 | -5.342 |
| w30 | 8 | 0.023007 | 0.319 |
| w31 | 3 | 0.100396 | 12.281 |
| w32 | 2 | 0.145121 | 30.91 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.082268 | -1.772 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.094556 | -4.26 |
| w19 | 4 | 0.091153 | 33.612 |
| w20 | 3 | -0.104218 | -2.539 |
| w21 | 9 | -0.098783 | -14.386 |
| w22 | 26 | 0.199934 | 4.171 |
| w23 | 2 | -0.087012 | -6.774 |
| w24 | 9 | -0.005449 | -8.181 |
| w25 | 4 | -0.002509 | 2.202 |
| w26 | 1 | 0.118765 | 11.073 |
| w27 | 9 | -0.008822 | -44.977 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.102132 | -16.137 |
| w30 | 18 | 0.048136 | 29.157 |
| w31 | 14 | -0.091531 | -7.921 |
| w32 | 18 | 0.028528 | 2.67 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | -0.058496 | -14.055 |
| w7 | 1 | 0.133756 | 11.351 |
| w8 | 9 | -0.006979 | 26.248 |
| w9 | 14 | 0.015742 | 20.274 |
| w10 | 5 | -0.109628 | -9.513 |
| w11 | 9 | -0.062929 | -16.655 |
| w12 | 19 | -0.011832 | -3.751 |
| w13 | 6 | -0.064983 | -23.632 |
| w14 | 12 | -0.119114 | -31.594 |
| w15 | 6 | -0.1698 | -11.776 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.015464 | -17.273 |
| w19 | 18 | 0.117073 | 42.665 |
| w20 | 0 | None | 0.0 |
| w21 | 31 | -0.021294 | -27.606 |
| w22 | 17 | 0.028021 | -9.177 |
| w23 | 37 | 0.112871 | 11.284 |
| w24 | 13 | 0.001742 | -9.202 |
| w25 | 17 | 0.137494 | 31.955 |
| w26 | 16 | 0.04292 | -24.299 |
| w27 | 6 | 0.078305 | -7.755 |
| w28 | 5 | -0.077777 | -20.306 |
| w29 | 5 | 0.02787 | 7.724 |
| w30 | 5 | -0.067379 | -0.596 |
| w31 | 4 | -0.085806 | -2.328 |
| w32 | 6 | 0.233891 | 14.208 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.062803 | 2.156 |
| w18 | 2 | 0.020964 | -13.1 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.094767 | -4.045 |
| w21 | 4 | 0.079537 | 6.68 |
| w22 | 15 | -0.046662 | -3.344 |
| w23 | 24 | 0.017944 | 18.466 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.028325 | 12.61 |
| w26 | 5 | -0.028673 | -20.326 |
| w27 | 13 | 0.028093 | -7.67 |
| w28 | 9 | 0.02408 | 12.013 |
| w29 | 7 | -0.029354 | -42.849 |
| w30 | 9 | -0.032428 | 29.187 |
| w31 | 9 | 0.030765 | 12.521 |
| w32 | 30 | 0.100158 | -3.783 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | -0.031 | -6.111 |
| w18 | 7 | -0.061097 | -1.626 |
| w19 | 4 | 0.062009 | 7.26 |
| w20 | 3 | -0.011133 | 4.139 |
| w21 | 14 | 0.027056 | 15.253 |
| w22 | 6 | -0.111601 | -13.018 |
| w23 | 16 | -0.021288 | 17.602 |
| w24 | 11 | -0.010747 | -55.144 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.066939 | 39.776 |
| w27 | 14 | -0.054351 | -41.371 |
| w28 | 3 | 0.166806 | 42.414 |
| w29 | 33 | -0.01217 | -2.968 |
| w30 | 14 | 0.080775 | 26.417 |
| w31 | 11 | -0.095253 | -11.627 |
| w32 | 12 | 0.002932 | -8.205 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.090481 | 1.502 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.016461 | 19.15 |
| w19 | 3 | -0.39126 | -7.222 |
| w20 | 3 | 0.035791 | 11.377 |
| w21 | 6 | 0.004409 | -2.562 |
| w22 | 11 | -0.235842 | -19.873 |
| w23 | 27 | 0.021081 | 12.357 |
| w24 | 24 | 0.042177 | -18.293 |
| w25 | 15 | 0.049724 | -11.686 |
| w26 | 3 | -0.004067 | -1.163 |
| w27 | 3 | 0.079683 | -6.948 |
| w28 | 9 | 0.120631 | 26.327 |
| w29 | 8 | -0.043091 | -14.588 |
| w30 | 5 | 0.058711 | 13.495 |
| w31 | 3 | 0.135325 | 7.593 |
| w32 | 14 | -0.03172 | -5.712 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 6 | 0.013698 | 14.874 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 9 | 0.11117 | -11.329 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.11526 | 3.026 |
| w11 | 3 | 0.030957 | 3.019 |
| w12 | 11 | 0.207599 | 23.663 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | -0.125486 | -21.842 |
| w16 | 2 | 0.03948 | -10.284 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.059477 | 3.835 |
| w19 | 3 | 0.144844 | 16.577 |
| w20 | 19 | -0.03225 | 17.613 |
| w21 | 12 | -0.103207 | -4.462 |
| w22 | 10 | -0.109658 | -35.061 |
| w23 | 17 | -0.1196 | -21.055 |
| w24 | 20 | 0.020497 | -13.341 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.09839 | 20.098 |
| w27 | 21 | -0.011745 | -20.661 |
| w28 | 12 | -0.073623 | -1.088 |
| w29 | 3 | 0.00383 | -9.995 |
| w30 | 9 | 0.108342 | 14.803 |
| w31 | 8 | 0.040231 | 10.608 |
| w32 | 5 | 0.216811 | 43.625 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 181 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 3 | -0.014426 | 13.918 |
| w9 | 7 | -0.046216 | 3.749 |
| w10 | 12 | 0.126188 | 9.081 |
| w11 | 8 | 0.033409 | -10.333 |
| w12 | 11 | -0.005584 | 16.366 |
| w13 | 7 | 0.204118 | 17.681 |
| w14 | 18 | 0.005628 | -21.096 |
| w15 | 1 | 0.049092 | 0.243 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.001013 | -1.969 |
| w18 | 9 | 0.012877 | 9.347 |
| w19 | 17 | -0.056789 | 7.727 |
| w21 | 8 | 0.016674 | -25.781 |
| w22 | 16 | -0.067313 | -27.372 |
| w23 | 6 | -0.001326 | -6.703 |
| w24 | 3 | -0.046957 | -13.627 |
| w25 | 8 | 0.02951 | 2.9 |
| w26 | 18 | -0.13016 | -42.709 |
| w27 | 26 | 0.141385 | -24.761 |
| w28 | 3 | -0.030879 | -20.356 |
| w29 | 8 | 0.075817 | -7.629 |
| w30 | 23 | 0.054996 | 26.761 |
| w31 | 8 | -0.018058 | 18.191 |
| w32 | 37 | 0.043446 | -14.917 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | 0.074808 | 1.134 |
| w14 | 13 | 0.042872 | -23.831 |
| w15 | 8 | 0.012004 | -18.75 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.139589 | 23.589 |
| w19 | 9 | 0.003192 | 9.28 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.067916 | 4.742 |
| w22 | 5 | 0.050201 | -0.885 |
| w23 | 34 | 0.049319 | 46.364 |
| w24 | 3 | 0.016491 | -2.791 |
| w25 | 3 | -0.087634 | -9.553 |
| w26 | 5 | 0.0483 | 34.733 |
| w27 | 2 | 0.006079 | -25.467 |
| w28 | 9 | -0.02219 | 5.386 |
| w29 | 24 | -0.146101 | -29.079 |
| w30 | 12 | 0.147734 | 32.69 |
| w31 | 2 | 0.07874 | 10.617 |
| w32 | 12 | -0.013035 | 22.734 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.04092 | -16.29 |
| w19 | 6 | 0.114982 | 29.701 |
| w20 | 3 | -0.101483 | -4.131 |
| w21 | 4 | 0.139497 | 33.418 |
| w22 | 3 | 0.031288 | -0.882 |
| w23 | 7 | 0.052136 | 5.237 |
| w24 | 17 | 0.079632 | -20.612 |
| w25 | 2 | -0.025543 | -5.54 |
| w26 | 1 | 0.196815 | 8.734 |
| w27 | 3 | -0.026693 | -11.057 |
| w28 | 4 | 0.069603 | 14.67 |
| w29 | 2 | -0.081328 | -3.667 |
| w30 | 12 | -0.057441 | -7.296 |
| w31 | 8 | -0.003111 | 2.485 |
| w32 | 12 | -0.009053 | 3.104 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.089963 | 9.495 |
| w23 | 22 | -0.000261 | 6.146 |
| w24 | 30 | -0.079123 | -41.793 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.048292 | 3.473 |
| w27 | 4 | 0.015797 | -37.537 |
| w28 | 2 | 0.243412 | 29.448 |
| w29 | 4 | 0.046402 | -6.397 |
| w30 | 2 | -0.031423 | -5.147 |
| w31 | 13 | -0.062465 | -31.392 |
| w32 | 2 | 0.164372 | 10.274 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.04106 | 3.195 |
| w22 | 5 | -0.010264 | -12.427 |
| w23 | 23 | 0.035585 | 51.846 |
| w24 | 18 | 0.13845 | -21.507 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.087919 | 31.464 |
| w27 | 2 | 0.002637 | -0.407 |
| w28 | 1 | 0.223393 | 16.045 |
| w29 | 6 | -0.070438 | -19.796 |
| w30 | 3 | -0.037756 | 5.672 |
| w31 | 1 | 0.038037 | 5.616 |
| w32 | 12 | -0.149044 | -23.514 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 5778 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 847 | 0.013 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 1424 | 0.097 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 3507 | -0.077 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 3654 | -0.043 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 1100 | 0.089 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 1024 | -0.061 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 348 | -0.031 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 295 | 0.157 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 846 | 0.055 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 273 | 0.364 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 2460 | -0.078 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 532 | -0.090 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 1024 | -0.061 % |
