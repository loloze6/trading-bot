# Backtest of 032-02.g1_calm-decline-fourteen-day-continuation_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/032-02.g1_calm-decline-fourteen-day-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w8 | 32 | -0.031142 | -0.998 |
| w9 | 30 | 0.083275 | 57.455 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.313485 | -33.236 |
| w13 | 4 | -0.093994 | -3.371 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 38 | -0.157603 | -17.544 |
| w20 | 9 | 0.10864 | 19.88 |
| w21 | 13 | 0.014528 | 7.633 |
| w22 | 0 | -0.013529 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.18905 | -3.671 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.195963 | -14.33 |
| w31 | 10 | 0.159286 | 21.608 |
| w32 | 13 | -0.094852 | -6.397 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.139728 | -11.437 |
| w19 | 43 | -0.102839 | -0.981 |
| w20 | 4 | 0.048599 | 0.512 |
| w21 | 47 | -0.064551 | 8.605 |
| w22 | 4 | -0.134867 | -4.853 |
| w23 | 13 | 0.026954 | 2.038 |
| w24 | 11 | -0.003132 | -10.047 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.057268 | 9.703 |
| w27 | 14 | -0.070637 | -22.452 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.009181 | -2.674 |
| w30 | 22 | -0.01452 | 11.811 |
| w31 | 25 | 0.06747 | 15.814 |
| w32 | 33 | 0.101416 | 34.665 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 30 | -0.065026 | -5.756 |
| w13 | 2 | -0.108956 | -2.661 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.006132 | 1.575 |
| w19 | 13 | -0.038333 | -6.89 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.054894 | -10.357 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.126741 | -14.781 |
| w24 | 8 | -0.050858 | -6.51 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.005722 | -3.184 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.115256 | -7.666 |
| w31 | 34 | 0.052554 | 16.983 |
| w32 | 17 | 0.073541 | 2.44 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | -0.003931 | -14.922 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.010605 | 5.725 |
| w27 | 26 | -0.106548 | -25.05 |
| w28 | 0 | None | 0.0 |
| w29 | 52 | -0.092413 | -13.225 |
| w30 | 18 | -0.041553 | -10.286 |
| w31 | 0 | -0.260109 | 0.0 |
| w32 | 32 | -0.036717 | -13.096 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.019419 | -0.954 |
| w22 | 0 | -0.056156 | 0.0 |
| w23 | 22 | -0.101756 | -10.625 |
| w24 | 17 | -0.013908 | -7.047 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.034395 | -2.189 |
| w30 | 13 | -0.014635 | 5.418 |
| w31 | 42 | 0.025948 | 4.881 |
| w32 | 49 | 0.017274 | 10.739 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 28 | 0.023938 | -14.448 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.054634 | 11.479 |
| w27 | 24 | -0.084299 | -17.575 |
| w28 | 4 | -0.133932 | -4.484 |
| w29 | 19 | -0.10811 | -8.083 |
| w30 | 49 | -0.104808 | 4.034 |
| w31 | 44 | -0.010922 | 4.176 |
| w32 | 53 | -0.043491 | 2.151 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | -0.109135 | 0.0 |
| w14 | 5 | -0.095825 | -8.125 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 33 | -0.010805 | 7.906 |
| w21 | 0 | -0.06568 | 0.0 |
| w22 | 0 | -0.052196 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.025778 | -3.748 |
| w26 | 6 | 0.003383 | -0.007 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.087987 | -7.662 |
| w30 | 17 | -0.052181 | 1.613 |
| w31 | 6 | 0.346627 | 51.432 |
| w32 | 34 | -0.01344 | -9.401 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.059003 | -12.764 |
| w22 | 23 | -0.101575 | -10.817 |
| w23 | 53 | -0.119382 | 6.941 |
| w24 | 17 | 0.017059 | -13.874 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.048123 | 8.507 |
| w27 | 24 | -0.00543 | -23.767 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.060005 | -6.603 |
| w30 | 34 | -0.108482 | -0.721 |
| w31 | 46 | -0.058771 | -15.883 |
| w32 | 13 | -0.202323 | -19.065 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | 0.011201 | -3.348 |
| w27 | 15 | -0.126509 | -16.968 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.102828 | -8.588 |
| w30 | 0 | None | 0.0 |
| w31 | 33 | 0.097749 | 16.518 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.075316 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 34 | -0.037495 | 12.929 |
| w9 | 40 | -0.055458 | 10.454 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 31 | -0.003018 | 3.275 |
| w13 | 0 | -0.090547 | 0.0 |
| w14 | 8 | -0.085325 | -7.42 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.094773 | -6.327 |
| w19 | 49 | -0.16059 | -13.754 |
| w20 | 10 | 0.01684 | 7.059 |
| w21 | 27 | -0.009245 | -5.05 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.066149 | -9.564 |
| w25 | 11 | -0.032592 | -5.987 |
| w26 | 10 | 0.132057 | 10.297 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.032744 | -2.487 |
| w30 | 0 | None | 0.0 |
| w31 | 28 | 0.082439 | 24.091 |
| w32 | 38 | 0.074854 | 18.265 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.100681 | 13.996 |
| w20 | 28 | 0.064462 | 23.428 |
| w21 | 19 | -0.006197 | -2.203 |
| w22 | 2 | -0.052573 | -1.401 |
| w23 | 44 | -0.013701 | 20.06 |
| w24 | 23 | 0.019745 | -13.468 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.047153 | 13.876 |
| w27 | 9 | 0.001261 | -6.941 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.054426 | -3.901 |
| w30 | 0 | None | 0.0 |
| w31 | 23 | 0.01379 | 0.127 |
| w32 | 27 | -0.039745 | -7.202 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3490 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 3 | -1.193 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3487 | -0.001 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3467 | -0.003 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 23 | 0.089 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 3 | -1.193 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3464 | -0.002 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 23 | 0.089 % |
