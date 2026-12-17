# Backtest of 133-04_broken-tested-high-runs-up_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-04_broken-tested-high-runs-up_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.088425 | 34.752 |
| w2 | 2 | 0.015007 | 9.216 |
| w3 | 30 | -0.100936 | -36.039 |
| w4 | 15 | -0.109222 | 102.256 |
| w5 | 2 | -0.085353 | 10.79 |
| w6 | 4 | 0.204982 | 87.397 |
| w7 | 4 | -0.151403 | -10.302 |
| w8 | 0 | None | 0.0 |
| w9 | 1 | -0.010627 | -9.477 |
| w10 | 6 | 0.084582 | 30.73 |
| w11 | 8 | 0.043525 | 0.736 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | -0.034809 | 0.241 |
| w15 | 2 | 0.050033 | -0.692 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.029743 | -4.119 |
| w19 | 1 | 0.061192 | 5.923 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 0.069201 | 1.647 |
| w22 | 6 | -0.145013 | -6.992 |
| w23 | 12 | -0.028473 | -28.803 |
| w24 | 10 | 0.0992 | 15.317 |
| w25 | 7 | 0.001085 | 0.341 |
| w26 | 2 | -0.040706 | -8.782 |
| w27 | 10 | -0.003258 | 25.096 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.044986 | 5.786 |
| w30 | 6 | -0.300663 | -30.344 |
| w31 | 13 | 0.000486 | -13.341 |
| w32 | 10 | 0.130696 | 2.683 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.050176 | -11.513 |
| w18 | 6 | -0.017494 | -8.666 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.041904 | 24.486 |
| w22 | 5 | 0.047317 | 11.521 |
| w23 | 4 | 0.031918 | -19.541 |
| w24 | 1 | 0.074012 | 22.239 |
| w25 | 7 | 0.030638 | 18.516 |
| w26 | 2 | 0.10081 | 2.757 |
| w27 | 11 | -0.063341 | -9.716 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.098908 | -15.362 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.076918 | -30.958 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.025315 | -1.034 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.059003 | 51.04 |
| w11 | 4 | -0.031538 | -3.614 |
| w12 | 2 | -0.075799 | 5.646 |
| w13 | 5 | 0.042301 | 3.0 |
| w14 | 25 | -0.156894 | 10.321 |
| w15 | 3 | 0.138434 | 5.543 |
| w16 | 7 | -0.007456 | 15.098 |
| w17 | 10 | -0.009967 | 4.791 |
| w18 | 8 | -0.076187 | -13.086 |
| w19 | 1 | -0.073052 | -16.62 |
| w20 | 4 | 0.021231 | 4.026 |
| w21 | 12 | 0.101446 | -14.177 |
| w22 | 11 | -0.022018 | -2.673 |
| w23 | 3 | 0.101067 | 14.843 |
| w24 | 16 | 0.101347 | -2.376 |
| w25 | 2 | 0.026922 | -56.903 |
| w26 | 14 | -0.003233 | 2.227 |
| w27 | 28 | 0.04686 | 18.043 |
| w28 | 13 | -0.049055 | -16.092 |
| w29 | 2 | -0.082705 | -7.53 |
| w30 | 8 | -0.230762 | -16.322 |
| w31 | 2 | -0.052768 | -0.639 |
| w32 | 7 | -0.070619 | -3.099 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.444745 | -27.055 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.027567 | -38.123 |
| w22 | 4 | 0.004282 | -0.703 |
| w23 | 4 | -0.153729 | -19.425 |
| w24 | 4 | 0.056203 | 16.512 |
| w25 | 2 | -0.166556 | 8.729 |
| w26 | 7 | -0.007106 | -20.2 |
| w27 | 10 | -0.144871 | -12.217 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.052168 | -15.335 |
| w32 | 12 | -0.039704 | -4.314 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.120864 | -13.629 |
| w22 | 6 | 0.001541 | 16.787 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.008626 | 26.786 |
| w25 | 2 | -0.0147 | 9.93 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.019244 | -9.827 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.086585 | -5.187 |
| w30 | 5 | -0.015202 | -39.73 |
| w31 | 2 | 0.028834 | -1.314 |
| w32 | 5 | 0.009005 | 15.772 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.198083 | 71.586 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.025706 | -5.315 |
| w22 | 6 | -0.172001 | -18.206 |
| w23 | 8 | 0.039797 | 5.091 |
| w24 | 2 | -0.053102 | 4.323 |
| w25 | 1 | 0.277662 | 69.157 |
| w26 | 4 | 0.03761 | -15.903 |
| w27 | 4 | -0.016855 | 10.464 |
| w28 | 2 | 0.005859 | 0.182 |
| w29 | 8 | 0.037401 | 14.746 |
| w30 | 1 | -0.143234 | -16.901 |
| w31 | 3 | 0.015042 | -4.447 |
| w32 | 5 | 0.231529 | 39.53 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 5 | 0.135692 | 20.71 |
| w3 | 6 | 0.032308 | -9.056 |
| w4 | 1 | -0.045997 | -2.661 |
| w5 | 2 | -0.034645 | 2.676 |
| w6 | 5 | -0.024306 | -0.476 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.097581 | 50.859 |
| w12 | 7 | -0.081174 | -15.847 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.145819 | 43.742 |
| w15 | 4 | -0.009188 | 12.547 |
| w16 | 2 | 0.019823 | 8.048 |
| w17 | 2 | 0.075626 | 0.867 |
| w18 | 4 | -0.196704 | -12.815 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.174596 | -18.101 |
| w22 | 16 | 0.088328 | 22.976 |
| w23 | 18 | -0.274756 | -29.471 |
| w24 | 6 | 0.059576 | 32.025 |
| w25 | 4 | 0.014612 | 9.081 |
| w26 | 7 | 0.025473 | -8.458 |
| w27 | 3 | 0.077252 | 11.87 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.063459 | 3.298 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.112607 | -1.469 |
| w32 | 1 | 0.099723 | 13.412 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 180 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 3.6e-05 | -3.53 |
| w11 | 2 | 0.305107 | 18.519 |
| w12 | 8 | -0.098127 | -19.56 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.123918 | 18.032 |
| w15 | 5 | -0.024707 | 12.253 |
| w16 | 2 | -0.02608 | -3.11 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.078146 | -6.548 |
| w21 | 1 | 0.142911 | 31.561 |
| w22 | 7 | -0.086538 | -21.237 |
| w23 | 4 | -0.078612 | -14.636 |
| w24 | 20 | 0.020791 | 11.695 |
| w25 | 6 | -0.047818 | -12.377 |
| w26 | 2 | 0.209499 | 4.203 |
| w27 | 4 | -0.08664 | 15.833 |
| w28 | 1 | -0.072648 | -2.292 |
| w29 | 5 | 0.106873 | 23.906 |
| w30 | 2 | 0.096177 | 3.406 |
| w31 | 5 | 0.076038 | -11.217 |
| w32 | 4 | 0.21729 | 2.253 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | 0.028522 | -10.087 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | -0.042474 | -9.967 |
| w16 | 8 | -0.052053 | 47.514 |
| w17 | 4 | 0.033472 | -24.364 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.06676 | -6.235 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.09306 | 7.471 |
| w22 | 13 | 0.237286 | 40.653 |
| w23 | 2 | -0.092623 | -7.955 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.147309 | -28.714 |
| w30 | 2 | -0.072235 | -4.112 |
| w31 | 1 | 0.120313 | 3.017 |
| w32 | 6 | -0.130619 | -9.508 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.100997 | -23.243 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.037401 | -11.458 |
| w22 | 8 | 0.002731 | 18.626 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.056114 | 9.793 |
| w25 | 4 | -0.009376 | 3.22 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.170197 | 32.038 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.009931 | 2.121 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.026287 | -10.275 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.053305 | -1.808 |
| w23 | 6 | -0.051096 | -21.249 |
| w24 | 3 | 0.018774 | 20.506 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.101728 | 12.196 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.076628 | 56.759 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.027394 | 5.541 |
| w32 | 2 | 0.221829 | 6.72 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.044511 | 50.077 |
| w23 | 2 | -0.006485 | 3.805 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.151573 | 21.99 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.000765 | -1.256 |
| w28 | 2 | 0.003032 | 6.112 |
| w29 | 15 | 0.159701 | 34.545 |
| w30 | 2 | 0.268125 | 5.083 |
| w31 | 4 | -0.055417 | -3.347 |
| w32 | 7 | 0.198629 | 11.177 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 2938 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 873 | 0.078 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 846 | 0.214 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 1219 | 0.290 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 1679 | 0.206 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 715 | 0.076 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 544 | 0.370 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 347 | 0.022 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 307 | 0.148 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 536 | 0.167 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 171 | 0.263 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 796 | 0.313 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 237 | -0.153 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 544 | 0.370 % |
