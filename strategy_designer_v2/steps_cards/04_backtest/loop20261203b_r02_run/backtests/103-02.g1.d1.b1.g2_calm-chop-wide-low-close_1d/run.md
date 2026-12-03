# Backtest of 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | 0.089242 | 19.415 |
| w15 | 24 | 0.127317 | 23.367 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | -0.06683 | -20.304 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.10165 | 16.935 |
| w23 | 13 | 0.217636 | 40.352 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.058301 | -12.416 |
| w27 | 15 | 0.017633 | 6.67 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023518 | 1.567 |
| w30 | 21 | -0.064303 | -7.542 |
| w31 | 7 | 0.065859 | -12.034 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 29 | 0.017931 | -6.347 |
| w20 | 0 | None | 0.0 |
| w21 | 26 | 0.009698 | -7.598 |
| w22 | 32 | 0.007704 | -1.016 |
| w23 | 10 | 0.042599 | 2.415 |
| w24 | 13 | 0.058367 | 13.253 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.037818 | -8.183 |
| w30 | 16 | 0.110766 | 3.844 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.15854 | -21.215 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.068521 | -5.083 |
| w16 | 5 | -0.000406 | 14.928 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | 0.076051 | 23.292 |
| w19 | 28 | -0.031559 | -14.923 |
| w20 | 3 | -0.035112 | -6.088 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.262121 | 20.516 |
| w25 | 4 | 0.145042 | 14.655 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.003163 | 11.297 |
| w30 | 1 | -0.039746 | -0.564 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 19 | 0.163268 | 16.006 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.05552 | -4.173 |
| w30 | 9 | -0.103539 | -16.384 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | 0.108291 | 10.588 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | 0.206704 | 24.435 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.099188 | 17.801 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.002935 | -12.755 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 42.669 |
| w22 | 24 | 0.014758 | -3.611 |
| w23 | 16 | -0.221074 | -28.536 |
| w24 | 16 | 0.063002 | -1.709 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.06888 | 18.694 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.002732 | -7.41 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.014209 | -5.909 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | 0.085871 | 8.725 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.070795 | -3.899 |
| w11 | 7 | 0.014813 | -0.058 |
| w12 | 9 | -0.00946 | -6.914 |
| w13 | 15 | 0.086584 | 29.451 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.165874 | -24.53 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.017834 | -3.21 |
| w24 | 13 | -0.02205 | 1.214 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.149346 | 19.114 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 11 | 0.02512 | -1.425 |
| w24 | 10 | 0.052043 | 16.48 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.051587 | 10.567 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.006281 | -8.969 |
| w30 | 15 | -0.040589 | -20.968 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.09409 | 9.985 |
| w14 | 16 | 0.21116 | 34.916 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.090198 | 2.855 |
| w18 | 36 | -0.033144 | 8.001 |
| w19 | 4 | 0.049111 | 1.338 |
| w21 | 0 | -0.224865 | 0.0 |
| w22 | 0 | 0.017497 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.008733 | -0.222 |
| w25 | 16 | 0.032919 | -3.43 |
| w26 | 8 | 0.02883 | -0.528 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.131956 | 14.301 |
| w30 | 14 | 0.086652 | 3.649 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.043364 | -0.11 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.133828 | -12.071 |
| w13 | 18 | 0.049679 | 12.808 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.060164 | -16.362 |
| w19 | 16 | -0.16297 | -36.136 |
| w20 | 2 | 0.064869 | 6.859 |
| w21 | 3 | 0.027486 | 2.668 |
| w22 | 23 | 0.129792 | 35.935 |
| w23 | 43 | -0.010965 | -18.382 |
| w24 | 20 | 0.001198 | -3.364 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 34 | 0.120062 | 31.508 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.043123 | -7.896 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.139184 | -24.093 |
| w22 | 4 | -0.074886 | -3.233 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.024562 | 9.219 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.202039 | 44.373 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.132459 | 13.229 |
| w30 | 12 | 0.109636 | -3.865 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | -0.087808 | -21.531 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 21 | 0.111829 | -12.985 |
| w24 | 21 | 0.104302 | 15.443 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.096543 | 24.07 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.070374 | 11.661 |
| w30 | 9 | -0.200115 | -11.392 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.107725 | 42.704 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1563 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 9 | 1.104 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1544 | 0.240 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 10 | -1.490 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1553 | 0.238 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 10 | -0.405 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 9 | 1.104 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1534 | 0.244 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 10 | -1.490 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 10 | -0.405 % |
