# Backtest of 107-01.e1.e1_calm-rise-near-recent-high_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-01.e1.e1_calm-rise-near-recent-high_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | 0.02042 | 13.29 |
| w2 | 16 | 0.206835 | 62.945 |
| w3 | 33 | -0.017528 | 97.756 |
| w4 | 3 | -0.004311 | -36.969 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.016283 | -1.377 |
| w11 | 4 | 0.12229 | 49.114 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.106305 | -6.608 |
| w14 | 21 | 0.044957 | 27.524 |
| w15 | 33 | 0.032112 | 164.389 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.189341 | -22.342 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.178834 | 3.03 |
| w23 | 38 | 0.054472 | -14.302 |
| w24 | 12 | -0.00342 | 22.686 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.096292 | 3.218 |
| w28 | 12 | -0.177874 | -13.973 |
| w29 | 24 | 0.001996 | -0.157 |
| w30 | 14 | 0.052862 | -10.213 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.123908 | -2.625 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.173137 | 33.906 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.136768 | -4.856 |
| w30 | 8 | -0.062404 | -15.613 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.016596 | 6.908 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | 0.077187 | 34.701 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.113376 | -6.832 |
| w19 | 0 | -0.118165 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.154706 | -0.46 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.121876 | 202.519 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.177222 | 46.533 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.045893 | 0.299 |
| w23 | 1 | -0.03515 | -1.077 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.143289 | -5.066 |
| w30 | 7 | -0.095138 | -12.694 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.089404 | 1.346 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.123768 | 9.499 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.054899 | -3.861 |
| w18 | 3 | -0.133789 | -6.638 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.091552 | -1.851 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.031336 | 9.458 |
| w25 | 1 | -0.122223 | -1.902 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.036666 | -0.258 |
| w30 | 12 | 0.076596 | -2.231 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.049422 | 0.0 |
| w2 | 0 | 0.063264 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | -0.014732 | 11.329 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.143335 | -2.658 |
| w14 | 6 | 0.011607 | -7.12 |
| w15 | 1 | -0.265868 | -4.413 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.149944 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.024686 | 0.09 |
| w22 | 21 | -0.010327 | 3.321 |
| w23 | 5 | -0.114468 | -25.876 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -0.817 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.121976 | -2.925 |
| w30 | 17 | -0.145949 | -32.775 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.191019 | -4.257 |
| w25 | 2 | 0.163224 | 12.991 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.049758 | 0.0 |
| w30 | 7 | -0.131132 | -19.094 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.030258 | -9.023 |
| w24 | 2 | -0.021816 | 0.301 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.219349 | -4.763 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.092096 | -0.774 |
| w11 | 16 | 0.05432 | 5.192 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.002098 | 4.551 |
| w14 | 6 | -0.137771 | -16.566 |
| w15 | 1 | -0.320503 | -4.826 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.112444 | -25.679 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.073004 | 0.718 |
| w25 | 3 | -0.095249 | 3.467 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.027112 | -3.858 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.149781 | 9.33 |
| w30 | 17 | -0.138224 | -11.843 |
| w31 | 1 | -0.133252 | -3.557 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.05301 | -8.737 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.099183 | -13.409 |
| w15 | 15 | 0.181262 | 201.407 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.015227 | 0.346 |
| w18 | 8 | -0.196189 | -14.49 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.085647 | 0.0 |
| w22 | 0 | -0.160033 | 0.0 |
| w23 | 0 | 0.033515 | 0.0 |
| w24 | 10 | -0.044412 | -3.521 |
| w25 | 1 | -0.118207 | -3.665 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.161059 | -3.803 |
| w30 | 17 | -0.052612 | -19.159 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 10 | 0.255316 | 190.831 |
| w5 | 0 | None | 0.0 |
| w6 | 14 | 0.190749 | 138.848 |
| w7 | 7 | 0.16283 | 17.724 |
| w8 | 2 | -0.058331 | -1.719 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.074523 | -1.225 |
| w11 | 24 | 0.109324 | 46.665 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.143297 | -8.694 |
| w14 | 15 | 0.147518 | 76.138 |
| w15 | 6 | -0.032263 | -15.047 |
| w16 | 4 | 0.400876 | 34.81 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.001056 | 10.909 |
| w19 | 1 | -0.097025 | -4.073 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.140531 | 11.88 |
| w23 | 29 | -0.112643 | -20.2 |
| w24 | 12 | -0.003169 | 9.352 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.053791 | -10.471 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29463 coin-days, 3204 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 433 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 200 | 35.0 | 47.5 | 3058 | 0.251 % |
| choppy | 22.0 % | 258 | 21.0 | 25.1 | 146 | 0.080 % |
| falling | 45.8 % | 217 | 60.0 | 62.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 432 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 231 | 59.0 | 60.3 | 2947 | 0.212 % |
| agitated | 34.4 % | 191 | 45.0 | 53.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 257 | 0.600 % |

**Regime**: false changes 71 of 766 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 115 | 18.0 | 27.6 | 2843 | 0.217 % |
| rising agitated | 15.7 % | 120 | 28.0 | 38.6 | 0 | - |
| choppy calm | 10.7 % | 150 | 19.0 | 21.0 | 104 | 0.073 % |
| choppy agitated | 6.9 % | 98 | 19.0 | 20.7 | 0 | - |
| falling calm | 25.8 % | 171 | 29.0 | 44.5 | 0 | - |
| falling agitated | 11.8 % | 102 | 32.0 | 34.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 257 | 0.600 % |
