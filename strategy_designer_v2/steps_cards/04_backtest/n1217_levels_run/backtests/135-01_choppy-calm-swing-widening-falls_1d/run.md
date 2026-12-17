# Backtest of 135-01_choppy-calm-swing-widening-falls_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/135-01_choppy-calm-swing-widening-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.087823 | 0.0 |
| w2 | 0 | -0.035388 | 0.0 |
| w3 | 1 | 0.068914 | -0.11 |
| w4 | 2 | 0.00979 | 12.317 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.040833 | -0.089 |
| w14 | 5 | -0.033594 | -7.378 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.055764 | 8.861 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.026639 | -3.177 |
| w22 | 6 | -0.097276 | -15.108 |
| w23 | 7 | -0.129597 | -10.567 |
| w24 | 6 | 0.089047 | 5.421 |
| w25 | 12 | -0.050415 | -23.581 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.105892 | -39.322 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.039093 | 1.14 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.107303 | 15.937 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.112519 | -24.053 |
| w19 | 4 | 0.12591 | 7.502 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.067609 | 15.217 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.03058 | -16.975 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.175657 | -41.977 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.041967 | -3.162 |
| w30 | 6 | 0.038128 | 7.86 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.181507 | 26.046 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.057863 | 2.319 |
| w11 | 8 | -0.080184 | -12.753 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.080157 | -3.925 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.004581 | 2.315 |
| w19 | 7 | 0.190338 | 36.155 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.073132 | -7.838 |
| w23 | 12 | 0.012744 | 2.985 |
| w24 | 5 | 0.091504 | 8.425 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.06587 | -17.002 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.15727 | 16.862 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.023904 | 2.252 |
| w23 | 6 | 0.011651 | -6.21 |
| w24 | 13 | 0.070376 | 10.194 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.195479 | -42.383 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.091424 | -9.253 |
| w30 | 5 | 0.172505 | 4.244 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.010554 | -21.504 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.098156 | -15.69 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.101157 | 0.994 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.154367 | -37.513 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.105663 | 7.794 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.043666 | 6.48 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.620212 | -19.084 |
| w22 | 7 | 0.068618 | 3.061 |
| w23 | 6 | 0.068196 | 4.708 |
| w24 | 16 | 0.042975 | -21.842 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.177382 | -17.397 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.050157 | 15.124 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.084961 | 12.74 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 7 | 0.155385 | 5.234 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.069048 | -1.106 |
| w8 | 5 | -0.129553 | 2.612 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.101243 | 0.922 |
| w11 | 1 | 0.074419 | 1.406 |
| w12 | 4 | -0.044474 | -8.182 |
| w13 | 4 | -0.042918 | 3.239 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.074925 | 1.499 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.026359 | 1.733 |
| w24 | 8 | 0.141303 | 5.334 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.084436 | -13.012 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.009195 | -2.323 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.041837 | 0.0 |
| w14 | 10 | 0.043307 | -2.751 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.039334 | -2.38 |
| w18 | 8 | 0.011652 | -0.137 |
| w19 | 2 | -0.002429 | 2.263 |
| w21 | 0 | 0.12658 | 0.0 |
| w22 | 0 | -0.05912 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.08894 | 5.788 |
| w25 | 14 | -0.167002 | -14.757 |
| w26 | 4 | -0.07757 | -6.703 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.054465 | 13.313 |
| w30 | 11 | -0.031044 | 1.988 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.053238 | 5.848 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.175717 | -15.971 |
| w16 | 3 | 0.035792 | 0.483 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.064173 | -5.814 |
| w19 | 11 | -0.076437 | -2.349 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.019028 | 9.554 |
| w22 | 5 | 0.120686 | 4.218 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.055935 | -24.432 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.012396 | -0.951 |
| w30 | 4 | -0.014898 | -4.645 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.045616 | 11.1 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.019821 | 0.0 |
| w23 | 3 | 0.074688 | 6.324 |
| w24 | 7 | -0.011139 | -34.901 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.12981 | -24.976 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.097328 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.081926 | -23.886 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.064328 | 0.629 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.005101 | -0.494 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.117388 | -48.369 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.089751 | -34.408 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.049608 | -7.451 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 1959 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 141 | -0.009 % |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 1754 | -0.204 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 64 | -0.058 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 1846 | -0.184 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 113 | -0.206 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 133 | -0.003 % |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 1649 | -0.203 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 64 | -0.058 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 113 | -0.206 % |
