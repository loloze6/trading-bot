# Backtest of 133-01.b1.b1_fast-drop-through-tested-low_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-01.b1.b1_fast-drop-through-tested-low_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.109352 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 6 | -0.173264 | -17.762 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | -0.13123 | 2.46 |
| w9 | 6 | 0.024796 | 18.44 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.035923 | 9.493 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.036972 | -13.216 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.103407 | -1.798 |
| w19 | 11 | -0.04112 | -6.675 |
| w20 | 5 | 0.082611 | 3.439 |
| w21 | 8 | -0.016391 | -3.248 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.071462 | -18.285 |
| w25 | 8 | -0.048063 | -1.421 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.031973 | -5.423 |
| w30 | 3 | 0.072996 | 1.981 |
| w31 | 2 | 0.110504 | 16.574 |
| w32 | 7 | 0.066767 | 38.292 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.107034 | -2.388 |
| w21 | 3 | -0.024416 | -1.571 |
| w22 | 3 | 0.111181 | -2.863 |
| w23 | 2 | -0.047785 | -1.532 |
| w24 | 13 | -0.032493 | -24.694 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.070479 | 8.373 |
| w27 | 9 | 0.010144 | -17.364 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.003304 | 1.609 |
| w30 | 2 | -0.039322 | 9.002 |
| w31 | 8 | -0.181824 | -12.548 |
| w32 | 5 | 0.082756 | 1.314 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | 0.026001 | 15.591 |
| w9 | 6 | -0.028059 | 52.977 |
| w10 | 6 | -0.150585 | -3.96 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | 0.215071 | -4.642 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.030583 | 0.713 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.27435 | 5.402 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.044534 | -11.849 |
| w25 | 7 | -0.004544 | -9.286 |
| w26 | 0 | 0.028148 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.01381 | -0.158 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | -0.058601 | 2.836 |
| w21 | 1 | 0.062886 | 1.097 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.004433 | 1.785 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.005186 | 0.544 |
| w27 | 9 | 0.019012 | -4.669 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.096573 | 3.557 |
| w31 | 10 | 0.063178 | 11.933 |
| w32 | 18 | 0.089242 | 10.622 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | 0.038733 | 0.946 |
| w19 | 5 | 0.094196 | 3.955 |
| w20 | 2 | -0.066373 | -9.486 |
| w21 | 10 | 0.129494 | 7.063 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.058892 | 2.556 |
| w24 | 8 | -0.023706 | -19.544 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.016539 | 26.976 |
| w27 | 13 | -0.021794 | -32.042 |
| w28 | 3 | -0.010326 | 7.663 |
| w29 | 19 | -0.15863 | -11.159 |
| w30 | 7 | 0.013681 | 15.263 |
| w31 | 11 | -0.043471 | -1.419 |
| w32 | 15 | -0.041088 | -27.02 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | 0.015524 | -2.953 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.026848 | 2.08 |
| w19 | 2 | -0.39126 | -6.306 |
| w20 | 4 | 0.055009 | 7.696 |
| w21 | 4 | -0.006329 | 0.463 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.031458 | -9.043 |
| w24 | 18 | -0.014318 | -14.096 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.024479 | -1.757 |
| w27 | 1 | 0.050884 | 0.067 |
| w28 | 4 | 0.026778 | 1.133 |
| w29 | 7 | -0.091177 | -2.153 |
| w30 | 1 | 0.199875 | 0.354 |
| w31 | 1 | 0.092866 | 4.297 |
| w32 | 14 | 0.140176 | -24.272 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 1 | 0.077585 | 7.508 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.11526 | 0.406 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | 0.050738 | 6.964 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.018952 | -6.023 |
| w21 | 9 | -0.050503 | -0.378 |
| w22 | 0 | -0.02418 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.012282 | -12.462 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.004722 | 0.55 |
| w27 | 13 | -0.037476 | -41.597 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.134262 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.017929 | 1.324 |
| w32 | 8 | 0.051835 | 21.407 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.066896 | 4.96 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.023254 | -2.461 |
| w11 | 4 | 0.009646 | -0.198 |
| w12 | 5 | 0.001577 | 7.783 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | 0.009198 | 1.12 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.022797 | 0.331 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | 0.160556 | 15.288 |
| w21 | 0 | -0.189094 | 0.0 |
| w22 | 2 | -0.020419 | -2.671 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.090576 | -3.466 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.071168 | -3.68 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.006588 | 5.794 |
| w32 | 30 | 0.014937 | -7.727 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.032605 | -12.343 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.08509 | 1.363 |
| w22 | 0 | None | 0.0 |
| w23 | 23 | -0.040769 | 26.375 |
| w24 | 3 | 0.071753 | 0.805 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.002146 | 10.047 |
| w27 | 4 | 0.069507 | -7.582 |
| w28 | 5 | -0.10193 | -1.357 |
| w29 | 17 | -0.023189 | -14.438 |
| w30 | 1 | 0.500668 | 1.839 |
| w31 | 1 | 0.048546 | 3.284 |
| w32 | 6 | -0.073987 | 4.79 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.033034 | -10.683 |
| w19 | 4 | 0.03444 | 8.27 |
| w20 | 2 | -0.089833 | 2.969 |
| w21 | 3 | 0.404122 | 15.771 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | 0.059857 | 0.0 |
| w24 | 15 | 0.036618 | 0.574 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.196815 | 1.852 |
| w27 | 4 | 0.005693 | -15.505 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.081328 | -1.62 |
| w30 | 3 | -0.041457 | 1.674 |
| w31 | 5 | 0.003527 | 0.906 |
| w32 | 9 | 0.034322 | 8.709 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.070824 | 3.077 |
| w24 | 15 | -0.0303 | -26.812 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.089283 | -5.441 |
| w27 | 4 | -0.012793 | -15.309 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.058999 | -1.483 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.062796 | -29.65 |
| w32 | 1 | 0.041165 | 4.255 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.052215 | 0.698 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.095877 | 17.973 |
| w24 | 15 | 0.092137 | -1.452 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.100261 | 16.993 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.051823 | -7.019 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.038037 | 5.616 |
| w32 | 15 | -0.083421 | -0.921 |


## The regime (common/regime.md, A regime's measures)

29213 coin-days, 1969 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 442 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 190 | 35.0 | 46.0 | 0 | - |
| choppy | 23.4 % | 267 | 22.0 | 25.7 | 8 | -1.410 % |
| falling | 46.7 % | 225 | 61.0 | 60.6 | 1961 | -0.019 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 215 | 63.0 | 60.9 | 1403 | 0.010 % |
| agitated | 30.4 % | 172 | 41.5 | 51.6 | 263 | -0.070 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 303 | -0.148 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.0 % | 99 | 16.0 | 23.5 | 0 | - |
| rising agitated | 13.7 % | 104 | 28.0 | 38.4 | 0 | - |
| choppy calm | 11.0 % | 146 | 19.0 | 21.9 | 4 | 0.954 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 3 | -1.892 % |
| falling calm | 25.9 % | 170 | 31.0 | 44.5 | 1399 | 0.007 % |
| falling agitated | 10.7 % | 91 | 33.0 | 34.2 | 260 | -0.049 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 303 | -0.148 % |
