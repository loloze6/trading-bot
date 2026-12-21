# Backtest of 133-02.c1.g1_choppy-broad-rise-gives-back_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-02.c1.g1_choppy-broad-rise-gives-back_1d.md`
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
| w7 | 7 | 0.083631 | -0.074 |
| w8 | 4 | -0.021674 | 11.519 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.036247 | -5.002 |
| w11 | 1 | 0.045234 | 0.48 |
| w12 | 2 | -0.049922 | 0.736 |
| w13 | 5 | 0.135562 | -2.062 |
| w14 | 8 | 0.001603 | -11.521 |
| w15 | 18 | 0.029806 | -15.58 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.03504 | 8.728 |
| w18 | 26 | 0.179505 | 15.061 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.089116 | 19.508 |
| w22 | 7 | 0.095825 | -10.173 |
| w23 | 32 | -0.112663 | -20.037 |
| w24 | 7 | 0.138571 | 11.489 |
| w25 | 23 | -0.031142 | -12.735 |
| w26 | 4 | 0.000395 | -1.244 |
| w27 | 18 | 0.056512 | -9.532 |
| w28 | 5 | 0.018665 | 3.769 |
| w29 | 16 | 0.031314 | 0.506 |
| w30 | 13 | 0.084908 | 5.198 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.061239 | 8.225 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.047031 | -5.108 |
| w18 | 11 | 0.112765 | 15.519 |
| w19 | 3 | -0.021868 | 9.073 |
| w20 | 36 | 0.049913 | 19.316 |
| w21 | 3 | 0.146493 | -1.508 |
| w22 | 26 | 0.141973 | 6.328 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.010831 | -7.523 |
| w26 | 22 | -0.106871 | -38.706 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.049455 | 0.507 |
| w31 | 7 | 0.143551 | 3.263 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.027914 | -4.676 |
| w8 | 3 | 0.071705 | 14.105 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.062738 | 0.343 |
| w11 | 4 | -0.11775 | -17.227 |
| w12 | 4 | 0.039047 | 5.211 |
| w13 | 14 | -0.002175 | -23.213 |
| w14 | 8 | 0.095008 | -1.168 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.028387 | -3.27 |
| w18 | 31 | 0.266073 | 57.108 |
| w19 | 16 | -0.054444 | 3.385 |
| w20 | 14 | 0.068474 | 9.226 |
| w21 | 4 | 0.046492 | 0.578 |
| w22 | 26 | -0.122514 | -25.671 |
| w23 | 24 | 0.073881 | 8.173 |
| w24 | 7 | 0.025473 | -17.074 |
| w25 | 11 | -0.037136 | -12.906 |
| w26 | 6 | 0.133506 | -7.598 |
| w27 | 29 | -0.032495 | -30.065 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.033163 | 8.169 |
| w30 | 16 | -0.06726 | -28.313 |
| w31 | 11 | 0.073481 | 0.078 |
| w32 | 24 | 0.052396 | 8.842 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.03467 | -15.385 |
| w23 | 20 | -0.021759 | -9.016 |
| w24 | 12 | 0.056051 | -20.799 |
| w25 | 9 | 0.015506 | 10.04 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.02244 | -4.336 |
| w28 | 4 | 0.283876 | 11.646 |
| w29 | 13 | 0.045762 | -3.317 |
| w30 | 5 | 0.097876 | 6.1 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.155516 | -15.735 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.104274 | -4.814 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.04243 | -49.737 |
| w23 | 13 | 0.046108 | 12.189 |
| w24 | 7 | 0.002611 | -17.34 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.021562 | 6.892 |
| w27 | 13 | -0.118996 | -25.694 |
| w28 | 7 | 0.061639 | 10.657 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.026049 | 8.428 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | 0.052754 | -31.39 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.075769 | -11.531 |
| w18 | 14 | -0.00669 | 13.027 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.296448 | -37.684 |
| w22 | 31 | -0.030069 | -23.868 |
| w23 | 11 | 0.085251 | 11.011 |
| w24 | 10 | 0.11635 | -3.744 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.089018 | 21.404 |
| w27 | 6 | 0.020374 | 3.175 |
| w28 | 4 | 0.206432 | 15.124 |
| w29 | 10 | 0.128644 | 6.317 |
| w30 | 5 | 0.096634 | 8.034 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.01895 | 5.645 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.035204 | 21.563 |
| w22 | 11 | -0.045173 | -54.315 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.090604 | -4.05 |
| w25 | 3 | 0.00606 | -3.79 |
| w26 | 2 | -0.019038 | 3.444 |
| w27 | 14 | 0.002615 | -11.549 |
| w28 | 13 | -0.082183 | 7.146 |
| w29 | 13 | 0.091484 | -0.249 |
| w30 | 7 | 0.031897 | 5.105 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.19006 | -33.022 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.199988 | -5.988 |
| w23 | 3 | 0.045225 | 2.13 |
| w24 | 8 | -0.012335 | -38.864 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.009711 | 4.523 |
| w27 | 9 | -0.027175 | -21.485 |
| w28 | 4 | 0.020481 | 2.521 |
| w29 | 15 | 0.111206 | 6.037 |
| w30 | 3 | 0.093712 | 12.363 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.020753 | -8.775 |
| w18 | 12 | 0.152873 | 9.612 |
| w19 | 9 | 0.001435 | 12.499 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.163051 | 1.109 |
| w23 | 16 | 0.041256 | 4.546 |
| w24 | 21 | -0.022859 | -6.892 |
| w25 | 16 | -0.008566 | -20.229 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.342267 | -51.781 |
| w28 | 17 | 0.068962 | 5.349 |
| w29 | 16 | 0.036243 | -3.717 |
| w30 | 7 | 0.042344 | 2.632 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.276629 | -38.791 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.125227 | 23.645 |
| w19 | 4 | 0.050785 | 6.82 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.044324 | 22.026 |
| w22 | 26 | 0.027321 | -10.945 |
| w23 | 26 | -0.034281 | 11.952 |
| w24 | 18 | -0.112151 | -31.818 |
| w25 | 2 | 0.00635 | -3.841 |
| w26 | 15 | 0.091569 | -6.573 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.176466 | 7.631 |
| w29 | 19 | 0.062924 | -9.744 |
| w30 | 5 | 0.073856 | 11.601 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.316907 | -27.819 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | 0.08553 | 5.363 |
| w24 | 8 | 0.104543 | -3.411 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.025933 | -10.233 |
| w27 | 14 | 0.061369 | -16.769 |
| w28 | 11 | -0.02511 | 13.073 |
| w29 | 11 | 0.181191 | 14.784 |
| w30 | 18 | 0.057121 | 13.037 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.084535 | -31.776 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.117105 | 4.885 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.021279 | 3.297 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | -0.008904 | 4.216 |
| w13 | 8 | 0.057431 | -13.545 |
| w14 | 9 | -0.022776 | -2.675 |
| w15 | 21 | 0.092376 | -4.494 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.055532 | 15.61 |
| w18 | 14 | 0.167007 | 46.164 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.002247 | -21.159 |
| w23 | 18 | -0.245668 | -40.511 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.041947 | -12.656 |
| w26 | 17 | -0.059029 | -3.411 |
| w27 | 11 | -0.025577 | -12.935 |
| w28 | 8 | 0.020567 | 8.843 |
| w29 | 14 | 0.035761 | -8.896 |
| w30 | 14 | 0.037103 | -7.872 |
| w31 | 8 | -0.017432 | -4.542 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 4220 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 392 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.8 % | 174 | 35.0 | 46.9 | 117 | -0.196 % |
| choppy | 23.9 % | 236 | 23.0 | 26.1 | 3953 | -0.114 % |
| falling | 44.3 % | 193 | 58.0 | 58.9 | 150 | -0.018 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 356 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 185 | 64.0 | 61.5 | 2123 | -0.193 % |
| agitated | 29.6 % | 157 | 40.0 | 48.4 | 931 | 0.040 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1166 | -0.089 % |

**Regime**: false changes 58 of 644 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 101 | 18.0 | 25.1 | 60 | -0.234 % |
| rising agitated | 13.3 % | 90 | 28.0 | 37.8 | 24 | -0.313 % |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 2008 | -0.197 % |
| choppy agitated | 5.6 % | 80 | 18.0 | 17.9 | 850 | 0.047 % |
| falling calm | 22.7 % | 134 | 29.5 | 43.5 | 55 | 0.003 % |
| falling agitated | 10.7 % | 85 | 29.0 | 32.4 | 57 | 0.085 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 1166 | -0.089 % |
