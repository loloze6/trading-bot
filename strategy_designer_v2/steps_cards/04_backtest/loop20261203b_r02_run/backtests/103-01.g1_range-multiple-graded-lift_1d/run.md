# Backtest of 103-01.g1_range-multiple-graded-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g1_range-multiple-graded-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 14 | 0.012941 | 0.709 |
| w15 | 38 | 0.139831 | 13.918 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.229175 | -40.031 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | 0.062588 | 29.645 |
| w23 | 19 | 0.146739 | 60.395 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 25 | 0.001239 | -6.962 |
| w27 | 11 | 0.057472 | 8.812 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.051111 | 7.89 |
| w30 | 27 | -0.010962 | 3.396 |
| w31 | 5 | -0.107535 | -13.379 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 39 | 0.085254 | -8.745 |
| w20 | 0 | None | 0.0 |
| w21 | 30 | -0.000877 | -16.037 |
| w22 | 42 | 0.037954 | 17.339 |
| w23 | 13 | 0.031543 | -3.344 |
| w24 | 14 | -0.014531 | 5.199 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.066853 | -12.842 |
| w30 | 19 | 0.054826 | -12.027 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.147475 | -19.15 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.033309 | -2.419 |
| w16 | 5 | 0.073599 | 26.784 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | 0.002525 | 14.024 |
| w19 | 38 | -0.111734 | -29.325 |
| w20 | 7 | -0.100391 | -8.832 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 30 | 0.082084 | -1.687 |
| w25 | 8 | 0.021082 | -11.993 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | -0.004577 | -1.33 |
| w30 | 4 | -0.003077 | 10.031 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.077893 | 10.951 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.041107 | 0.307 |
| w30 | 12 | -0.033531 | -7.244 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.095767 | 16.055 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.05953 | 28.167 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.082278 | 16.946 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.005167 | -16.506 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 55.497 |
| w22 | 29 | -0.012491 | -4.675 |
| w23 | 32 | -0.220993 | -27.979 |
| w24 | 22 | -0.038962 | 0.342 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.128216 | 12.28 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.082033 | -8.859 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.019408 | -9.021 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 20 | 0.075093 | -1.153 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.09281 | -3.504 |
| w11 | 8 | -0.031628 | 2.799 |
| w12 | 22 | -0.035028 | -17.835 |
| w13 | 12 | 0.106823 | 41.472 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 30 | -0.186212 | -26.735 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.001917 | -7.453 |
| w24 | 23 | -0.055651 | 2.306 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.131138 | 14.62 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 9 | -0.028577 | -4.411 |
| w24 | 10 | -0.002551 | 9.424 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.011837 | 11.368 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.069738 | -11.454 |
| w30 | 25 | 0.002239 | -12.883 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.079002 | 9.626 |
| w14 | 14 | 0.279825 | 56.493 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.056235 | 4.366 |
| w18 | 53 | 0.099628 | 3.365 |
| w19 | 8 | 0.015274 | -2.919 |
| w21 | 0 | -0.205334 | 0.0 |
| w22 | 0 | -0.058491 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.079578 | 7.236 |
| w25 | 25 | 0.062938 | 6.862 |
| w26 | 5 | 0.036139 | 0.743 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.183227 | 41.271 |
| w30 | 22 | 0.042603 | -7.602 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.006221 | -4.23 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 15 | -0.094405 | -17.157 |
| w13 | 18 | 0.017545 | 8.35 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | -0.088084 | -19.982 |
| w19 | 15 | -0.200399 | -33.681 |
| w20 | 2 | 0.145026 | 1.05 |
| w21 | 14 | -0.002003 | 1.07 |
| w22 | 39 | 0.148558 | 32.682 |
| w23 | 54 | -0.084782 | -26.238 |
| w24 | 28 | 0.021897 | 11.556 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 30 | 0.151196 | 43.56 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.134321 | -17.101 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.127457 | -28.99 |
| w22 | 12 | -0.139857 | -8.044 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.026 | 8.251 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.126474 | 42.829 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.02241 | 4.848 |
| w30 | 21 | 0.034063 | -10.409 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.110098 | -24.084 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 24 | 0.032118 | -24.465 |
| w24 | 27 | -0.064091 | -4.16 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.148367 | 54.736 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | 0.172084 | 33.17 |
| w30 | 14 | -0.203243 | -11.236 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.160289 | 35.432 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2948 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 104 | 0.050 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2745 | 0.092 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 99 | -0.129 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2855 | 0.083 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 93 | 0.090 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 101 | 0.040 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2658 | 0.092 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 96 | -0.131 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 93 | 0.090 % |
