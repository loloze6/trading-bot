# Backtest of 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h

- Plan: `../../../../03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1 (the coin's 4h history is shorter than the plan's warm-up: 2850 bars asked, 1745 before the window); w2 (the coin's 4h history is shorter than the plan's warm-up: 2850 bars asked, 2353 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.132903 | 0.0 |
| w4 | 0 | -0.047284 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | 0.052861 | 0.0 |
| w9 | 0 | 0.053769 | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 81 | 0.012244 | -3.601 |
| w13 | 48 | 0.071809 | 18.039 |
| w14 | 33 | -0.016712 | -13.467 |
| w15 | 7 | 0.006059 | 4.398 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 98 | 0.031803 | 8.579 |
| w19 | 96 | 0.063993 | -5.238 |
| w20 | 43 | 0.073418 | 29.19 |
| w21 | 52 | 0.007779 | -9.307 |
| w22 | 51 | 0.029542 | 4.104 |
| w23 | 82 | 0.044879 | -2.523 |
| w24 | 65 | -0.06071 | -30.887 |
| w25 | 35 | -0.040073 | -17.377 |
| w26 | 23 | -0.05051 | -5.385 |
| w27 | 16 | -0.017626 | -9.647 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | 0.014822 | -2.063 |
| w30 | 24 | 0.000375 | -5.888 |
| w31 | 91 | 0.009688 | 5.198 |
| w32 | 94 | -0.063186 | -16.14 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 20 | 0.04252 | -0.686 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 108 | 0.01601 | 21.997 |
| w19 | 99 | 0.018008 | 6.666 |
| w20 | 15 | 0.148428 | 15.028 |
| w21 | 89 | 0.015523 | -0.289 |
| w22 | 87 | -0.026277 | -21.354 |
| w23 | 40 | 0.116689 | 36.637 |
| w24 | 41 | -0.052633 | -6.894 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.021036 | -5.318 |
| w27 | 25 | 0.033366 | -4.442 |
| w28 | 0 | None | 0.0 |
| w29 | 54 | -0.01515 | -20.144 |
| w30 | 98 | 0.025364 | -0.283 |
| w31 | 103 | 0.022067 | -14.219 |
| w32 | 108 | -0.003664 | -5.007 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.028894 | 0.0 |
| w9 | 0 | 0.075194 | 0.0 |
| w10 | 0 | -0.036094 | 0.0 |
| w11 | 62 | -0.029783 | -9.63 |
| w12 | 31 | 0.112206 | 12.038 |
| w13 | 0 | 0.000161 | 0.0 |
| w14 | 50 | -0.024544 | -6.282 |
| w15 | 46 | -0.047519 | -7.159 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 91 | 0.015527 | -8.074 |
| w19 | 107 | 0.002423 | -13.241 |
| w20 | 24 | 0.10039 | 13.62 |
| w21 | 109 | 0.039083 | 4.542 |
| w22 | 95 | -0.066366 | -22.498 |
| w23 | 80 | -0.028516 | 4.056 |
| w24 | 63 | -0.086851 | -27.551 |
| w25 | 12 | 0.075641 | 6.538 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 39 | -0.019665 | -7.961 |
| w30 | 10 | 0.01527 | 2.148 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.018455 | 6.831 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 81 | -0.034311 | 1.502 |
| w22 | 96 | -0.062311 | -34.958 |
| w23 | 64 | 0.005019 | -5.457 |
| w24 | 38 | -0.047175 | -17.042 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.097316 | 8.462 |
| w27 | 4 | 0.001322 | -2.065 |
| w28 | 0 | None | 0.0 |
| w29 | 63 | 0.002934 | -12.004 |
| w30 | 97 | 0.005702 | -4.29 |
| w31 | 80 | 0.093513 | 23.919 |
| w32 | 52 | -0.028655 | -15.083 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.151502 | 36.867 |
| w21 | 107 | -0.013013 | -9.352 |
| w22 | 51 | -0.045281 | -22.406 |
| w23 | 98 | -0.075903 | -20.713 |
| w24 | 72 | -0.018001 | -24.082 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 57 | 0.010964 | -16.998 |
| w28 | 0 | None | 0.0 |
| w29 | 100 | 0.059698 | -6.543 |
| w30 | 54 | 0.054153 | 14.941 |
| w31 | 60 | -0.04859 | -20.356 |
| w32 | 113 | -0.052793 | -34.493 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.009323 | 3.518 |
| w18 | 105 | 0.044112 | 15.723 |
| w19 | 106 | -0.002671 | 1.036 |
| w20 | 52 | 0.054464 | 14.245 |
| w21 | 41 | 0.036869 | -5.726 |
| w22 | 55 | -0.04242 | -6.353 |
| w23 | 73 | -0.028302 | -1.147 |
| w24 | 54 | -0.03675 | -14.212 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.024209 | -1.085 |
| w28 | 0 | None | 0.0 |
| w29 | 87 | 0.055351 | 4.479 |
| w30 | 116 | 0.054618 | -4.303 |
| w31 | 77 | 0.05484 | -3.389 |
| w32 | 94 | -0.088568 | -18.193 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 117 | -0.007046 | 6.027 |
| w20 | 65 | 0.041722 | 12.055 |
| w21 | 97 | -0.00088 | -19.335 |
| w22 | 100 | -0.033535 | -35.608 |
| w23 | 101 | -0.082225 | -25.622 |
| w24 | 65 | -0.007996 | -18.144 |
| w25 | 0 | None | 0.0 |
| w26 | 30 | -0.021337 | -5.096 |
| w27 | 44 | 0.009607 | -12.624 |
| w28 | 0 | None | 0.0 |
| w29 | 85 | -0.006896 | -17.016 |
| w30 | 30 | 0.111209 | 16.903 |
| w31 | 41 | -0.046568 | -17.843 |
| w32 | 117 | -0.044836 | -29.991 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 18 | -0.019668 | -1.234 |
| w16 | 5 | -0.017696 | -2.892 |
| w17 | 0 | None | 0.0 |
| w18 | 59 | 0.001772 | -12.358 |
| w19 | 122 | -0.012556 | 3.439 |
| w20 | 77 | 0.016302 | -9.07 |
| w21 | 103 | 0.011277 | -10.452 |
| w22 | 98 | -0.065657 | -40.025 |
| w23 | 112 | 0.010352 | -1.528 |
| w24 | 50 | -0.012172 | -16.793 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.045446 | 0.21 |
| w27 | 17 | 0.024125 | -0.05 |
| w28 | 0 | None | 0.0 |
| w29 | 55 | -0.016295 | -20.462 |
| w30 | 34 | 0.130318 | 28.978 |
| w31 | 89 | 0.051496 | 0.012 |
| w32 | 118 | 0.034652 | -14.99 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 22 | -0.050723 | 2.633 |
| w11 | 20 | -0.044071 | -8.088 |
| w12 | 95 | 0.071248 | -3.659 |
| w13 | 31 | 0.005374 | -6.451 |
| w14 | 39 | 0.006408 | -10.031 |
| w15 | 51 | -0.005203 | -9.697 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 108 | 0.029866 | -4.903 |
| w19 | 89 | 0.044667 | -0.283 |
| w20 | 3 | 0.096228 | 16.174 |
| w21 | 59 | -0.020276 | -4.934 |
| w22 | 92 | -0.054169 | -26.161 |
| w23 | 40 | 0.022869 | -5.278 |
| w24 | 21 | -0.019843 | -14.379 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | 0.024271 | -0.01 |
| w27 | 40 | -0.017556 | -20.037 |
| w28 | 0 | None | 0.0 |
| w29 | 58 | 0.011744 | -12.987 |
| w30 | 90 | -0.018193 | -34.015 |
| w31 | 93 | 0.11321 | 14.83 |
| w32 | 56 | 0.079007 | 43.692 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | -0.008149 | 0.0 |
| w11 | 41 | -0.050077 | -10.102 |
| w12 | 84 | 0.039403 | -4.616 |
| w13 | 44 | -0.027501 | 3.897 |
| w14 | 26 | -0.008944 | -7.119 |
| w15 | 3 | 0.015739 | 4.649 |
| w16 | 0 | None | 0.0 |
| w17 | 17 | -0.025819 | -3.897 |
| w18 | 81 | 0.115388 | 31.532 |
| w19 | 102 | 0.069911 | 22.564 |
| w21 | 0 | 0.020158 | 0.0 |
| w22 | 0 | -0.042966 | 0.0 |
| w23 | 0 | -0.021406 | 0.0 |
| w24 | 25 | -0.029155 | -4.151 |
| w25 | 37 | -0.025338 | -18.461 |
| w26 | 18 | 0.033869 | 4.284 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 58 | 0.004045 | -6.496 |
| w30 | 91 | 0.038233 | 15.819 |
| w31 | 12 | 0.140745 | 29.96 |
| w32 | 112 | -0.049001 | -14.871 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.007813 | 0.0 |
| w2 | 9 | -0.036696 | -0.384 |
| w3 | 41 | 0.00646 | -9.86 |
| w4 | 2 | 0.05923 | 0.252 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 76 | 0.015284 | -15.798 |
| w9 | 64 | 0.100818 | 71.066 |
| w10 | 14 | -0.01926 | -4.054 |
| w11 | 2 | -0.017966 | -2.35 |
| w12 | 43 | 0.046569 | -1.614 |
| w13 | 45 | 0.087092 | 25.094 |
| w14 | 28 | -0.008694 | -8.792 |
| w15 | 51 | -0.060356 | -16.506 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 87 | -0.027776 | -4.898 |
| w19 | 93 | 0.039324 | -4.53 |
| w20 | 39 | 0.098478 | 17.379 |
| w21 | 68 | 0.013135 | -0.248 |
| w22 | 49 | 0.025164 | 0.624 |
| w23 | 58 | -0.034076 | 2.768 |
| w24 | 54 | -0.008894 | -13.901 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 37 | -0.090728 | -13.701 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | -0.028218 | -12.775 |
| w30 | 67 | 0.079192 | 4.758 |
| w31 | 0 | None | 0.0 |
| w32 | 42 | -0.089797 | -23.178 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 34 | -0.025036 | -1.123 |
| w23 | 74 | -0.038089 | -15.141 |
| w24 | 55 | -0.043683 | -19.928 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.046119 | 5.642 |
| w27 | 83 | -0.046248 | -32.418 |
| w28 | 0 | None | 0.0 |
| w29 | 102 | 0.021185 | -8.966 |
| w30 | 58 | 0.038663 | 9.774 |
| w31 | 59 | 0.006934 | -23.488 |
| w32 | 23 | -0.001699 | -13.101 |


## The regime (common/regime.md, A regime's measures)

28733 coin-days, 3002 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 71 of 442 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.8 % | 186 | 35.0 | 47.6 | 515 | -0.129 % |
| choppy | 26.0 % | 277 | 23.0 | 27.0 | 803 | -0.316 % |
| falling | 43.1 % | 215 | 48.0 | 57.6 | 1684 | -0.151 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 421 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.6 % | 213 | 71.0 | 67.0 | 2989 | -0.192 % |
| agitated | 31.7 % | 187 | 37.0 | 48.7 | 0 | - |
| unknown | 18.7 % | 257 | 20.0 | 20.9 | 13 | -0.027 % |

**Regime**: false changes 88 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.6 % | 105 | 16.0 | 26.2 | 512 | -0.127 % |
| rising agitated | 15.5 % | 113 | 27.0 | 39.3 | 0 | - |
| choppy calm | 14.0 % | 166 | 21.0 | 24.1 | 798 | -0.312 % |
| choppy agitated | 7.4 % | 111 | 19.0 | 19.2 | 0 | - |
| falling calm | 26.1 % | 168 | 28.5 | 44.7 | 1679 | -0.155 % |
| falling agitated | 8.8 % | 99 | 16.0 | 25.5 | 0 | - |
| unknown | 18.7 % | 257 | 20.0 | 20.9 | 13 | -0.027 % |
