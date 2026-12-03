# Backtest of 058-02.b1.b2.b1.b1_choppy-calm-range-position_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/058-02.b1.b2.b1.b1_choppy-calm-range-position_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | -0.047621 | -5.42 |
| w15 | 32 | -0.027002 | -41.292 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 27 | 0.001786 | -14.431 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.129165 | -19.883 |
| w23 | 18 | 0.10043 | 49.431 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | 0.077192 | 5.303 |
| w27 | 9 | 0.051784 | 9.878 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.047047 | 6.483 |
| w30 | 30 | -0.214154 | -34.186 |
| w31 | 3 | 0.074064 | 5.253 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 41 | -0.075544 | -7.069 |
| w20 | 0 | None | 0.0 |
| w21 | 33 | -0.086245 | -28.382 |
| w22 | 48 | -0.012163 | -8.97 |
| w23 | 11 | -0.100127 | -1.472 |
| w24 | 11 | -0.08715 | -8.262 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.179686 | -21.843 |
| w30 | 24 | -0.099307 | -5.608 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | 0.012598 | -10.079 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | -0.020021 | -5.753 |
| w16 | 7 | 0.069243 | 14.899 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.020542 | -21.485 |
| w19 | 30 | 0.087443 | 20.557 |
| w20 | 6 | 0.120435 | 11.805 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 29 | -0.160734 | -16.477 |
| w25 | 6 | 0.066118 | 12.174 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.094587 | -19.759 |
| w30 | 2 | 0.007285 | 1.13 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.053698 | 10.227 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.143723 | -15.378 |
| w30 | 10 | -0.057882 | -2.357 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.066842 | 6.351 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.031886 | 20.622 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.101362 | 34.517 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.057136 | 6.309 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.620212 | 48.614 |
| w22 | 30 | -0.018786 | -5.311 |
| w23 | 26 | 0.030796 | 8.281 |
| w24 | 18 | -0.122597 | -9.457 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.119386 | 12.893 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.145327 | -15.701 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.095181 | -7.98 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 21 | 0.06174 | 6.254 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.12152 | -7.021 |
| w11 | 12 | 0.023099 | -1.271 |
| w12 | 21 | -0.194309 | -17.354 |
| w13 | 9 | 0.098394 | 45.701 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 23 | 0.077892 | 18.491 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.146406 | -2.988 |
| w24 | 16 | 0.031409 | 22.464 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.077225 | 10.497 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 10 | -0.007872 | 2.437 |
| w24 | 10 | -0.057672 | 6.052 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.031747 | 27.973 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.21625 | -11.897 |
| w30 | 29 | -0.05158 | -10.321 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.057694 | 10.669 |
| w14 | 9 | 0.246124 | 50.252 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.040372 | -1.844 |
| w18 | 48 | -0.060635 | -14.385 |
| w19 | 6 | 0.013612 | 2.47 |
| w21 | 0 | -0.036522 | 0.0 |
| w22 | 0 | -0.071187 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.184384 | 32.181 |
| w25 | 22 | -0.005115 | 9.181 |
| w26 | 6 | 0.029759 | 3.305 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.194432 | 45.359 |
| w30 | 22 | -0.135799 | -8.637 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.058081 | -3.927 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 13 | 0.07625 | -1.773 |
| w13 | 21 | 0.013295 | -1.824 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | -0.177271 | -11.576 |
| w19 | 16 | -0.07766 | -28.388 |
| w20 | 3 | -0.146 | -2.526 |
| w21 | 16 | -0.064393 | -3.252 |
| w22 | 42 | 0.027479 | 7.087 |
| w23 | 51 | 0.006797 | 0.308 |
| w24 | 25 | 0.010834 | -7.582 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 46 | 0.033942 | -15.602 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.224618 | 9.364 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | -0.21136 | -33.307 |
| w22 | 4 | 0.124518 | 13.2 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.095221 | 4.175 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.094222 | 34.374 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.141809 | -11.265 |
| w30 | 22 | -0.155854 | -2.746 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.025127 | -6.563 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 21 | -0.038455 | 5.515 |
| w24 | 21 | -0.276155 | -16.01 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.204565 | 70.151 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.169631 | 35.532 |
| w30 | 9 | -0.158527 | -15.47 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.054601 | 11.176 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2890 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 83 | -0.289 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2725 | 0.083 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 82 | 0.261 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2816 | 0.069 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 74 | 0.377 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 83 | -0.289 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2653 | 0.072 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 80 | 0.350 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 74 | 0.377 % |
