# Backtest of 133-01.c2_calm-broad-week-falls-extend_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-01.c2_calm-broad-week-falls-extend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.017657 | 0.786 |
| w8 | 13 | 0.029176 | 22.308 |
| w9 | 8 | 0.121785 | 37.79 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | 0.093893 | 36.129 |
| w13 | 12 | 0.025864 | -17.41 |
| w14 | 15 | -0.092505 | -30.472 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.029938 | 7.004 |
| w19 | 26 | -0.001666 | 11.179 |
| w20 | 7 | -0.008593 | 14.197 |
| w21 | 18 | 0.007713 | -14.322 |
| w22 | 18 | 0.028931 | 0.154 |
| w23 | 14 | 0.047074 | -2.27 |
| w24 | 12 | -0.106373 | -18.128 |
| w25 | 15 | -0.071935 | -12.406 |
| w26 | 8 | 0.221067 | 13.318 |
| w27 | 9 | 0.02421 | -16.002 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.070248 | -21.172 |
| w30 | 12 | -0.096398 | -2.285 |
| w31 | 25 | -0.082212 | 14.319 |
| w32 | 29 | 0.078546 | 18.819 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.10096 | 7.082 |
| w19 | 25 | 0.033783 | 10.949 |
| w20 | 6 | -0.06825 | 2.494 |
| w21 | 25 | -0.057045 | 10.978 |
| w22 | 14 | -0.073551 | -17.769 |
| w23 | 15 | 0.007162 | -5.293 |
| w24 | 26 | -0.116909 | -41.539 |
| w25 | 17 | -0.034462 | -13.135 |
| w26 | 17 | -0.014814 | -12.843 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.036057 | -21.506 |
| w30 | 26 | -0.080168 | 11.607 |
| w31 | 19 | 0.089718 | -9.333 |
| w32 | 20 | 0.181491 | 0.078 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 13 | 0.057637 | -3.449 |
| w9 | 8 | 0.116055 | 37.997 |
| w10 | 7 | 0.100931 | -1.522 |
| w11 | 11 | 0.091146 | -15.542 |
| w12 | 14 | 0.04238 | 19.406 |
| w13 | 9 | 0.023017 | -27.852 |
| w14 | 13 | -0.146741 | -27.547 |
| w15 | 9 | -0.008541 | -18.179 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | 0.024634 | 10.211 |
| w19 | 21 | -0.018335 | 0.851 |
| w20 | 2 | -0.068678 | 9.297 |
| w21 | 19 | -0.048921 | -11.428 |
| w22 | 24 | -0.187583 | -16.444 |
| w23 | 24 | 0.079442 | 46.281 |
| w24 | 24 | -0.126853 | -35.098 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.056876 | -11.464 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.038127 | -12.434 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.197563 | 3.626 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 30 | -0.13424 | -34.09 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.097016 | -19.738 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.001654 | -30.578 |
| w30 | 11 | 0.018303 | -3.07 |
| w31 | 31 | -0.013136 | 14.911 |
| w32 | 27 | 0.14071 | 3.343 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.005551 | 13.347 |
| w21 | 33 | 0.053315 | 19.255 |
| w22 | 6 | -0.100093 | -14.809 |
| w23 | 17 | 0.092901 | 32.442 |
| w24 | 25 | -0.045276 | -25.512 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.088851 | 5.849 |
| w27 | 29 | -0.063536 | -39.674 |
| w28 | 2 | -0.117701 | -1.541 |
| w29 | 22 | -0.08416 | -8.746 |
| w30 | 32 | -0.170973 | 31.465 |
| w31 | 25 | -0.026699 | 11.729 |
| w32 | 30 | 0.131248 | -10.617 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.000204 | 1.344 |
| w18 | 23 | -0.055804 | 8.431 |
| w19 | 23 | -0.051996 | 4.221 |
| w20 | 4 | 0.14522 | 15.988 |
| w21 | 14 | 0.005212 | -55.859 |
| w22 | 14 | 0.088545 | -4.909 |
| w23 | 29 | 0.068289 | 16.623 |
| w24 | 32 | -0.080675 | -24.968 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.002241 | -10.992 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.048319 | -18.596 |
| w30 | 19 | -0.007741 | 7.597 |
| w31 | 30 | -0.073424 | 10.407 |
| w32 | 27 | 0.064574 | 6.654 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | 0.012613 | -41.454 |
| w23 | 16 | -0.003728 | 7.359 |
| w24 | 25 | 0.005582 | -43.878 |
| w25 | 3 | -0.069862 | -11.885 |
| w26 | 9 | 0.05072 | 0.082 |
| w27 | 25 | 0.034103 | -22.469 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.029956 | -12.446 |
| w30 | 12 | 0.022109 | 6.764 |
| w31 | 25 | -0.021489 | 6.831 |
| w32 | 13 | -0.100324 | -24.282 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 26 | 0.091966 | 55.563 |
| w24 | 19 | 0.106799 | -11.944 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.060865 | 4.723 |
| w27 | 29 | -0.102076 | -46.895 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.074344 | -20.539 |
| w30 | 8 | 0.110349 | 2.746 |
| w31 | 28 | -0.121875 | 13.478 |
| w32 | 30 | -0.044263 | 9.921 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.071768 | 39.744 |
| w21 | 20 | -0.062699 | 6.462 |
| w22 | 16 | 0.01564 | -6.563 |
| w23 | 23 | -0.013107 | 60.783 |
| w24 | 27 | -0.019499 | -14.108 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.100685 | -13.914 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.029659 | -29.976 |
| w30 | 21 | 0.031464 | 5.44 |
| w31 | 23 | 0.030682 | 33.512 |
| w32 | 28 | 0.00721 | -48.251 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 18 | 0.034225 | 12.165 |
| w22 | 23 | 0.020406 | -7.803 |
| w23 | 25 | 0.123431 | 43.924 |
| w24 | 30 | -0.111716 | -48.205 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.089873 | -8.052 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.034123 | -27.831 |
| w30 | 29 | -0.196834 | 21.512 |
| w31 | 18 | -0.002462 | 16.8 |
| w32 | 14 | 0.049692 | -25.812 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.126166 | 7.433 |
| w27 | 37 | 0.011165 | -31.961 |
| w28 | 4 | 0.072029 | -3.584 |
| w29 | 15 | -0.020935 | -0.081 |
| w30 | 18 | -0.132873 | -25.35 |
| w31 | 18 | -0.191523 | -26.057 |
| w32 | 14 | -0.098075 | -53.807 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | -0.005034 | -0.153 |
| w11 | 7 | -0.038706 | -15.442 |
| w12 | 14 | 0.002856 | -0.099 |
| w13 | 7 | -0.135602 | -35.261 |
| w14 | 14 | -0.038837 | -16.813 |
| w15 | 19 | 0.036385 | -22.575 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.059574 | 20.887 |
| w19 | 32 | 0.01795 | 4.679 |
| w20 | 2 | 0.034392 | 13.152 |
| w21 | 4 | 0.009425 | 9.463 |
| w22 | 26 | -0.011593 | -19.094 |
| w23 | 11 | 0.014518 | 2.916 |
| w24 | 6 | -0.033116 | -13.274 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.029162 | -12.255 |
| w27 | 9 | -0.07719 | -27.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.119964 | -20.146 |
| w30 | 23 | -0.09628 | -16.545 |
| w31 | 3 | 0.188458 | 6.643 |
| w32 | 10 | 0.157189 | 62.32 |


