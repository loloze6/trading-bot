# Backtest of 114-01_young-fall-keeps-falling_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/114-01_young-fall-keeps-falling_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.11715 | -4.919 |
| w8 | 2 | 0.093243 | 4.003 |
| w9 | 0 | -0.012393 | 0.0 |
| w10 | 2 | 0.057754 | 7.909 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.108784 | -3.635 |
| w13 | 2 | -0.120239 | -11.824 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.076153 | -3.952 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.05138 | 1.502 |
| w20 | 2 | 0.11456 | -4.9 |
| w21 | 1 | None | -5.818 |
| w22 | 3 | 0.125421 | 16.214 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.053472 | -3.41 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.03154 | -1.023 |
| w28 | 2 | -0.145421 | -2.865 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.126076 | -1.033 |
| w31 | 3 | 0.076734 | -2.49 |
| w32 | 2 | -0.179578 | -3.54 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | 0.102782 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.017933 | 2.138 |
| w27 | 3 | 0.030498 | 10.021 |
| w28 | 3 | 0.051181 | 3.382 |
| w29 | 2 | 0.04857 | 2.048 |
| w30 | 3 | 0.041645 | 5.455 |
| w31 | 2 | 0.025907 | -5.384 |
| w32 | 2 | None | -7.677 |

- ZECUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.056916 | -3.869 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.125257 | 1.832 |
| w18 | 2 | -0.036286 | -3.646 |
| w19 | 5 | 0.158561 | 5.847 |
| w20 | 4 | 0.083695 | 0.241 |
| w21 | 1 | None | -7.943 |
| w22 | 1 | None | 0.242 |
| w23 | 1 | 0.046503 | -8.027 |
| w24 | 1 | 0.076402 | 4.455 |
| w25 | 2 | -0.05101 | -2.358 |
| w26 | 3 | -0.156284 | -17.414 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.08843 | 3.114 |
| w29 | 2 | 0.092974 | 3.026 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.087897 | -2.734 |
| w32 | 0 | None | 0.0 |

- INJUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.049528 | 5.344 |
| w28 | 3 | 0.050683 | 5.031 |
| w29 | 3 | 0.031163 | 1.58 |
| w30 | 3 | 0.031391 | 4.941 |
| w31 | 2 | 0.011627 | -3.017 |
| w32 | 2 | 0.124383 | 12.898 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.047408 | 4.774 |
| w27 | 1 | 0.04777 | 2.06 |
| w28 | 3 | 0.061832 | 5.361 |
| w29 | 2 | -0.013855 | -0.915 |
| w30 | 5 | 0.113427 | 8.697 |
| w31 | 3 | 0.004715 | -4.995 |
| w32 | 3 | None | -8.206 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.066862 | -3.135 |
| w23 | 2 | -0.057712 | -1.98 |
| w24 | 2 | 0.07941 | -2.767 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.146726 | -4.84 |
| w27 | 2 | 0.062623 | -1.702 |
| w28 | 2 | -0.048505 | 0.88 |
| w29 | 1 | 0.067549 | 3.062 |
| w30 | 3 | 0.024195 | 2.44 |
| w31 | 2 | -0.018319 | -2.94 |
| w32 | 2 | 0.084961 | 0.257 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.116512 | -1.624 |
| w19 | 3 | 0.003775 | 1.946 |
| w20 | 2 | 0.064233 | -6.312 |
| w21 | 1 | None | -11.684 |
| w22 | 3 | 0.124975 | 9.008 |
| w23 | 3 | -0.123923 | -2.699 |
| w24 | 1 | 0.149005 | -3.691 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.026097 | -2.16 |
| w27 | 1 | -0.114923 | 5.513 |
| w28 | 1 | -0.037078 | -0.788 |
| w29 | 4 | -0.004653 | -1.32 |
| w30 | 3 | 0.052033 | 4.992 |
| w31 | 2 | -0.105203 | -6.757 |
| w32 | 1 | 0.102455 | -2.595 |

- BCHUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.026816 | -2.218 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.007133 | -1.724 |
| w18 | 4 | -0.154327 | -5.636 |
| w19 | 2 | 0.114513 | -2.546 |
| w20 | 1 | None | -14.37 |
| w21 | 1 | None | -3.227 |
| w22 | 2 | 0.196685 | 7.954 |
| w23 | 1 | -0.011848 | -7.025 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.045332 | 1.195 |
| w27 | 3 | 0.034425 | -0.712 |
| w28 | 4 | -0.123142 | -2.639 |
| w29 | 0 | 0.206315 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.007221 | 0.201 |
| w32 | 3 | -0.030367 | -9.495 |

- LTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.098256 | -2.044 |
| w8 | 2 | -0.023137 | 6.799 |
| w9 | 0 | 0.019067 | 0.0 |
| w10 | 1 | 0.034632 | 2.711 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.01926 | 5.155 |
| w13 | 1 | 0.019932 | -2.152 |
| w14 | 4 | 0.086952 | 4.32 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.040201 | -2.37 |
| w18 | 3 | -0.02387 | -2.021 |
| w19 | 4 | 0.025552 | 0.113 |
| w20 | 1 | -0.032553 | -12.5 |
| w21 | 1 | 0.013392 | 4.453 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.018405 | 0.738 |
| w24 | 3 | 0.043604 | -1.563 |
| w25 | 1 | 0.014954 | -0.455 |
| w26 | 4 | 0.047509 | 1.808 |
| w27 | 1 | -0.023469 | 5.087 |
| w28 | 2 | 0.035857 | 0.975 |
| w29 | 2 | 0.090809 | -0.204 |
| w30 | 2 | -0.004818 | 0.632 |
| w31 | 3 | 0.067913 | -7.321 |
| w32 | 1 | 0.107303 | -2.244 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.10374 | -2.037 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.049255 | -1.776 |
| w18 | 3 | -0.158178 | -5.4 |
| w19 | 2 | -0.056956 | -2.162 |
| w20 | 5 | -0.087922 | -4.877 |
| w21 | 1 | 0.003185 | -1.182 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.296322 | -7.51 |
| w24 | 3 | 0.006538 | -1.069 |
| w25 | 7 | -0.048861 | -0.787 |
| w26 | 1 | 0.06528 | 5.863 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.103825 | -4.106 |
| w32 | 2 | 0.020905 | -1.274 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 3 | 0.039793 | 3.135 |
| w29 | 2 | 0.0512 | 4.673 |
| w30 | 3 | 0.080637 | 3.851 |
| w31 | 2 | 0.072192 | -4.097 |
| w32 | 1 | None | -7.23 |

- TRXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1065 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.028183 | 1.551 |
| w31 | 3 | -0.140704 | -8.355 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21791 coin-days, 8527 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 51 of 330 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 156 | 36.0 | 49.4 | 0 | - |
| choppy | 23.2 % | 200 | 21.5 | 25.2 | 268 | 0.083 % |
| falling | 41.4 % | 153 | 49.0 | 59.0 | 8259 | -0.015 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 316 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 160 | 64.0 | 61.1 | 4597 | -0.013 % |
| agitated | 36.8 % | 147 | 45.0 | 54.5 | 2450 | 0.001 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1480 | -0.031 % |

**Regime**: false changes 56 of 577 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.6 % | 88 | 19.5 | 28.7 | 0 | - |
| rising agitated | 17.7 % | 95 | 30.0 | 40.7 | 0 | - |
| choppy calm | 10.8 % | 108 | 19.0 | 21.9 | 157 | 0.101 % |
| choppy agitated | 7.7 % | 86 | 19.0 | 19.5 | 93 | 0.077 % |
| falling calm | 22.5 % | 111 | 28.0 | 44.1 | 4440 | -0.017 % |
| falling agitated | 11.3 % | 80 | 29.0 | 30.9 | 2357 | -0.002 % |
| unknown | 18.4 % | 188 | 19.0 | 21.3 | 1480 | -0.031 % |
