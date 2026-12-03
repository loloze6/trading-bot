# Backtest of 098-02_close-stretch-above-low-fade_1d

- Plan: `../../../../03_test_plan/night20261203_r02_run/plans/098-02_close-stretch-above-low-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.014313 | -3.152 |
| w11 | 0 | None | 0.0 |
| w12 | 20 | 0.084007 | 11.187 |
| w13 | 28 | 0.216797 | 41.834 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 49 | -0.169524 | -23.877 |
| w19 | 10 | 0.003978 | 1.908 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.052017 | -22.28 |
| w23 | 12 | 0.051865 | 4.128 |
| w24 | 29 | -0.081213 | -27.837 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | 0.161778 | 17.578 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.415209 | -23.857 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | -0.084192 | -18.511 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.319935 | -40.147 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | 0.024137 | 2.417 |
| w31 | 31 | 0.182412 | 13.393 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 19 | 0.057675 | 10.547 |
| w13 | 27 | -0.014087 | -14.493 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 55 | 0.059747 | 10.523 |
| w19 | 24 | 0.127329 | 14.48 |
| w20 | 2 | -0.164239 | -2.697 |
| w21 | 18 | 0.014349 | -0.227 |
| w22 | 50 | -0.137817 | -27.891 |
| w23 | 75 | 0.008654 | -7.647 |
| w24 | 31 | -0.004486 | -14.247 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 48 | -0.048251 | -28.126 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.331246 | 32.281 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.002109 | -8.378 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | 0.018071 | -5.913 |
| w30 | 13 | 0.01782 | 7.562 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.042789 | -14.75 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.01033 | -18.224 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.118888 | -30.866 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.094846 | 7.089 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.620212 | -48.104 |
| w22 | 35 | 0.045361 | -2.672 |
| w23 | 35 | 0.148265 | 17.282 |
| w24 | 25 | 0.051787 | -4.641 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.141704 | -20.807 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | 0.114138 | 10.66 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.069642 | 7.835 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.106431 | 22.809 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 61 | 0.085636 | -6.354 |
| w23 | 32 | 0.086969 | 9.938 |
| w24 | 16 | -0.070401 | -33.74 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.37 | -38.029 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.006028 | -10.048 |
| w30 | 15 | -0.043505 | -0.438 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.198794 | 0.0 |
| w4 | 4 | 0.104285 | 12.046 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 10 | 0.079032 | 11.015 |
| w8 | 21 | -0.008068 | 3.898 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 20 | -0.00414 | -4.85 |
| w14 | 16 | -0.038315 | -9.763 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 55 | -0.069084 | -15.552 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | -0.102078 | -13.003 |
| w22 | 17 | -0.174758 | -23.333 |
| w23 | 35 | -0.215089 | -32.223 |
| w24 | 22 | 0.096412 | 4.623 |
| w25 | 42 | -0.100456 | -35.533 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.037418 | -23.866 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.082291 | -16.977 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.09007 | 8.321 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.085732 | -29.529 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.081457 | -19.038 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | -0.022114 | 3.604 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.313736 | 34.763 |
| w22 | 11 | 0.100133 | 4.283 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.012359 | -21.547 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.062811 | -19.81 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | 0.041707 | -1.114 |
| w30 | 30 | 0.070608 | 18.595 |
| w31 | 0 | None | 0.0 |
| w32 | 32 | 0.080717 | 12.841 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 15 | 0.093134 | 6.291 |
| w24 | 15 | -0.009557 | -14.402 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.013283 | -6.933 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.1907 | 16.112 |
| w30 | 35 | -0.006622 | 4.113 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 60 | -0.004876 | 3.824 |
| w20 | 0 | None | 0.0 |
| w21 | 48 | 0.056926 | 5.246 |
| w22 | 57 | -0.029137 | -25.233 |
| w23 | 11 | 0.003007 | 2.975 |
| w24 | 13 | 0.025441 | -6.579 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | 0.12344 | 11.546 |
| w30 | 30 | -0.004374 | 8.464 |
| w31 | 0 | None | 0.0 |
| w32 | 26 | 0.139829 | 13.956 |


## The regime (common/regime.md, A regime's measures)

21913 coin-days, 2451 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 40 of 306 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 134 | 38.5 | 52.7 | 0 | - |
| choppy | 21.9 % | 188 | 22.0 | 25.5 | 2451 | -0.161 % |
| falling | 45.8 % | 164 | 62.5 | 61.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 301 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 166 | 69.5 | 64.6 | 2451 | -0.161 % |
| agitated | 33.4 % | 140 | 40.5 | 52.3 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 0 | - |

**Regime**: false changes 52 of 555 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 78 | 20.5 | 30.3 | 0 | - |
| rising agitated | 16.5 % | 83 | 27.0 | 43.5 | 0 | - |
| choppy calm | 11.5 % | 114 | 19.0 | 22.2 | 2451 | -0.161 % |
| choppy agitated | 6.5 % | 72 | 19.0 | 19.7 | 0 | - |
| falling calm | 26.6 % | 136 | 31.5 | 42.9 | 0 | - |
| falling agitated | 10.4 % | 77 | 29.0 | 29.7 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 0 | - |
