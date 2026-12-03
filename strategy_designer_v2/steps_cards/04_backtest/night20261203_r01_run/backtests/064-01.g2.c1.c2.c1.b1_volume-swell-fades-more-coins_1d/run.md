# Backtest of 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.034807 | 2.707 |
| w16 | 6 | -0.058109 | -1.432 |
| w17 | 3 | -0.089167 | 0.5 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.015121 | -0.004 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.086681 | 0.0 |
| w26 | 1 | -0.047819 | 0.057 |
| w27 | 5 | -0.065129 | -2.508 |
| w28 | 4 | -0.008388 | 0.627 |
| w29 | 0 | 0.128362 | 0.0 |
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
| w14 | 0 | 0.027859 | 0.0 |
| w15 | 4 | -0.00415 | -2.189 |
| w16 | 6 | -0.134407 | -3.964 |
| w17 | 5 | -0.015769 | 0.922 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.062471 | 0.344 |
| w26 | 4 | 0.087327 | 2.491 |
| w27 | 1 | -0.045917 | -0.204 |
| w28 | 1 | 0.028759 | -1.842 |
| w29 | 2 | 0.06445 | -2.544 |
| w30 | 0 | 0.167311 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.148174 | -4.419 |
| w14 | 4 | -0.048086 | 0.205 |
| w15 | 3 | -0.105164 | 1.429 |
| w16 | 7 | 0.085269 | 2.48 |
| w17 | 1 | 0.135593 | 4.606 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.212512 | 3.825 |
| w26 | 4 | -0.203192 | -6.544 |
| w27 | 6 | 0.023027 | 3.997 |
| w28 | 1 | -0.096488 | -1.788 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.15984 | -4.317 |
| w31 | 5 | -0.039029 | -1.178 |
| w32 | 1 | -0.09036 | -1.611 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.005255 | 0.565 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.033605 | -0.303 |
| w28 | 1 | -0.153066 | -3.721 |
| w29 | 1 | 0.02086 | -0.192 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 1 | 0.013205 | 1.864 |
| w25 | 9 | -0.158241 | -7.942 |
| w26 | 3 | 0.174911 | 4.272 |
| w27 | 1 | -0.089748 | -0.698 |
| w28 | 1 | 0.015243 | -0.954 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.145822 | -2.796 |
| w22 | 2 | -0.06966 | -1.158 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.172856 | -6.74 |
| w26 | 2 | 0.124715 | 1.315 |
| w27 | 4 | -0.162104 | -2.214 |
| w28 | 6 | 0.069151 | -0.379 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.006318 | 0.228 |
| w23 | 0 | 0.027065 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.250371 | 0.0 |
| w26 | 0 | 0.016839 | 0.0 |
| w27 | 8 | -0.08227 | -30.669 |
| w28 | 6 | -0.073459 | -1.49 |
| w29 | 1 | -0.029514 | 0.066 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | -0.041647 | 0.0 |
| w15 | 2 | 0.081152 | 0.598 |
| w16 | 6 | 0.030934 | 6.075 |
| w17 | 4 | 0.006098 | 3.265 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.013677 | -0.466 |
| w27 | 1 | 0.001787 | -0.17 |
| w28 | 3 | 0.043718 | 2.569 |
| w29 | 4 | 0.074059 | 4.838 |
| w30 | 1 | -0.001594 | -0.919 |
| w31 | 4 | 0.342236 | 16.389 |
| w32 | 0 | 0.02724 | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.074004 | -1.549 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.093034 | 0.0 |
| w4 | 5 | -0.00909 | -0.495 |
| w5 | 8 | -0.048783 | -2.127 |
| w6 | 0 | -0.269219 | 0.0 |
| w7 | 1 | 0.148306 | -0.12 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.030819 | 2.078 |
| w12 | 0 | 0.062612 | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | -0.106734 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.001827 | 1.177 |
| w17 | 1 | 0.231938 | 4.341 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.002827 | -0.025 |
| w26 | 0 | 0.14424 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.012622 | 0.0 |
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
| w25 | 7 | -0.054961 | -0.343 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.050887 | -0.697 |
| w28 | 3 | -0.020745 | -2.506 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.001643 | 0.0 |
| w25 | 7 | -0.041001 | 0.085 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.000241 | 1.135 |
| w28 | 2 | -0.045599 | -3.737 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 3077 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 2991 | -0.009 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 86 | 0.031 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 0 | - |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 3042 | -0.007 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 35 | -0.061 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 0 | - |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 2956 | -0.008 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 86 | 0.031 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 0 | - |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 0 | - |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 35 | -0.061 % |
