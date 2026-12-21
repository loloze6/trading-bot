# Backtest of 133-01.c1.c1_calm-broad-rises-revert_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-01.c1.c1_calm-broad-rises-revert_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.099184 | 0.526 |
| w7 | 3 | 0.027714 | -1.548 |
| w8 | 14 | -0.01386 | 26.403 |
| w9 | 12 | -0.036335 | 8.758 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.008408 | 7.089 |
| w13 | 9 | 0.017399 | -13.395 |
| w14 | 20 | -0.019071 | -19.138 |
| w15 | 1 | 0.133768 | 8.79 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 35 | 0.102791 | 17.072 |
| w19 | 31 | -0.058449 | 6.045 |
| w20 | 6 | 0.081115 | 16.885 |
| w21 | 22 | 0.103241 | 5.617 |
| w22 | 27 | 0.034589 | -17.518 |
| w23 | 26 | -0.069454 | -24.324 |
| w24 | 39 | -0.040939 | -16.717 |
| w25 | 28 | -0.039109 | -15.63 |
| w26 | 8 | -0.082066 | -7.142 |
| w27 | 9 | 0.039645 | -6.451 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | 0.137905 | -4.32 |
| w30 | 12 | -0.022323 | -4.176 |
| w31 | 27 | 0.08454 | 18.518 |
| w32 | 32 | -0.13427 | -21.702 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 31 | 0.19571 | 56.837 |
| w19 | 26 | -0.19332 | -19.527 |
| w20 | 8 | 0.0285 | -0.347 |
| w21 | 26 | 0.084422 | 31.951 |
| w22 | 24 | -0.029789 | -23.773 |
| w23 | 18 | 0.12218 | 2.642 |
| w24 | 52 | 0.111841 | -38.191 |
| w25 | 9 | -0.070341 | 9.696 |
| w26 | 19 | -0.070708 | -24.268 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | 0.120316 | -12.607 |
| w30 | 30 | -0.062639 | 9.742 |
| w31 | 30 | -0.017834 | -25.945 |
| w32 | 31 | -0.134923 | -11.669 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | -0.034871 | -1.414 |
| w9 | 12 | -0.092268 | -1.742 |
| w10 | 11 | 0.083756 | -12.064 |
| w11 | 9 | -0.02579 | -18.081 |
| w12 | 18 | 0.047836 | 11.999 |
| w13 | 10 | -0.076208 | -25.282 |
| w14 | 20 | -0.031722 | -30.517 |
| w15 | 5 | 0.210079 | 9.526 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | 0.173891 | 18.048 |
| w19 | 15 | -0.003163 | 13.824 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | -0.044542 | 14.017 |
| w22 | 36 | 0.005074 | -8.849 |
| w23 | 34 | -0.043753 | -5.499 |
| w24 | 39 | 0.152348 | -5.714 |
| w25 | 1 | 0.061338 | 17.235 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.055578 | -25.766 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.262585 | -24.422 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.137129 | 9.517 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 49 | 0.124582 | -18.812 |
| w25 | 2 | -0.113366 | -0.5 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.081562 | 9.903 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.010075 | -22.016 |
| w30 | 10 | 0.012964 | 2.295 |
| w31 | 28 | 0.126091 | 16.347 |
| w32 | 35 | -0.195887 | -37.153 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.076905 | 9.861 |
| w21 | 19 | -0.037437 | 28.379 |
| w22 | 14 | -0.029952 | -24.833 |
| w23 | 26 | -0.214275 | -10.482 |
| w24 | 30 | -0.015568 | -41.725 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.013928 | -9.182 |
| w27 | 41 | -0.163089 | -33.529 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.024178 | -7.942 |
| w30 | 28 | 0.119745 | 38.296 |
| w31 | 26 | 0.091676 | 14.262 |
| w32 | 27 | -0.243285 | -34.806 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.048322 | 5.043 |
| w18 | 41 | 0.150902 | 32.389 |
| w19 | 26 | -0.019641 | -3.935 |
| w20 | 3 | 0.03368 | 8.75 |
| w21 | 7 | -0.302785 | -52.35 |
| w22 | 24 | 0.00896 | -14.525 |
| w23 | 38 | 0.08309 | 9.534 |
| w24 | 54 | 0.003713 | -36.17 |
| w25 | 1 | 0.069938 | 10.84 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.1276 | -0.403 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.053933 | -14.854 |
| w30 | 17 | -0.061783 | 1.579 |
| w31 | 35 | 0.080972 | 7.408 |
| w32 | 35 | -0.123897 | -18.679 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | 0.042554 | -40.446 |
| w23 | 26 | 0.015253 | -1.994 |
| w24 | 53 | -0.029873 | -69.827 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 35 | 0.034108 | -9.012 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.153765 | -0.029 |
| w30 | 10 | -0.049299 | 1.729 |
| w31 | 26 | 0.099129 | 3.122 |
| w32 | 15 | -0.092652 | -24.751 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 33 | 0.05351 | 24.201 |
| w24 | 28 | -0.002407 | -57.774 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.023258 | -7.143 |
| w27 | 44 | -0.013166 | -31.36 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.040554 | -7.624 |
| w30 | 12 | -0.059243 | -9.092 |
| w31 | 27 | 0.146931 | 20.403 |
| w32 | 33 | -0.072592 | 11.292 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.059805 | 26.436 |
| w21 | 11 | -0.007752 | 25.907 |
| w22 | 28 | -0.039436 | -24.067 |
| w23 | 38 | 0.133669 | 36.172 |
| w24 | 47 | -0.0055 | -35.509 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.202515 | -51.984 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.062713 | -10.943 |
| w30 | 15 | -0.022788 | 6.39 |
| w31 | 31 | 0.073221 | 14.377 |
| w32 | 37 | -0.1736 | -41.283 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 15 | 0.040529 | 36.619 |
| w22 | 40 | -0.112406 | -34.475 |
| w23 | 42 | -0.007869 | 1.081 |
| w24 | 42 | -0.070496 | -43.234 |
| w25 | 7 | -0.064125 | -14.048 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.122027 | -1.016 |
| w30 | 24 | 0.066042 | 22.09 |
| w31 | 16 | 0.078691 | 34.293 |
| w32 | 19 | -0.295694 | -37.215 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.05746 | -11.027 |
| w27 | 44 | -0.053464 | -18.506 |
| w28 | 5 | -0.081197 | -4.097 |
| w29 | 10 | 0.145769 | 12.304 |
| w30 | 16 | 0.054479 | -8.762 |
| w31 | 26 | 0.105863 | -1.019 |
| w32 | 10 | -0.047445 | -22.487 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | 0.030176 | 3.572 |
| w11 | 8 | -0.150729 | -11.889 |
| w12 | 20 | -0.040152 | -10.988 |
| w13 | 5 | 0.018191 | -28.25 |
| w14 | 18 | 0.01319 | -11.215 |
| w15 | 22 | -0.01962 | -17.511 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 34 | 0.109602 | 36.44 |
| w19 | 27 | -0.001434 | 11.922 |
| w20 | 3 | 0.037456 | 12.995 |
| w21 | 5 | 0.075631 | 6.734 |
| w22 | 41 | -0.137029 | -39.409 |
| w23 | 24 | -0.190861 | -59.003 |
| w24 | 19 | 0.0732 | -4.579 |
| w25 | 1 | 0.057994 | 10.944 |
| w26 | 10 | -0.132638 | -3.476 |
| w27 | 23 | -0.088875 | -31.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.143568 | 6.506 |
| w30 | 26 | 0.073953 | 2.018 |
| w31 | 1 | 0.165027 | 6.418 |
| w32 | 2 | 0.117683 | 32.448 |


## The regime (common/regime.md, A regime's measures)

22894 coin-days, 7449 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 44 of 348 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 156 | 35.0 | 46.8 | 1724 | 0.029 % |
| choppy | 24.1 % | 211 | 23.0 | 26.2 | 1999 | -0.223 % |
| falling | 44.0 % | 169 | 60.0 | 59.6 | 3726 | -0.116 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 338 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 179 | 64.0 | 62.3 | 7349 | -0.110 % |
| agitated | 32.6 % | 150 | 40.0 | 49.7 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 100 | -0.160 % |

**Regime**: false changes 55 of 618 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 98 | 18.0 | 25.4 | 1696 | 0.035 % |
| rising agitated | 14.7 % | 88 | 29.0 | 38.3 | 0 | - |
| choppy calm | 12.9 % | 138 | 19.0 | 21.4 | 1952 | -0.220 % |
| choppy agitated | 6.0 % | 75 | 19.0 | 18.3 | 0 | - |
| falling calm | 24.9 % | 129 | 30.0 | 44.2 | 3701 | -0.119 % |
| falling agitated | 11.9 % | 81 | 31.0 | 33.5 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 100 | -0.160 % |
