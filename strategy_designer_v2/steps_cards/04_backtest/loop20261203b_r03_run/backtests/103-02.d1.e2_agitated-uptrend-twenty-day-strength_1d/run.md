# Backtest of 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d

- Plan: `../../../../03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.058522 | -0.637 |
| w16 | 17 | 0.012721 | 53.758 |
| w17 | 3 | -0.160108 | -4.549 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.043779 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.033093 | 0.0 |
| w26 | 1 | -0.094747 | -1.507 |
| w27 | 7 | -0.161848 | -10.204 |
| w28 | 12 | -0.129294 | -13.186 |
| w29 | 8 | -0.01734 | 2.858 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.060589 | -0.221 |
| w23 | 8 | 0.013514 | 6.977 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.162271 | -5.0 |
| w26 | 5 | -0.077071 | -9.685 |
| w27 | 22 | 0.077344 | 45.509 |
| w28 | 23 | -0.146362 | -2.789 |
| w29 | 3 | 0.049 | 14.637 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.077228 | -4.372 |
| w15 | 11 | -0.100237 | -2.263 |
| w16 | 30 | 0.073688 | 67.762 |
| w17 | 9 | -0.015551 | -11.796 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.150421 | -14.428 |
| w27 | 5 | 0.008509 | 2.914 |
| w28 | 25 | -0.040926 | -0.762 |
| w29 | 6 | -0.067973 | -8.042 |
| w30 | 14 | -0.114836 | 13.911 |
| w31 | 8 | -0.082018 | -1.006 |
| w32 | 2 | -0.028784 | 27.973 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.101708 | -6.547 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.011209 | 5.311 |
| w25 | 14 | 0.198373 | 62.802 |
| w26 | 11 | 0.004561 | -4.63 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.11603 | -2.819 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.067389 | -6.495 |
| w22 | 3 | 0.032626 | 1.104 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.107178 | 5.724 |
| w26 | 5 | -0.057178 | -8.35 |
| w27 | 5 | -0.04459 | 2.415 |
| w28 | 3 | -0.045663 | -2.542 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.222847 | -19.832 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.00643 | 1.636 |
| w28 | 1 | -0.006469 | -0.107 |
| w29 | 6 | -0.051312 | -3.679 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 20 | 0.118091 | 12.621 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.061384 | -3.662 |
| w28 | 4 | -0.049266 | -3.565 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.026028 | -15.212 |
| w26 | 0 | None | 0.0 |
| w27 | 30 | -0.044103 | 61.683 |
| w28 | 3 | -0.063538 | -4.782 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.21346 | 44.716 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.08917 | -1.58 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.050522 | -0.026 |
| w25 | 26 | 0.106675 | 11.435 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.192807 | -15.139 |
| w28 | 1 | -0.176476 | -1.381 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.123815 | -0.674 |
| w15 | 19 | -0.01166 | 30.037 |
| w16 | 29 | -0.107641 | 23.592 |
| w17 | 14 | 0.008685 | 13.03 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.145144 | 47.185 |
| w26 | 8 | 0.016846 | 0.424 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.136974 | -0.608 |
| w29 | 6 | -0.089815 | -5.17 |
| w30 | 2 | 0.025355 | -2.334 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

19604 coin-days, 2073 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 45 of 301 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 132 | 35.5 | 47.9 | 1991 | 0.187 % |
| choppy | 23.7 % | 183 | 21.0 | 25.4 | 82 | 0.048 % |
| falling | 44.0 % | 147 | 61.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 282 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 147 | 67.0 | 65.0 | 0 | - |
| agitated | 32.8 % | 127 | 41.0 | 50.6 | 1990 | 0.174 % |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 83 | 0.355 % |

**Regime**: false changes 61 of 534 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.2 % | 80 | 22.0 | 30.0 | 0 | - |
| rising agitated | 14.5 % | 75 | 27.0 | 37.9 | 1913 | 0.180 % |
| choppy calm | 12.3 % | 109 | 19.0 | 22.1 | 0 | - |
| choppy agitated | 7.4 % | 73 | 19.0 | 19.8 | 77 | 0.030 % |
| falling calm | 24.2 % | 117 | 30.0 | 40.6 | 0 | - |
| falling agitated | 10.9 % | 72 | 22.5 | 29.7 | 0 | - |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 83 | 0.355 % |