## The regime (common/regime.md, A regime's measures)

22894 coin-days, 8788 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 44 of 348 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.9 % | 156 | 35.0 | 46.8 | 1778 | -0.047 % |
| choppy | 24.1 % | 211 | 23.0 | 26.2 | 2149 | -0.167 % |
| falling | 44.0 % | 169 | 60.0 | 59.6 | 4861 | -0.016 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 338 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.7 % | 179 | 64.0 | 62.3 | 8391 | -0.062 % |
| agitated | 32.6 % | 150 | 40.0 | 49.7 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 397 | 0.004 % |

**Regime**: false changes 55 of 618 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 98 | 18.0 | 25.4 | 1675 | -0.033 % |
| rising agitated | 14.7 % | 88 | 29.0 | 38.3 | 0 | - |
| choppy calm | 12.9 % | 138 | 19.0 | 21.4 | 1996 | -0.183 % |
| choppy agitated | 6.0 % | 75 | 19.0 | 18.3 | 0 | - |
| falling calm | 24.9 % | 129 | 30.0 | 44.2 | 4720 | -0.021 % |
| falling agitated | 11.9 % | 81 | 31.0 | 33.5 | 0 | - |
| unknown | 18.8 % | 197 | 19.0 | 21.8 | 397 | 0.004 % |
