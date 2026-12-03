# Backtest of 039-01.d1_falling-agitated-forced-selling-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r04_run/plans/039-01.d1_falling-agitated-forced-selling-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | 0.135341 | 11.566 |
| w14 | 16 | 0.028852 | 10.541 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.014224 | 0.747 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.047555 | 7.308 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 32 | 0.030255 | -0.015 |
| w32 | 1 | 0.007528 | 0.153 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.0535 | -8.98 |
| w22 | 6 | -0.024691 | -5.391 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.07237 | -19.951 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.102911 | 6.894 |
| w29 | 14 | -0.107209 | -14.385 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.12788 | 6.436 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.08518 | 12.65 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.033144 | 0.295 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.090701 | 7.431 |
| w26 | 11 | 0.058125 | 7.016 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | -0.013252 | -9.908 |
| w29 | 2 | -0.014331 | -0.533 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.069113 | -7.048 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 11 | 0.044756 | 3.085 |
| w27 | 5 | 0.118429 | 6.729 |
| w28 | 32 | 0.140623 | 11.458 |
| w29 | 12 | -0.101757 | -12.839 |
| w30 | 37 | 0.029809 | -13.54 |
| w31 | 1 | -0.02806 | -1.402 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.072045 | -8.085 |
| w27 | 0 | None | 0.0 |
| w28 | 17 | 0.060495 | -1.649 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.00152 | -1.298 |
| w27 | 7 | -0.00628 | 5.938 |
| w28 | 17 | 0.02974 | -1.14 |
| w29 | 3 | -0.146992 | -8.228 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.067038 | 2.805 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.031272 | 3.593 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 19 | 0.185638 | 21.951 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 28 | 0.049829 | 0.975 |
| w26 | 8 | 0.187874 | 15.778 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | 0.091701 | 13.215 |
| w32 | 15 | 0.03251 | 5.074 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.124293 | 9.192 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.06454 | 15.228 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 40 | 0.006672 | -19.863 |
| w21 | 19 | 0.074175 | 0.819 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.013432 | -1.111 |
| w27 | 13 | -0.053808 | -7.217 |
| w28 | 13 | 0.147795 | 14.059 |
| w29 | 4 | 0.015358 | 0.849 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.018087 | -7.485 |
| w32 | 30 | 0.04518 | -4.953 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.051414 | -6.271 |
| w27 | 0 | None | 0.0 |
| w28 | 30 | 0.051817 | -4.61 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | -0.060588 | -20.538 |
| w31 | 27 | -0.01488 | -9.655 |
| w32 | 1 | 0.059795 | 1.341 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | 0.114257 | 13.01 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.061008 | 2.089 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.019806 | -0.566 |
| w29 | 4 | 0.077189 | 4.54 |
| w30 | 3 | -0.011773 | -1.35 |
| w31 | 2 | -0.019243 | -1.041 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 16 | -0.012834 | 2.839 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.060489 | 4.916 |
| w14 | 17 | 0.040227 | 10.618 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | 0.086864 | 18.217 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 28 | -0.041669 | -13.753 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.030193 | -3.26 |
| w24 | 12 | 0.042614 | 2.928 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.077777 | -5.403 |
| w27 | 11 | -0.090218 | -11.625 |
| w28 | 12 | 0.020441 | -1.576 |
| w29 | 5 | 0.178677 | 12.512 |
| w30 | 16 | 0.022 | -1.843 |
| w31 | 1 | -0.00635 | -0.779 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22645 coin-days, 1099 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 365 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.3 % | 163 | 32.0 | 43.5 | 0 | - |
| choppy | 25.8 % | 221 | 22.0 | 26.4 | 0 | - |
| falling | 42.9 % | 167 | 50.0 | 58.2 | 1099 | 0.082 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 341 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 173 | 64.0 | 60.7 | 0 | - |
| agitated | 35.0 % | 154 | 40.0 | 51.5 | 1099 | 0.082 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |

**Regime**: false changes 63 of 631 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 90 | 18.5 | 24.5 | 0 | - |
| rising agitated | 15.9 % | 100 | 27.0 | 35.9 | 0 | - |
| choppy calm | 12.2 % | 131 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.4 % | 89 | 20.0 | 21.3 | 0 | - |
| falling calm | 24.4 % | 127 | 29.0 | 43.5 | 0 | - |
| falling agitated | 10.7 % | 80 | 31.0 | 30.4 | 1099 | 0.082 % |
| unknown | 18.6 % | 200 | 19.0 | 21.1 | 0 | - |
