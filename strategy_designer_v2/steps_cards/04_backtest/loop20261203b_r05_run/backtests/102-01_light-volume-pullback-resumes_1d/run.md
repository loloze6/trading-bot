# Backtest of 102-01_light-volume-pullback-resumes_1d

- Plan: `../../../../03_test_plan/loop20261203b_r05_run/plans/102-01_light-volume-pullback-resumes_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 30 | -0.032984 | 76.911 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.043143 | -3.559 |
| w11 | 2 | -0.014378 | 14.052 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.082122 | -15.546 |
| w14 | 25 | 0.028917 | 10.343 |
| w15 | 29 | -0.044097 | 55.595 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.016169 | -5.767 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.200436 | -18.903 |
| w23 | 38 | 0.006657 | 10.627 |
| w24 | 9 | -0.145577 | 9.383 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.07917 | 1.58 |
| w28 | 7 | 0.021795 | -16.35 |
| w29 | 21 | -0.060511 | -3.982 |
| w30 | 16 | 0.05415 | 5.393 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.001558 | 2.903 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.025271 | 0.497 |
| w14 | 26 | 0.055179 | 57.873 |
| w15 | 7 | -0.050608 | 5.911 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.074141 | -1.593 |
| w20 | 2 | -0.098493 | 0.832 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.032731 | -14.537 |
| w23 | 6 | -0.016436 | -6.337 |
| w24 | 20 | -0.038752 | -9.12 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.101411 | -8.9 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.081249 | 23.69 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.045453 | -0.162 |
| w25 | 5 | 0.029712 | 33.757 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.10427 | -8.256 |
| w30 | 16 | -0.00435 | -15.611 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.313605 | -3.062 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.100681 | -7.491 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.03621 | 3.804 |
| w25 | 1 | -0.1116 | -8.084 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.037198 | -1.443 |
| w30 | 11 | 0.151772 | 13.945 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.007407 | -0.249 |
| w15 | 14 | -0.021607 | 21.419 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.035176 | 2.626 |
| w18 | 18 | -0.157216 | -23.151 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.01412 | 0.0 |
| w22 | 0 | -0.050922 | 0.0 |
| w23 | 0 | 0.215097 | 0.0 |
| w24 | 19 | 0.006389 | 6.856 |
| w25 | 2 | -0.119699 | -9.543 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.140754 | -18.323 |
| w30 | 9 | 0.091074 | 7.889 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | -0.009742 | -4.126 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.0951 | -17.773 |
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

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | 0.07173 | 28.259 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.175698 | -5.683 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.017561 | 14.773 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.039293 | 17.355 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.152795 | -19.463 |
| w23 | 13 | 0.025772 | 6.022 |
| w24 | 40 | -0.020063 | 19.115 |
| w25 | 10 | -0.064996 | -23.482 |
| w26 | 6 | -0.196037 | -18.614 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.046151 | 19.173 |
| w30 | 20 | -0.186926 | -21.64 |
| w31 | 9 | -0.05391 | -2.522 |
| w32 | 31 | -0.062907 | -8.737 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.020905 | 8.059 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.06221 | -1.416 |
| w30 | 8 | 0.019162 | -2.644 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.097736 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.024544 | -4.006 |
| w11 | 25 | 0.051502 | 17.002 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.123958 | -18.785 |
| w14 | 14 | 0.050632 | 30.066 |
| w15 | 1 | None | -0.023 |
| w16 | 2 | 0.074436 | 57.021 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | 0.014497 | 8.302 |
| w19 | 2 | 0.042436 | -9.173 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.096924 | -14.528 |
| w23 | 36 | 0.080558 | -5.395 |
| w24 | 12 | -0.054229 | -0.53 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.023979 | -2.881 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23498 coin-days, 1967 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 362 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.7 % | 166 | 36.0 | 50.6 | 1925 | 0.095 % |
| choppy | 23.9 % | 225 | 21.0 | 24.9 | 42 | 0.260 % |
| falling | 40.4 % | 164 | 56.0 | 57.9 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 334 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 174 | 65.0 | 63.1 | 1924 | 0.090 % |
| agitated | 35.2 % | 154 | 45.0 | 53.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 43 | 0.510 % |

**Regime**: false changes 72 of 627 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.8 % | 93 | 20.0 | 32.3 | 1884 | 0.085 % |
| rising agitated | 17.0 % | 102 | 27.0 | 39.1 | 0 | - |
| choppy calm | 11.3 % | 124 | 19.0 | 21.5 | 40 | 0.294 % |
| choppy agitated | 8.3 % | 98 | 20.0 | 20.0 | 0 | - |
| falling calm | 22.6 % | 123 | 33.0 | 43.2 | 0 | - |
| falling agitated | 9.9 % | 81 | 26.0 | 28.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 43 | 0.510 % |
