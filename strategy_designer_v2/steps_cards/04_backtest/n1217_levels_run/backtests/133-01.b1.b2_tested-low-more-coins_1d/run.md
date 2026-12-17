# Backtest of 133-01.b1.b2_tested-low-more-coins_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-01.b1.b2_tested-low-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.060612 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 14 | -0.241155 | -52.204 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.16535 | 20.106 |
| w9 | 6 | 0.025328 | 18.016 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.147832 | 30.513 |
| w13 | 3 | -0.051916 | -18.134 |
| w14 | 7 | -0.04607 | -3.843 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.053338 | -11.6 |
| w19 | 9 | 0.095116 | 6.771 |
| w20 | 3 | -0.003981 | 0.109 |
| w21 | 13 | 0.003656 | 5.735 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.080846 | -13.714 |
| w25 | 7 | -0.034238 | -4.064 |
| w26 | 1 | 0.290984 | 17.251 |
| w27 | 7 | 0.023813 | -18.93 |
| w28 | 1 | 0.283519 | 9.793 |
| w29 | 8 | -0.19674 | -32.125 |
| w30 | 4 | -0.01663 | 8.157 |
| w31 | 18 | 0.0371 | -1.827 |
| w32 | 7 | 0.000933 | -10.237 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.134309 | 19.135 |
| w20 | 2 | 0.034749 | -0.129 |
| w21 | 9 | -0.113048 | -42.707 |
| w22 | 6 | -0.09379 | -18.289 |
| w23 | 1 | 0.128334 | 11.345 |
| w24 | 11 | 0.079527 | -18.242 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.116794 | 4.319 |
| w27 | 10 | 0.022867 | -26.092 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.0049 | -19.69 |
| w30 | 1 | 0.117534 | 9.8 |
| w31 | 9 | -0.13463 | -10.941 |
| w32 | 2 | 0.003186 | 0.648 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.023539 | 2.955 |
| w9 | 8 | 0.064686 | 25.721 |
| w10 | 3 | -0.053461 | -12.137 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | -0.015148 | -3.371 |
| w13 | 3 | -0.166445 | -30.775 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.021432 | 7.795 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | 0.035649 | -5.995 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.184267 | -15.152 |
| w25 | 1 | 0.028514 | 5.669 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.048936 | -5.727 |
| w32 | 5 | 0.017441 | -5.829 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.125383 | 0.474 |
| w21 | 4 | -0.003991 | -10.169 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.040354 | -3.404 |
| w27 | 13 | 0.032596 | 2.118 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.116988 | 9.098 |
| w31 | 10 | 0.074639 | 13.973 |
| w32 | 10 | 0.086353 | 23.362 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | 0.046379 | 9.62 |
| w19 | 3 | 0.013797 | 21.608 |
| w20 | 2 | 0.0232 | -3.112 |
| w21 | 10 | 0.036045 | 26.211 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.051647 | 5.736 |
| w24 | 10 | 0.018176 | -48.036 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.094921 | 20.558 |
| w27 | 16 | -0.039382 | -44.818 |
| w28 | 3 | -0.040573 | -0.273 |
| w29 | 17 | 0.067681 | 19.28 |
| w30 | 11 | 0.070467 | 22.548 |
| w31 | 14 | -0.021254 | 7.464 |
| w32 | 20 | -0.003983 | -30.766 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.001296 | -8.6 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.099064 | 16.82 |
| w19 | 6 | 0.030406 | -17.906 |
| w20 | 3 | 0.065095 | 23.523 |
| w21 | 8 | -0.005644 | -33.62 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | 0.004929 | -11.467 |
| w24 | 9 | 0.053851 | 8.203 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.038828 | -2.231 |
| w27 | 6 | 0.074011 | -16.862 |
| w28 | 2 | 0.00974 | 5.523 |
| w29 | 8 | -0.040776 | -14.322 |
| w30 | 1 | 0.059525 | 1.436 |
| w31 | 11 | -0.016843 | -10.535 |
| w32 | 13 | 0.05458 | -16.299 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 3 | -0.014275 | 16.181 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.060646 | -3.872 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | 0.127597 | 8.743 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.040221 | 11.928 |
| w22 | 2 | -0.02418 | -4.986 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.086188 | 9.111 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.005797 | 0.575 |
| w27 | 4 | -0.105313 | -34.665 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.008896 | 13.668 |
| w32 | 11 | 0.057392 | -43.364 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 1 | -0.003958 | 3.989 |
| w9 | 5 | -0.001998 | -10.497 |
| w10 | 10 | 0.097455 | 4.673 |
| w11 | 6 | 0.02372 | 7.721 |
| w12 | 6 | 0.027546 | -12.999 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | -0.001017 | -6.366 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.039398 | 1.617 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | 0.047785 | 57.625 |
| w21 | 0 | -0.106144 | 0.0 |
| w22 | 6 | -0.028456 | -0.423 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.064304 | 12.36 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.050576 | -2.022 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.039673 | -0.762 |
| w32 | 27 | 0.023135 | -45.504 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.030635 | -8.092 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.096854 | 8.939 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | -0.015806 | 28.5 |
| w24 | 1 | 0.087821 | 8.337 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.094033 | 15.772 |
| w27 | 1 | 0.038969 | 0.652 |
| w28 | 6 | -0.166824 | -8.613 |
| w29 | 12 | -0.033305 | -27.565 |
| w30 | 1 | 0.500668 | 17.694 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.07059 | 13.446 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.059852 | -2.909 |
| w19 | 3 | 0.06213 | -0.186 |
| w20 | 2 | 0.054006 | -1.871 |
| w21 | 2 | 0.0428 | 10.198 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.009752 | 3.485 |
| w24 | 6 | 0.085216 | 15.782 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.070945 | 9.128 |
| w27 | 4 | 0.101398 | -6.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.185586 | -1.804 |
| w30 | 5 | -0.103376 | -15.682 |
| w31 | 7 | -0.030716 | 19.032 |
| w32 | 11 | -0.009197 | -13.351 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.01236 | 8.121 |
| w24 | 14 | -0.02782 | -41.702 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.040544 | 1.704 |
| w27 | 4 | -0.283911 | -27.131 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.094783 | 6.974 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.014313 | -33.623 |
| w32 | 2 | 0.043284 | 5.13 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | 0.097761 | 44.323 |
| w24 | 4 | 0.035961 | -26.618 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.115379 | 2.067 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.081875 | 3.223 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.052242 | -4.141 |
| w32 | 32 | -0.077026 | -39.894 |


## The regime (common/regime.md, A regime's measures)

29213 coin-days, 2505 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 442 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 190 | 35.0 | 46.0 | 0 | - |
| choppy | 23.4 % | 267 | 22.0 | 25.7 | 15 | -1.371 % |
| falling | 46.7 % | 225 | 61.0 | 60.6 | 2490 | -0.100 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 215 | 63.0 | 60.9 | 1696 | -0.151 % |
| agitated | 30.4 % | 172 | 41.5 | 51.6 | 383 | -0.130 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 426 | 0.084 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.0 % | 99 | 16.0 | 23.5 | 0 | - |
| rising agitated | 13.7 % | 104 | 28.0 | 38.4 | 0 | - |
| choppy calm | 11.0 % | 146 | 19.0 | 21.9 | 12 | -0.593 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 2 | -2.016 % |
| falling calm | 25.9 % | 170 | 31.0 | 44.5 | 1684 | -0.147 % |
| falling agitated | 10.7 % | 91 | 33.0 | 34.2 | 381 | -0.120 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 426 | 0.084 % |
