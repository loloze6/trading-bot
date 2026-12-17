# Backtest of 133-04.g1_calm-downtrend-low-break-continues_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-04.g1_calm-downtrend-low-break-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.023726 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.018998 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -1.967 |
| w8 | 56 | -0.071987 | 20.016 |
| w9 | 46 | 0.10449 | 69.135 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 34 | 0.136638 | 21.763 |
| w13 | 20 | -0.184347 | -25.594 |
| w14 | 5 | -0.013804 | -1.344 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.020506 | -8.401 |
| w19 | 47 | 0.018223 | -4.227 |
| w20 | 9 | 0.0092 | 12.039 |
| w21 | 24 | -0.027725 | -25.569 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.113204 | -21.8 |
| w25 | 12 | -0.045404 | -8.968 |
| w26 | 14 | 0.209573 | 9.59 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.010149 | -6.112 |
| w30 | 0 | None | 0.0 |
| w31 | 33 | 0.061087 | 35.307 |
| w32 | 38 | -0.051957 | -13.087 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 25 | -0.064835 | 18.603 |
| w20 | 16 | -0.030282 | 2.878 |
| w21 | 22 | -0.052469 | -12.999 |
| w22 | 27 | 0.017677 | -1.036 |
| w23 | 47 | -0.009683 | 46.168 |
| w24 | 30 | -0.02001 | -26.154 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.108051 | 8.9 |
| w27 | 45 | 0.126846 | -17.702 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.23882 | -42.377 |
| w30 | 34 | -0.016011 | 20.377 |
| w31 | 37 | -0.060175 | -3.122 |
| w32 | 17 | -0.040403 | -2.296 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 51 | -0.089265 | 4.295 |
| w9 | 56 | 0.041131 | 60.166 |
| w10 | 0 | -0.022339 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 37 | 0.046508 | -4.587 |
| w13 | 7 | -0.03337 | -32.012 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.147365 | -17.599 |
| w19 | 23 | -0.120949 | -20.548 |
| w20 | 0 | None | 0.0 |
| w21 | 37 | -0.122715 | -23.317 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.236386 | -24.723 |
| w24 | 11 | -0.009785 | -16.233 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | 0.017712 | 9.252 |
| w21 | 24 | 0.01006 | 20.859 |
| w22 | 8 | -0.202016 | -24.694 |
| w23 | 16 | -0.168167 | -20.199 |
| w24 | 23 | -0.002953 | -16.341 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.085814 | -30.94 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.032812 | -22.117 |
| w30 | 6 | 0.042009 | 9.624 |
| w31 | 64 | 0.117676 | 36.672 |
| w32 | 38 | 0.016324 | -24.214 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.113916 | 19.523 |
| w21 | 38 | -0.053019 | 30.627 |
| w22 | 12 | -0.105454 | -26.752 |
| w23 | 49 | 0.013921 | 11.985 |
| w24 | 28 | 0.058488 | -31.48 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.049457 | 6.931 |
| w27 | 36 | 0.081646 | -2.901 |
| w28 | 0 | None | 0.0 |
| w29 | 55 | -0.071439 | -6.99 |
| w30 | 17 | -0.028601 | -4.832 |
| w31 | 4 | 0.036325 | 5.858 |
| w32 | 9 | 0.046524 | 5.053 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 35 | -0.178837 | -18.766 |
| w19 | 57 | -0.002809 | -7.199 |
| w20 | 5 | 0.196606 | 26.367 |
| w21 | 15 | -0.033284 | -51.876 |
| w22 | 9 | -0.085863 | -11.972 |
| w23 | 43 | -0.215163 | -31.624 |
| w24 | 27 | -0.086756 | -31.738 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.075723 | -21.184 |
| w30 | 23 | -0.042765 | 5.846 |
| w31 | 59 | 0.071974 | 33.824 |
| w32 | 54 | -0.016391 | 12.939 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 4 | -0.173624 | -23.189 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.135425 | -14.388 |
| w8 | 36 | -0.023744 | 23.935 |
| w9 | 18 | 0.019378 | 15.293 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 29 | -0.049235 | -3.038 |
| w13 | 15 | -0.038581 | -33.019 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 38 | -0.239001 | -34.124 |
| w20 | 21 | 0.168721 | 85.676 |
| w21 | 4 | 0.02448 | 21.397 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.057142 | -15.967 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.16355 | 23.827 |
| w32 | 36 | -0.159421 | -24.828 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 51 | -0.055191 | -8.545 |
| w11 | 8 | -0.147137 | -25.479 |
| w12 | 57 | -0.109252 | 3.285 |
| w13 | 22 | -0.087768 | -34.849 |
| w14 | 14 | -0.062505 | -23.471 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 44 | 0.031443 | 12.476 |
| w21 | 0 | -0.04136 | 0.0 |
| w22 | 0 | -0.059895 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.113671 | -34.952 |
| w26 | 6 | -0.123132 | -13.5 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.002969 | -9.445 |
| w30 | 17 | 0.089192 | 8.399 |
| w31 | 3 | 0.325648 | 48.984 |
| w32 | 34 | 0.074156 | -1.542 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 12 | -0.081792 | -3.274 |
| w20 | 30 | 0.052876 | 35.149 |
| w21 | 23 | 0.000802 | -2.324 |
| w22 | 13 | -0.086978 | -29.831 |
| w23 | 41 | -0.085965 | 16.802 |
| w24 | 29 | -0.051666 | -31.362 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.035057 | 15.346 |
| w27 | 15 | -0.006269 | -9.054 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.177416 | -20.384 |
| w30 | 1 | 0.500668 | 11.545 |
| w31 | 30 | 0.165431 | 20.609 |
| w32 | 29 | 0.000665 | 8.475 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.112751 | 13.243 |
| w21 | 42 | -0.007421 | 5.039 |
| w22 | 8 | -0.118387 | -18.54 |
| w23 | 20 | -0.2 | -26.363 |
| w24 | 29 | 0.041853 | -28.928 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.096938 | -6.762 |
| w27 | 39 | -0.063059 | -33.628 |
| w28 | 4 | -0.166747 | -6.201 |
| w29 | 26 | -0.044957 | -3.816 |
| w30 | 35 | 0.088896 | 67.309 |
| w31 | 33 | 0.131802 | 20.99 |
| w32 | 53 | 0.044994 | 22.088 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 22 | 0.066138 | -20.859 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.009779 | -4.611 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.126331 | -10.248 |
| w30 | 0 | None | 0.0 |
| w31 | 53 | 0.215211 | 21.906 |
| w32 | 23 | -0.150752 | -25.496 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 43 | -0.096511 | 7.048 |
| w24 | 21 | 0.058563 | -14.516 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.200597 | -9.86 |
| w27 | 26 | 0.032238 | -25.247 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.142738 | -24.111 |
| w30 | 0 | None | 0.0 |
| w31 | 37 | 0.155851 | 25.894 |
| w32 | 19 | 0.094273 | 35.051 |


## The regime (common/regime.md, A regime's measures)

26178 coin-days, 6850 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 385 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 166 | 35.0 | 45.9 | 0 | - |
| choppy | 23.0 % | 234 | 22.0 | 25.7 | 112 | -0.721 % |
| falling | 47.9 % | 200 | 64.0 | 62.7 | 6738 | -0.036 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 373 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 206 | 64.5 | 62.0 | 6769 | -0.048 % |
| agitated | 33.3 % | 168 | 43.0 | 52.0 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 81 | 0.014 % |

**Regime**: false changes 65 of 679 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 96 | 16.0 | 23.7 | 0 | - |
| rising agitated | 15.2 % | 103 | 28.0 | 38.6 | 0 | - |
| choppy calm | 12.1 % | 145 | 19.0 | 21.8 | 111 | -0.740 % |
| choppy agitated | 6.5 % | 84 | 19.0 | 20.2 | 0 | - |
| falling calm | 28.0 % | 163 | 31.0 | 45.0 | 6658 | -0.036 % |
| falling agitated | 11.7 % | 89 | 33.0 | 34.3 | 0 | - |
| unknown | 17.9 % | 214 | 19.0 | 21.9 | 81 | 0.014 % |
