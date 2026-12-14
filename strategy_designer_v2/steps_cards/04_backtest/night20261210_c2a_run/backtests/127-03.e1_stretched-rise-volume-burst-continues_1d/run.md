# Backtest of 127-03.e1_stretched-rise-volume-burst-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-03.e1_stretched-rise-volume-burst-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 5 | 0.042289 | -16.02 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | -0.059717 | 7.898 |
| w5 | 9 | 0.051688 | 17.588 |
| w6 | 11 | 0.11511 | 116.171 |
| w7 | 2 | 0.000815 | -0.647 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.006059 | 1.248 |
| w11 | 9 | -0.067407 | 25.066 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.060549 | -11.972 |
| w15 | 8 | -0.036899 | 20.515 |
| w16 | 12 | 0.017701 | 18.441 |
| w17 | 3 | -0.058357 | -14.614 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.037701 | 7.235 |
| w23 | 1 | -0.01709 | -17.601 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.234608 | -13.619 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.061084 | 12.232 |
| w28 | 3 | -0.134044 | -8.988 |
| w29 | 3 | -0.207525 | -2.966 |
| w30 | 5 | -0.246418 | -28.189 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 11 | 0.023902 | 48.456 |
| w17 | 3 | -0.020658 | -6.873 |
| w18 | 1 | -0.044497 | -13.165 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.068176 | 16.327 |
| w25 | 11 | 0.125503 | 21.779 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.029061 | -2.727 |
| w28 | 3 | -0.102409 | -1.164 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 12 | -0.026429 | 5.602 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.113906 | -3.536 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | 0.041086 | 42.615 |
| w15 | 1 | -0.034765 | -5.906 |
| w16 | 11 | -0.065179 | 16.777 |
| w17 | 1 | -0.067371 | -12.122 |
| w18 | 4 | -0.12895 | -10.686 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.090907 | 9.178 |
| w27 | 7 | -0.035993 | 10.513 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.16797 | 197.063 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.085717 | 21.456 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.128193 | -10.741 |
| w25 | 7 | 0.065436 | 1.559 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.047644 | 26.311 |
| w28 | 1 | -0.099114 | -4.274 |
| w29 | 12 | -0.082283 | -11.607 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.180738 | 11.937 |
| w25 | 8 | 0.114044 | 14.634 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.006585 | 20.685 |
| w16 | 10 | 0.071829 | 289.69 |
| w17 | 9 | -0.017157 | 3.447 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.142784 | -7.354 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.050444 | 1.467 |
| w25 | 11 | 0.190636 | 111.532 |
| w26 | 1 | -0.095149 | -4.691 |
| w27 | 5 | 0.287891 | 75.369 |
| w28 | 1 | -0.150845 | -13.322 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.010915 | -10.005 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.123289 | -1.555 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.186841 | -1.515 |
| w16 | 8 | 0.04133 | 40.253 |
| w17 | 2 | -0.079973 | -9.608 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.085541 | -15.582 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.151664 | -14.442 |
| w25 | 14 | 0.146277 | 59.442 |
| w26 | 3 | -0.000157 | -4.479 |
| w27 | 1 | -0.068239 | -6.994 |
| w28 | 1 | -0.095999 | -6.481 |
| w29 | 10 | -0.116483 | 3.85 |
| w30 | 2 | -0.128169 | -4.158 |
| w31 | 2 | -0.026594 | -7.942 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 8 | -0.023318 | 82.714 |
| w7 | 1 | -0.082677 | -19.637 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.090579 | -14.38 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.022501 | 25.602 |
| w15 | 9 | -0.036637 | 7.066 |
| w16 | 13 | 0.016526 | 39.371 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.104256 | -0.363 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.022471 | -9.928 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.135047 | -8.323 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.055213 | 24.949 |
| w29 | 8 | 0.161081 | 11.44 |
| w30 | 9 | -0.176533 | -4.88 |
| w31 | 2 | 0.039534 | 0.158 |
| w32 | 4 | 0.126838 | 28.565 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | -0.018771 | -12.537 |
| w14 | 3 | -0.05484 | 24.007 |
| w15 | 2 | -0.125915 | -11.437 |
| w16 | 9 | 0.048823 | 24.664 |
| w17 | 1 | -0.077375 | -15.007 |
| w18 | 5 | -0.182412 | -10.145 |
| w19 | 2 | -0.097061 | -7.417 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.131088 | -1.694 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.197802 | -1.088 |
| w25 | 7 | 0.094361 | 33.159 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.017346 | -7.497 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.002147 | 79.39 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.153695 | -10.251 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.040204 | -1.952 |
| w23 | 13 | -0.103018 | -34.01 |
| w24 | 11 | 0.01948 | 19.651 |
| w25 | 8 | -0.027736 | 5.885 |
| w26 | 9 | -0.107 | -11.929 |
| w27 | 11 | -0.104072 | -4.844 |
| w28 | 2 | 0.051206 | 2.024 |
| w29 | 13 | -0.028758 | 30.39 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.023403 | -0.642 |
| w32 | 8 | 0.047738 | 11.07 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 11 | -0.108108 | -22.141 |
| w3 | 2 | 0.001632 | 2.813 |
| w4 | 12 | 0.203013 | 173.634 |
| w5 | 14 | 0.107643 | 51.639 |
| w6 | 10 | 0.027133 | 60.6 |
| w7 | 4 | -0.08366 | 1.03 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.082579 | 23.191 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.116284 | -16.235 |
| w14 | 9 | 0.102702 | 29.108 |
| w15 | 14 | 0.040041 | 25.188 |
| w16 | 11 | 0.078952 | 42.29 |
| w17 | 6 | 0.017333 | -0.391 |
| w18 | 4 | -0.003633 | 4.877 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.215719 | 3.069 |
| w23 | 3 | -0.090965 | 1.367 |
| w24 | 2 | -0.03404 | -9.867 |
| w25 | 9 | 0.130069 | 55.745 |
| w26 | 1 | 0.031614 | 2.264 |
| w27 | 2 | -0.073741 | 5.747 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.052533 | -6.236 |
| w30 | 1 | -0.13343 | -15.496 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.090435 | -1.684 |
| w23 | 1 | -0.112568 | -21.334 |
| w24 | 3 | -0.15056 | -3.48 |
| w25 | 7 | -0.032974 | 1.825 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.172637 | -14.922 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 3611 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 3583 | 0.380 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 28 | 0.376 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 1052 | 0.345 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 1337 | 0.293 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1222 | 0.506 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 1049 | 0.347 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 1334 | 0.290 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 3 | -0.332 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 3 | 1.653 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 1222 | 0.506 % |
