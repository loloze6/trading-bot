# Backtest of 103-03.b2_stretch-age-ten-day-rebound_1d

- Plan: `../../../../03_test_plan/night20261210_c2b_run/plans/103-03.b2_stretch-age-ten-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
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

- XMRUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.05405 | 16.794 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.123379 | 20.042 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.025659 | -0.66 |
| w26 | 1 | 0.06528 | 23.451 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.093493 | 27.067 |
| w32 | 8 | 0.018163 | 14.788 |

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

- LDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.05051 | -10.184 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.041849 | 0.234 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.051374 | -13.52 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.060953 | -27.476 |
| w31 | 11 | 0.034971 | -6.223 |
| w32 | 1 | 0.151933 | 15.776 |

- ATOMUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.007404 | -28.822 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.054806 | -5.399 |
| w29 | 1 | 0.04717 | 7.029 |
| w30 | 8 | 0.0009 | -13.622 |
| w31 | 3 | 0.203225 | 20.949 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.013437 | 8.126 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.111501 | 9.318 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.196511 | 32.619 |
| w21 | 10 | -0.041062 | -14.64 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.015439 | -3.519 |
| w27 | 2 | -0.083001 | 1.624 |
| w28 | 8 | 0.05752 | -6.227 |
| w29 | 1 | 0.047233 | 40.07 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.098132 | 8.526 |
| w32 | 2 | 0.025636 | 2.469 |

- AVAXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1185 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.017042 | -1.824 |
| w30 | 9 | -0.023016 | -17.692 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

17049 coin-days, 2056 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 29 of 240 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 109 | 38.0 | 50.0 | 0 | - |
| choppy | 21.8 % | 144 | 22.5 | 25.9 | 16 | 0.047 % |
| falling | 46.2 % | 127 | 64.0 | 62.0 | 2040 | 0.088 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 17 of 228 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 125 | 70.0 | 65.4 | 0 | - |
| agitated | 34.4 % | 110 | 45.5 | 53.2 | 2003 | 0.073 % |
| unknown | 17.7 % | 133 | 19.0 | 22.7 | 53 | 0.621 % |

**Regime**: false changes 39 of 421 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.6 % | 62 | 18.5 | 29.2 | 0 | - |
| rising agitated | 15.6 % | 69 | 30.0 | 38.6 | 0 | - |
| choppy calm | 11.0 % | 83 | 19.0 | 22.6 | 0 | - |
| choppy agitated | 6.8 % | 58 | 19.0 | 20.1 | 16 | 0.047 % |
| falling calm | 26.3 % | 94 | 33.0 | 47.8 | 0 | - |
| falling agitated | 11.9 % | 62 | 31.5 | 32.8 | 1987 | 0.073 % |
| unknown | 17.7 % | 133 | 19.0 | 22.7 | 53 | 0.621 % |
