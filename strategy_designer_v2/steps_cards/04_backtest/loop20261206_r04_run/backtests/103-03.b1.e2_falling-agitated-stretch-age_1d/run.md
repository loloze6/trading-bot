# Backtest of 103-03.b1.e2_falling-agitated-stretch-age_1d

- Plan: `../../../../03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2_falling-agitated-stretch-age_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.026576 | 12.779 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.029138 | 9.877 |
| w14 | 4 | -0.0473 | 4.084 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.095841 | 34.716 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.118139 | 6.031 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.016499 | -6.684 |
| w24 | 1 | -0.015811 | 1.472 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.054125 | 2.758 |
| w27 | 1 | -0.065898 | -1.195 |
| w28 | 7 | 0.017287 | -0.438 |
| w29 | 2 | 0.110144 | 12.233 |
| w30 | 10 | -0.004779 | -6.669 |
| w31 | 3 | 0.04667 | -2.801 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.017042 | -1.824 |
| w30 | 9 | -0.023016 | -17.692 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.062995 | 24.278 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.112807 | 0.33 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.104866 | 18.299 |
| w26 | 3 | 0.068439 | 26.86 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.098841 | 2.449 |
| w29 | 2 | 0.10523 | 16.771 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.194788 | 33.573 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.05051 | -10.184 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | -0.050676 | -10.457 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.044153 | -22.438 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.143813 | 28.29 |
| w27 | 1 | -0.042957 | 12.134 |
| w28 | 8 | 0.049973 | -2.945 |
| w29 | 5 | -0.073215 | 19.488 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.089576 | -27.667 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.091792 | 8.47 |
| w29 | 1 | -0.052686 | -8.156 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | 0.05034 | 19.822 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.03995 | -3.947 |
| w29 | 2 | 0.16619 | 18.547 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.057512 | 0.37 |
| w32 | 2 | 0.010713 | -0.214 |

- ADAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.153713 | 16.222 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.006168 | -9.107 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.026754 | 2.709 |
| w29 | 3 | 0.137723 | 15.302 |
| w30 | 5 | -0.099319 | -5.502 |
| w31 | 2 | 0.115276 | 8.76 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | 0.114584 | 18.03 |
| w26 | 5 | -0.053681 | -27.447 |
| w27 | 2 | -0.13694 | -1.493 |
| w28 | 2 | 0.139011 | 0.635 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.113162 | 19.354 |
| w8 | 2 | 0.08612 | -6.178 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.043261 | 8.861 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.081707 | 19.847 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.109302 | 27.113 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.11529 | -9.95 |
| w21 | 1 | 0.104597 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.057733 | 10.782 |
| w28 | 11 | 0.200697 | 13.012 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.1202 | 18.907 |
| w32 | 2 | 0.045727 | 6.437 |

- XRPUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1185 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.056162 | 13.413 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.047936 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.052837 | -2.052 |
| w32 | 2 | 0.035669 | 12.097 |


## The regime (common/regime.md, A regime's measures)

18752 coin-days, 1907 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 46 of 289 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.0 % | 131 | 35.0 | 43.0 | 0 | - |
| choppy | 23.2 % | 174 | 22.0 | 25.0 | 19 | -0.163 % |
| falling | 46.8 % | 138 | 61.0 | 63.6 | 1888 | 0.204 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 268 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.3 % | 143 | 67.0 | 63.3 | 0 | - |
| agitated | 33.8 % | 118 | 40.5 | 53.8 | 1849 | 0.203 % |
| unknown | 17.9 % | 161 | 19.0 | 20.8 | 58 | 0.110 % |

**Regime**: false changes 52 of 494 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 71 | 19.0 | 26.0 | 0 | - |
| rising agitated | 15.6 % | 76 | 28.0 | 38.4 | 0 | - |
| choppy calm | 10.6 % | 93 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 8.1 % | 73 | 21.0 | 20.9 | 19 | -0.163 % |
| falling calm | 27.9 % | 107 | 32.0 | 48.8 | 0 | - |
| falling agitated | 10.1 % | 67 | 23.0 | 28.4 | 1830 | 0.207 % |
| unknown | 17.9 % | 161 | 19.0 | 20.8 | 58 | 0.110 % |
