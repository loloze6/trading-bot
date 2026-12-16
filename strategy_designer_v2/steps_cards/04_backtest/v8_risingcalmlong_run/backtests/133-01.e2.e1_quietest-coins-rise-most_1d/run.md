# Backtest of 133-01.e2.e1_quietest-coins-rise-most_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-01.e2.e1_quietest-coins-rise-most_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 732 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.034767 | -0.026 |
| w15 | 10 | 0.054546 | 51.04 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.021498 | -0.009 |
| w18 | 6 | -0.195856 | -11.845 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.006446 | 0.0 |
| w22 | 0 | -0.107297 | 0.0 |
| w23 | 0 | 0.179238 | 0.0 |
| w24 | 3 | -0.09957 | -4.115 |
| w25 | 1 | -0.109664 | -10.172 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.089537 | -2.754 |
| w30 | 5 | -0.030453 | -15.05 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | -0.181563 | 0.0 |
| w19 | 3 | -0.068761 | -3.462 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.121681 | -5.902 |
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

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.170275 | -6.923 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.176572 | 49.624 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.11533 | -2.653 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.17039 | -2.08 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.055943 | 56.882 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.238911 | 58.39 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.123395 | -5.739 |
| w23 | 2 | 0.005051 | -4.447 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.03596 | -4.86 |
| w30 | 9 | -0.026467 | -5.146 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.128233 | 10.685 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.09892 | -11.525 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.102874 | -0.022 |
| w25 | 1 | -0.134556 | -1.612 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.008544 | -9.161 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 7 | 0.09537 | 46.219 |
| w7 | 4 | 0.221086 | 8.823 |
| w8 | 2 | -0.0628 | -5.995 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.062921 | -4.671 |
| w11 | 16 | 0.046113 | 40.292 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.13995 | 59.768 |
| w15 | 2 | 0.001243 | 1.311 |
| w16 | 2 | 0.322292 | 15.391 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.04303 | 5.199 |
| w19 | 4 | -0.100428 | -34.189 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.057164 | 11.824 |
| w23 | 20 | -0.016237 | -16.874 |
| w24 | 0 | 0.161855 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.035853 | -2.261 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.040347 | 14.052 |
| w2 | 9 | 0.057286 | 31.852 |
| w3 | 13 | 0.081727 | 90.289 |
| w4 | 2 | 0.181815 | -1.709 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.060799 | -1.411 |
| w11 | 3 | 0.154593 | 34.816 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.067425 | -10.728 |
| w14 | 9 | 0.069132 | 34.568 |
| w15 | 16 | -0.08537 | 58.722 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.141074 | -22.348 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.101545 | 22.563 |
| w23 | 25 | -0.122535 | -26.173 |
| w24 | 2 | -0.027099 | 9.364 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.144373 | -5.092 |
| w28 | 6 | -0.025504 | -22.001 |
| w29 | 13 | 0.02155 | 14.126 |
| w30 | 10 | 0.069621 | 4.901 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.010224 | -2.073 |
| w14 | 2 | -0.084839 | -5.106 |
| w15 | 1 | -0.358136 | -16.61 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.156165 | -12.271 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.088949 | 13.945 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.012071 | -6.502 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.010346 | 12.655 |
| w30 | 12 | -0.076111 | -9.679 |
| w31 | 2 | -0.139309 | -6.752 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.073003 | -11.912 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.03082 | -7.572 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 732 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | 0.027801 | 118.688 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.20242 | -3.975 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.048977 | -8.804 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.186589 | 1.392 |


## The regime (common/regime.md, A regime's measures)

24103 coin-days, 2983 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 367 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.6 % | 168 | 34.0 | 46.8 | 2539 | 0.166 % |
| choppy | 22.9 % | 223 | 21.0 | 24.8 | 444 | 0.029 % |
| falling | 44.5 % | 174 | 62.0 | 61.6 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 358 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.2 % | 179 | 61.0 | 62.2 | 2678 | 0.145 % |
| agitated | 34.8 % | 164 | 42.0 | 51.1 | 0 | - |
| unknown | 19.1 % | 213 | 19.0 | 21.6 | 305 | 0.158 % |

**Regime**: false changes 64 of 642 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 95 | 22.0 | 30.3 | 2326 | 0.180 % |
| rising agitated | 15.0 % | 98 | 27.5 | 36.8 | 0 | - |
| choppy calm | 11.0 % | 123 | 19.0 | 21.5 | 352 | -0.088 % |
| choppy agitated | 7.3 % | 90 | 19.0 | 19.5 | 0 | - |
| falling calm | 23.2 % | 129 | 28.0 | 43.4 | 0 | - |
| falling agitated | 12.5 % | 92 | 31.0 | 32.7 | 0 | - |
| unknown | 19.1 % | 213 | 19.0 | 21.6 | 305 | 0.158 % |
