# Backtest of 133-04.c1_lone-fall-rebounds-falling_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-04.c1_lone-fall-rebounds-falling_1d.md`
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
| w7 | 0 | None | 0.0 |
| w8 | 6 | 0.094344 | -0.775 |
| w9 | 10 | -0.065994 | -9.073 |
| w10 | 2 | 0.138153 | 0.467 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.02694 | 9.29 |
| w13 | 4 | -0.036849 | -0.061 |
| w14 | 8 | -0.025762 | -2.775 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.118936 | 0.397 |
| w18 | 3 | -0.093481 | -2.538 |
| w19 | 6 | 0.13041 | -0.318 |
| w20 | 13 | 0.092404 | -2.86 |
| w21 | 7 | -0.1109 | 5.263 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.011266 | 1.391 |
| w24 | 11 | -0.031286 | 1.027 |
| w25 | 4 | 0.021332 | 0.597 |
| w26 | 6 | 0.033849 | -0.479 |
| w27 | 9 | 0.018097 | 8.179 |
| w28 | 1 | -0.066224 | -5.692 |
| w29 | 4 | 0.050164 | 5.564 |
| w30 | 2 | 0.094092 | -0.008 |
| w31 | 10 | -0.038681 | -7.499 |
| w32 | 11 | -0.134642 | -11.948 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.025888 | 1.043 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | 0.002916 | -5.401 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | 0.060427 | -7.536 |
| w22 | 5 | -0.033874 | 2.782 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.078991 | -1.013 |
| w31 | 7 | 0.082753 | 4.638 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.171534 | 3.524 |
| w8 | 11 | 0.056048 | 1.044 |
| w9 | 15 | 0.186192 | -1.187 |
| w10 | 16 | 0.102883 | 0.489 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.000535 | -9.005 |
| w13 | 4 | 0.056414 | 7.67 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.008229 | 1.822 |
| w18 | 0 | 0.060408 | 0.0 |
| w19 | 10 | 0.072396 | 4.782 |
| w20 | 10 | 0.106487 | 4.411 |
| w21 | 9 | 0.012168 | 3.652 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.154529 | 3.802 |
| w25 | 13 | 0.020662 | -3.629 |
| w26 | 6 | 0.2301 | 6.726 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.056843 | 8.461 |
| w32 | 6 | 0.018861 | 7.034 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.077628 | 1.477 |
| w24 | 9 | 0.047974 | 15.648 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.070154 | -15.252 |
| w27 | 10 | -0.051621 | -1.219 |
| w28 | 2 | -0.081232 | -3.457 |
| w29 | 10 | 0.101216 | 8.762 |
| w30 | 1 | -0.03833 | -0.138 |
| w31 | 6 | 0.033783 | -3.23 |
| w32 | 4 | -0.054203 | 8.652 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | 0.120185 | -0.89 |
| w19 | 21 | 0.11134 | 12.566 |
| w20 | 11 | -0.108332 | -6.717 |
| w21 | 12 | -0.065481 | -8.189 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.011059 | 6.538 |
| w24 | 9 | -0.017638 | 2.359 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.014529 | 1.428 |
| w27 | 2 | 0.061721 | -0.85 |
| w28 | 10 | -0.071399 | -5.293 |
| w29 | 6 | 0.011839 | -1.698 |
| w30 | 5 | -0.094495 | -6.854 |
| w31 | 11 | 0.121435 | -1.351 |
| w32 | 20 | -0.149782 | -7.165 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.00514 | 1.298 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | 0.04148 | 0.744 |
| w19 | 9 | 0.045204 | 2.872 |
| w20 | 12 | 0.010874 | -4.557 |
| w21 | 6 | 0.015861 | -0.39 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.016862 | 5.277 |
| w24 | 6 | -0.001118 | 0.776 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.031247 | 6.863 |
| w27 | 6 | 0.023654 | 2.611 |
| w28 | 5 | 0.009496 | 3.616 |
| w29 | 9 | -0.001506 | 6.65 |
| w30 | 4 | 0.021401 | -2.438 |
| w31 | 6 | -0.094836 | 0.137 |
| w32 | 16 | 0.043454 | -5.362 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 19 | 0.080688 | -4.78 |
| w21 | 9 | -0.015973 | 1.733 |
| w22 | 2 | 0.012228 | 0.55 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.120088 | 1.699 |
| w27 | 2 | 0.019366 | -0.122 |
| w28 | 4 | -0.207568 | -5.671 |
| w29 | 6 | 0.103847 | 5.253 |
| w30 | 2 | -0.017047 | -1.033 |
| w31 | 8 | -0.041219 | -1.848 |
| w32 | 2 | 0.059003 | 6.711 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.084191 | -9.538 |
| w22 | 2 | 0.054502 | 4.616 |
| w23 | 14 | 0.145282 | 8.004 |
| w24 | 12 | -0.126429 | -9.871 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.058019 | -0.704 |
| w27 | 4 | -0.013679 | -0.967 |
| w28 | 4 | -0.011717 | 1.292 |
| w29 | 7 | 0.025776 | 2.118 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.072738 | -0.506 |
| w32 | 17 | -0.00999 | 8.23 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.132748 | 10.461 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.068565 | 1.658 |
| w20 | 16 | 0.185478 | 7.47 |
| w21 | 19 | -0.032818 | -1.362 |
| w22 | 0 | 0.061098 | 0.0 |
| w23 | 13 | 0.045143 | -1.432 |
| w24 | 13 | 0.086262 | 8.254 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.021328 | -7.124 |
| w27 | 7 | 0.018143 | 0.395 |
| w28 | 2 | 0.166352 | 2.883 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.168897 | 0.282 |
| w31 | 14 | 0.038812 | -4.344 |
| w32 | 9 | -0.028252 | -4.045 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 17 | 0.070261 | -0.633 |
| w19 | 8 | 0.133971 | 2.874 |
| w20 | 13 | 0.269198 | 0.201 |
| w21 | 18 | 0.042033 | -2.676 |
| w22 | 4 | 0.081976 | 3.323 |
| w23 | 5 | -0.054262 | -3.168 |
| w24 | 4 | 0.103898 | 9.39 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.173881 | -11.197 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.057554 | -8.576 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.105619 | -3.685 |
| w31 | 17 | -0.023202 | 5.085 |
| w32 | 15 | -0.111689 | -5.387 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 11 | 0.162073 | 0.003 |
| w24 | 13 | -0.004164 | 8.645 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.009091 | 0.517 |
| w27 | 5 | -0.001888 | -1.526 |
| w28 | 7 | 0.074646 | 2.584 |
| w29 | 11 | 0.081529 | 0.108 |
| w30 | 0 | -0.016319 | 0.0 |
| w31 | 7 | -0.000679 | -4.754 |
| w32 | 2 | 0.115062 | 6.959 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.00789 | 3.594 |
| w9 | 11 | -0.170196 | -8.179 |
| w10 | 15 | 0.008761 | 1.715 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.066031 | -0.579 |
| w13 | 5 | 0.085282 | -0.03 |
| w14 | 7 | 0.05842 | 4.199 |
| w15 | 5 | 0.02548 | 6.388 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.042562 | 1.379 |
| w18 | 11 | -0.097924 | -3.095 |
| w19 | 14 | 0.043754 | 2.82 |
| w20 | 11 | 0.09882 | -5.542 |
| w21 | 6 | -0.193358 | -0.975 |
| w22 | 2 | 0.085784 | 0.728 |
| w23 | 2 | 0.037334 | 57.639 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.119789 | 5.385 |
| w28 | 3 | -0.100091 | -0.147 |
| w29 | 2 | 0.147981 | 0.546 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.04096 | -3.409 |
| w32 | 19 | -0.048058 | -37.577 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 3247 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 392 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.8 % | 174 | 35.0 | 46.9 | 0 | - |
| choppy | 23.9 % | 236 | 23.0 | 26.1 | 30 | 1.103 % |
| falling | 44.3 % | 193 | 58.0 | 58.9 | 3217 | 0.015 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 356 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 185 | 64.0 | 61.5 | 1682 | 0.032 % |
| agitated | 29.6 % | 157 | 40.0 | 48.4 | 767 | -0.023 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 798 | 0.058 % |

**Regime**: false changes 58 of 644 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 101 | 18.0 | 25.1 | 0 | - |
| rising agitated | 13.3 % | 90 | 28.0 | 37.8 | 0 | - |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 20 | 0.859 % |
| choppy agitated | 5.6 % | 80 | 18.0 | 17.9 | 5 | 0.879 % |
| falling calm | 22.7 % | 134 | 29.5 | 43.5 | 1662 | 0.022 % |
| falling agitated | 10.7 % | 85 | 29.0 | 32.4 | 762 | -0.029 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 798 | 0.058 % |
