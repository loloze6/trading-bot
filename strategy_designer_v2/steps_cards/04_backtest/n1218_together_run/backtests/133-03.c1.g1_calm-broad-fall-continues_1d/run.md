# Backtest of 133-03.c1.g1_calm-broad-fall-continues_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-03.c1.g1_calm-broad-fall-continues_1d.md`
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
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.050823 | -0.806 |
| w8 | 24 | 0.061373 | 21.915 |
| w9 | 16 | 0.07593 | 31.972 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | 0.013783 | 17.183 |
| w13 | 13 | -0.008556 | -21.276 |
| w14 | 13 | -0.009491 | -12.649 |
| w15 | 1 | 0.312569 | 5.671 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | -0.025098 | -12.661 |
| w19 | 32 | 0.164956 | 18.954 |
| w20 | 6 | 0.079512 | 28.293 |
| w21 | 38 | -0.077466 | -29.169 |
| w22 | 23 | 0.03969 | -6.087 |
| w23 | 23 | -0.023275 | -2.574 |
| w24 | 23 | -0.122866 | -21.371 |
| w25 | 26 | -0.110698 | -29.099 |
| w26 | 12 | 0.231677 | 11.799 |
| w27 | 10 | 0.040028 | -2.275 |
| w28 | 0 | None | 0.0 |
| w29 | 32 | -0.1327 | -12.53 |
| w30 | 13 | -0.02743 | 11.515 |
| w31 | 36 | -0.159006 | -14.364 |
| w32 | 49 | -0.006913 | -6.547 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 35 | -0.069392 | -11.335 |
| w19 | 35 | 0.157453 | 14.362 |
| w20 | 6 | -0.087494 | 2.716 |
| w21 | 42 | -0.007256 | -6.722 |
| w22 | 20 | -0.035718 | -16.795 |
| w23 | 26 | -0.023785 | -3.03 |
| w24 | 30 | -0.126155 | -35.971 |
| w25 | 16 | 0.043251 | 10.094 |
| w26 | 14 | 0.048158 | -15.498 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.111018 | -27.184 |
| w30 | 44 | -0.087756 | -4.058 |
| w31 | 25 | 0.034255 | -8.636 |
| w32 | 34 | 0.045094 | -1.087 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 19 | 0.055688 | 8.969 |
| w9 | 19 | 0.058095 | 32.397 |
| w10 | 7 | 0.077432 | -1.885 |
| w11 | 14 | -0.002088 | -6.814 |
| w12 | 14 | -0.026826 | 8.13 |
| w13 | 10 | 0.023841 | -13.96 |
| w14 | 16 | -0.259146 | -17.82 |
| w15 | 9 | 0.083025 | -7.913 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 31 | -0.119618 | -3.074 |
| w19 | 23 | 0.138655 | 16.213 |
| w20 | 2 | 0.042296 | -1.512 |
| w21 | 38 | 0.034367 | -11.525 |
| w22 | 32 | -0.225933 | -15.84 |
| w23 | 46 | 0.017599 | 14.044 |
| w24 | 33 | -0.062477 | -34.001 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.008452 | -17.975 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.034191 | -19.312 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.339466 | 10.379 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 35 | -0.07844 | -36.601 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.00925 | -15.297 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | 0.006707 | -4.373 |
| w30 | 15 | 0.008873 | 0.953 |
| w31 | 42 | -0.046227 | -6.285 |
| w32 | 33 | 0.104965 | 22.729 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.05945 | 33.193 |
| w21 | 41 | 0.065639 | 8.55 |
| w22 | 4 | -0.049833 | -6.758 |
| w23 | 36 | 0.06477 | 14.125 |
| w24 | 30 | -0.05338 | -30.533 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.09232 | 15.681 |
| w27 | 29 | 0.035125 | -22.157 |
| w28 | 2 | -0.117124 | -7.472 |
| w29 | 26 | -0.11684 | -8.932 |
| w30 | 60 | -0.075482 | 5.068 |
| w31 | 36 | 0.005049 | -7.961 |
| w32 | 40 | 0.094716 | 4.097 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.031582 | 1.162 |
| w18 | 37 | -0.112868 | 9.656 |
| w19 | 35 | 0.042981 | 12.603 |
| w20 | 5 | 0.221453 | 21.816 |
| w21 | 12 | 0.002753 | -7.809 |
| w22 | 18 | 0.033462 | 7.026 |
| w23 | 47 | 0.068163 | 15.116 |
| w24 | 40 | -0.051803 | -33.966 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.023137 | -9.254 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | -0.092124 | -8.186 |
| w30 | 33 | 0.00094 | 10.199 |
| w31 | 42 | -0.044798 | -0.144 |
| w32 | 46 | 0.000983 | -16.114 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.078773 | -29.222 |
| w23 | 32 | -0.004462 | 6.157 |
| w24 | 29 | -0.030536 | -31.91 |
| w25 | 2 | -0.070455 | -10.536 |
| w26 | 6 | 0.028742 | 1.234 |
| w27 | 27 | 0.117342 | -2.188 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.118203 | -10.481 |
| w30 | 15 | 0.032135 | 10.271 |
| w31 | 34 | 0.005567 | -15.676 |
| w32 | 16 | -0.118357 | -20.692 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 51 | -0.03378 | 30.411 |
| w24 | 22 | 0.109322 | -17.249 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.080972 | 13.055 |
| w27 | 34 | -0.006752 | -25.913 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.131508 | -17.727 |
| w30 | 15 | 0.023005 | -2.163 |
| w31 | 40 | -0.134738 | -9.799 |
| w32 | 47 | -0.016586 | -7.853 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 18 | 0.199908 | 31.903 |
| w21 | 28 | 0.026672 | 10.644 |
| w22 | 19 | -0.06851 | -3.046 |
| w23 | 48 | -0.066627 | 27.667 |
| w24 | 34 | -0.011576 | -25.296 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.011759 | -14.348 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.149335 | -4.645 |
| w30 | 25 | 0.172548 | 14.563 |
| w31 | 43 | -0.044329 | 6.263 |
| w32 | 37 | 0.053545 | -22.248 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 31 | 0.092676 | 24.707 |
| w22 | 33 | 0.03261 | 1.316 |
| w23 | 50 | -0.001621 | 13.103 |
| w24 | 32 | -0.122377 | -46.957 |
| w25 | 2 | -0.394295 | -16.975 |
| w26 | 1 | 0.034641 | 3.189 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.02979 | -18.568 |
| w30 | 46 | -0.11834 | 17.394 |
| w31 | 22 | -0.020366 | -7.773 |
| w32 | 33 | -0.086823 | -37.778 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.131615 | 20.092 |
| w27 | 42 | 0.115531 | -4.654 |
| w28 | 1 | 0.079347 | 3.128 |
| w29 | 17 | -0.057336 | 2.226 |
| w30 | 29 | -0.056778 | -26.797 |
| w31 | 14 | -0.178595 | -19.461 |
| w32 | 6 | 0.002521 | -19.488 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.083954 | 0.551 |
| w11 | 17 | -0.081879 | -19.453 |
| w12 | 28 | -0.035993 | 5.137 |
| w13 | 8 | -0.123703 | -37.013 |
| w14 | 13 | -0.01031 | -5.438 |
| w15 | 16 | 0.07066 | 5.578 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | 0.002693 | 12.734 |
| w19 | 37 | 0.088554 | 20.415 |
| w20 | 5 | 0.129819 | 25.76 |
| w21 | 10 | -0.0267 | 6.073 |
| w22 | 29 | -0.013876 | -4.649 |
| w23 | 18 | 0.000271 | 3.192 |
| w24 | 11 | -0.025517 | -4.03 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.128186 | 8.286 |
| w27 | 14 | -0.021781 | -11.892 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.103739 | -23.671 |
| w30 | 33 | 0.051714 | 5.898 |
| w31 | 1 | 0.044941 | 4.397 |
| w32 | 11 | 0.082452 | 35.661 |


## The regime (common/regime.md, A regime's measures)

22894 coin-days, 7310 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 44 of 348 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 156 | 35.0 | 46.8 | 1514 | 0.017 % |
| choppy | 24.1 % | 211 | 23.0 | 26.2 | 1801 | -0.151 % |
| falling | 44.0 % | 169 | 60.0 | 59.6 | 3995 | -0.019 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 338 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 179 | 64.0 | 62.3 | 7180 | -0.043 % |
| agitated | 32.6 % | 150 | 40.0 | 49.7 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 130 | -0.098 % |

**Regime**: false changes 55 of 618 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 98 | 18.0 | 25.4 | 1482 | 0.021 % |
| rising agitated | 14.7 % | 88 | 29.0 | 38.3 | 0 | - |
| choppy calm | 12.9 % | 138 | 19.0 | 21.4 | 1751 | -0.143 % |
| choppy agitated | 6.0 % | 75 | 19.0 | 18.3 | 0 | - |
| falling calm | 24.9 % | 129 | 30.0 | 44.2 | 3947 | -0.022 % |
| falling agitated | 11.9 % | 81 | 31.0 | 33.5 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 130 | -0.098 % |
