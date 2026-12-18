# Backtest of 135-02.b2_choppy-agitated-two-day-reversal_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/135-02.b2_choppy-agitated-two-day-reversal_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.052535 | 13.37 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.113965 | -3.32 |
| w16 | 10 | -0.095306 | -28.378 |
| w17 | 5 | 0.106219 | -0.81 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.023512 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.030183 | 4.282 |
| w25 | 7 | -0.099006 | -4.223 |
| w26 | 3 | 0.001525 | 2.37 |
| w27 | 19 | 0.019882 | 19.898 |
| w28 | 11 | 0.10433 | 8.02 |
| w29 | 5 | -0.039243 | 2.732 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | 0.065227 | -5.095 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.037174 | 0.748 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.02974 | 10.502 |
| w26 | 12 | -0.014636 | 6.35 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.081982 | -4.658 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.056249 | -0.431 |
| w14 | 7 | 0.111997 | 6.485 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 25 | 0.189312 | 3.131 |
| w18 | 2 | -0.004218 | 15.387 |
| w19 | 2 | 0.004387 | 0.309 |
| w20 | 8 | -0.15467 | -15.432 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.236251 | -0.235 |
| w26 | 8 | 0.119874 | -19.157 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.011197 | -1.894 |
| w30 | 7 | 0.023796 | -17.679 |
| w31 | 14 | 0.185744 | 18.621 |
| w32 | 13 | 0.014541 | -46.706 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.072937 | -20.366 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.16986 | -8.236 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.113637 | -20.773 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.059641 | -15.305 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.048867 | 3.717 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.042184 | 5.189 |
| w22 | 9 | -0.024103 | -18.586 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.010415 | 33.566 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.186703 | 3.146 |
| w23 | 2 | -0.055534 | -9.952 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.037878 | 2.22 |
| w26 | 5 | 0.048358 | 3.991 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.073943 | -15.767 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.033676 | 11.88 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.022 |
| w26 | 9 | 0.03589 | -20.954 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.012156 | -3.797 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.00312 | -2.411 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.004607 | 7.173 |
| w26 | 7 | 0.144501 | 1.935 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.045533 | -9.741 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.070871 | 2.857 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.093439 | -6.726 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.033932 | -0.654 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.018463 | 7.948 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 20 | -0.033853 | 67.926 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.081783 | -12.678 |
| w11 | 2 | 0.034616 | -8.591 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | -0.002008 | 45.839 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.075032 | 0.279 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.168183 | -19.955 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.051258 | -9.954 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.077574 | -6.773 |
| w29 | 3 | 0.112084 | 11.221 |
| w30 | 5 | -0.002732 | 0.575 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 5 | 0.069961 | 9.2 |
| w15 | 9 | -0.064218 | 17.475 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.036006 | -39.988 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.021207 | 3.218 |
| w26 | 7 | 0.045484 | 7.5 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.053033 | 15.617 |
| w29 | 5 | 0.049708 | 21.276 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24476 coin-days, 2068 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 367 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 164 | 34.5 | 44.6 | 118 | -0.595 % |
| choppy | 23.6 % | 222 | 22.0 | 26.0 | 1753 | 0.041 % |
| falling | 46.5 % | 182 | 63.5 | 62.6 | 197 | 0.051 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 345 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.3 % | 195 | 66.0 | 63.1 | 0 | - |
| agitated | 32.2 % | 152 | 41.0 | 51.8 | 1932 | 0.012 % |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 136 | -0.083 % |

**Regime**: false changes 59 of 642 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.3 % | 90 | 19.0 | 25.4 | 0 | - |
| rising agitated | 15.4 % | 98 | 29.0 | 38.4 | 112 | -0.350 % |
| choppy calm | 12.1 % | 141 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 6.9 % | 86 | 19.0 | 19.6 | 1631 | 0.026 % |
| falling calm | 28.8 % | 154 | 31.5 | 45.8 | 0 | - |
| falling agitated | 9.9 % | 75 | 32.0 | 32.4 | 189 | 0.104 % |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 136 | -0.083 % |
