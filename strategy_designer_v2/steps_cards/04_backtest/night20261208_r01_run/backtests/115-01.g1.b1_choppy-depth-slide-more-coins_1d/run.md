# Backtest of 115-01.g1.b1_choppy-depth-slide-more-coins_1d

- Plan: `../../../../03_test_plan/night20261208_r01_run/plans/115-01.g1.b1_choppy-depth-slide-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 15 | -0.115425 | -18.975 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.070222 | -2.428 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.046639 | -3.989 |
| w13 | 11 | 0.080768 | 46.797 |
| w14 | 6 | -0.133023 | -4.816 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.054207 | -5.585 |
| w18 | 12 | -0.079123 | -19.266 |
| w19 | 9 | -0.000778 | 7.04 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.070722 | 2.371 |
| w23 | 4 | -0.025796 | -1.819 |
| w24 | 8 | 0.030252 | -3.935 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.150018 | -21.199 |
| w27 | 28 | -0.058394 | -41.278 |
| w28 | 15 | -0.16581 | -16.088 |
| w29 | 0 | -0.069846 | 0.0 |
| w30 | 14 | 0.141553 | 39.358 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.04226 | -0.337 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | -0.042231 | -15.863 |
| w18 | 17 | -0.129823 | -23.016 |
| w19 | 15 | 0.088408 | 7.359 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | 0.03631 | -9.943 |
| w23 | 2 | 0.012174 | 5.36 |
| w24 | 6 | -0.092282 | -7.402 |
| w25 | 2 | -0.021089 | -2.722 |
| w26 | 17 | -0.108746 | 11.283 |
| w27 | 5 | -0.134351 | -25.995 |
| w28 | 12 | -0.016209 | 6.309 |
| w29 | 7 | -0.062747 | -1.383 |
| w30 | 16 | -0.043598 | 5.14 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 20 | -0.161737 | -36.936 |
| w7 | 11 | -0.081117 | -8.151 |
| w8 | 9 | 0.029082 | 6.677 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.067689 | 9.425 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.084823 | 0.474 |
| w14 | 8 | -0.177783 | -15.76 |
| w15 | 41 | -0.215039 | -34.442 |
| w16 | 12 | -0.017497 | -28.679 |
| w17 | 11 | -0.117018 | -16.865 |
| w18 | 20 | 0.039086 | -31.096 |
| w19 | 14 | 0.174792 | 43.432 |
| w20 | 5 | -0.008292 | 0.364 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.083242 | 0.006 |
| w25 | 15 | 0.043042 | 11.425 |
| w26 | 7 | 0.115996 | 19.436 |
| w27 | 13 | -0.00144 | -28.207 |
| w28 | 7 | 0.014594 | 3.247 |
| w29 | 35 | -0.056167 | -27.842 |
| w30 | 2 | -0.02203 | -3.035 |
| w31 | 19 | -0.089207 | -21.109 |
| w32 | 14 | -0.096494 | -32.649 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.100385 | 27.273 |
| w22 | 4 | -0.179236 | -21.827 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.011547 | -18.344 |
| w25 | 5 | 0.006155 | 4.229 |
| w26 | 3 | -0.048379 | -0.934 |
| w27 | 8 | 0.038652 | -3.253 |
| w28 | 16 | -0.046371 | 1.351 |
| w29 | 17 | -0.132879 | -3.669 |
| w30 | 12 | -0.027359 | 15.21 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.205911 | -43.028 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.041706 | -3.213 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.10277 | -27.396 |
| w23 | 14 | -0.04218 | 1.279 |
| w24 | 7 | -0.023989 | -7.548 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.023143 | 8.131 |
| w27 | 5 | -0.192004 | -17.107 |
| w28 | 3 | 0.078409 | 19.269 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.05803 | 14.095 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.024675 | 2.12 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.049705 | -9.26 |
| w18 | 6 | -0.039498 | 4.067 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.009798 | -3.747 |
| w22 | 23 | -0.044021 | -14.413 |
| w23 | 12 | 0.113868 | 26.987 |
| w24 | 10 | -0.081049 | -19.619 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.050148 | 8.465 |
| w27 | 11 | -0.043995 | -62.318 |
| w28 | 10 | -0.070644 | 2.502 |
| w29 | 19 | -0.052414 | -7.275 |
| w30 | 4 | -0.035954 | 3.107 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.002226 | 0.233 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.097707 | 14.208 |
| w14 | 2 | -0.0569 | -2.243 |
| w15 | 15 | -0.200248 | -42.935 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.032835 | -11.027 |
| w18 | 7 | 0.109958 | 40.214 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.117649 | 8.058 |
| w23 | 7 | 0.045851 | 12.996 |
| w24 | 3 | -0.085371 | -7.289 |
| w25 | 3 | -0.018082 | -2.144 |
| w26 | 6 | -0.012877 | -1.646 |
| w27 | 2 | -0.098352 | -2.447 |
| w28 | 10 | -0.286944 | -55.193 |
| w29 | 23 | -0.010097 | -3.204 |
| w30 | 6 | -0.065898 | -0.47 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.011224 | 0.74 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 10 | -0.04983 | -3.642 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.057785 | -0.735 |
| w11 | 2 | 0.038993 | 2.179 |
| w12 | 9 | 0.016135 | 10.796 |
| w13 | 9 | 0.020634 | -5.156 |
| w14 | 6 | -0.150676 | -1.374 |
| w15 | 21 | -0.046244 | -32.904 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.041732 | -5.018 |
| w18 | 12 | 0.1784 | 56.771 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.134448 | -20.788 |
| w23 | 12 | 0.029927 | -1.303 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.003195 | -11.971 |
| w26 | 16 | -0.05673 | 0.89 |
| w27 | 7 | -0.181553 | -22.705 |
| w28 | 3 | 0.056492 | 11.688 |
| w29 | 18 | -0.097141 | -20.439 |
| w30 | 16 | -0.179404 | -28.084 |
| w31 | 16 | -0.049352 | -0.04 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.077155 | -11.136 |
| w2 | 18 | -0.118516 | -11.902 |
| w3 | 20 | -0.017633 | -6.49 |
| w4 | 35 | 0.076086 | -50.797 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.020744 | -0.873 |
| w8 | 10 | 0.076434 | 11.291 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.097613 | -9.195 |
| w11 | 3 | 0.072991 | 10.927 |
| w12 | 2 | -0.049922 | -4.599 |
| w13 | 9 | 0.087117 | 27.955 |
| w14 | 5 | -0.106171 | -12.356 |
| w15 | 15 | 0.069946 | -10.64 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.023786 | -1.211 |
| w18 | 11 | 0.026509 | 4.675 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.130974 | -14.176 |
| w22 | 8 | -0.195702 | -26.738 |
| w23 | 28 | -0.096922 | -25.378 |
| w24 | 6 | -0.012251 | -5.939 |
| w25 | 29 | -0.069222 | -32.808 |
| w26 | 6 | -0.003595 | 2.462 |
| w27 | 17 | -0.081814 | -46.295 |
| w28 | 1 | 0.000366 | 1.485 |
| w29 | 14 | -0.019473 | -12.236 |
| w30 | 20 | -0.081853 | -9.408 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.042359 | 3.349 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.047367 | 9.272 |
| w8 | 9 | 0.076404 | 13.135 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.081448 | -1.582 |
| w11 | 9 | -0.051024 | -37.535 |
| w12 | 11 | -0.051516 | 11.363 |
| w13 | 10 | 0.025047 | 1.235 |
| w14 | 11 | -0.195047 | -11.432 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | -0.120656 | -22.132 |
| w18 | 18 | 0.013651 | 24.527 |
| w19 | 17 | 0.046388 | 9.59 |
| w20 | 16 | 0.066593 | 13.156 |
| w21 | 6 | -0.039226 | -4.441 |
| w22 | 18 | -0.077629 | -15.012 |
| w23 | 21 | 0.114366 | 32.621 |
| w24 | 15 | -0.004483 | -7.768 |
| w25 | 16 | -0.133535 | -15.423 |
| w26 | 5 | -0.262889 | -11.646 |
| w27 | 31 | -0.143274 | -41.614 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.068918 | -14.9 |
| w30 | 17 | -0.133252 | -30.444 |
| w31 | 18 | -0.061436 | -13.183 |
| w32 | 22 | -0.066826 | -16.994 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.002592 | -14.527 |
| w23 | 3 | -0.012142 | 5.83 |
| w24 | 6 | -0.196562 | -8.781 |
| w25 | 1 | None | -0.076 |
| w26 | 23 | -0.049784 | 7.955 |
| w27 | 6 | -0.094773 | -16.623 |
| w28 | 3 | 0.014865 | 7.949 |
| w29 | 15 | -0.159903 | -6.893 |
| w30 | 1 | -0.004791 | 6.308 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 15 | -0.189024 | -14.115 |
| w18 | 13 | -0.036124 | -6.256 |
| w19 | 3 | 0.002996 | 12.907 |
| w20 | 24 | -0.075661 | -6.995 |
| w21 | 2 | 0.067152 | -2.796 |
| w22 | 23 | -0.174854 | -45.624 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.100171 | -11.386 |
| w26 | 22 | -0.055163 | -35.935 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.017146 | 1.152 |
| w31 | 7 | 0.135594 | 12.389 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31043 coin-days, 6884 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 462 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.6 % | 217 | 35.0 | 49.5 | 520 | -0.178 % |
| choppy | 22.8 % | 282 | 21.5 | 25.0 | 6000 | -0.155 % |
| falling | 42.6 % | 218 | 57.5 | 60.7 | 364 | 0.132 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 439 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 229 | 61.0 | 60.6 | 3068 | -0.090 % |
| agitated | 31.5 % | 190 | 43.0 | 51.5 | 2117 | -0.176 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1699 | -0.194 % |

**Regime**: false changes 76 of 783 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.0 % | 116 | 20.0 | 29.4 | 239 | -0.074 % |
| rising agitated | 15.3 % | 121 | 28.0 | 39.3 | 124 | 0.037 % |
| choppy calm | 10.5 % | 156 | 19.0 | 21.0 | 2677 | -0.112 % |
| choppy agitated | 6.7 % | 109 | 19.0 | 19.1 | 1853 | -0.202 % |
| falling calm | 23.2 % | 163 | 28.0 | 44.2 | 152 | 0.273 % |
| falling agitated | 9.5 % | 98 | 28.5 | 30.2 | 140 | -0.016 % |
| unknown | 23.7 % | 275 | 19.0 | 26.8 | 1699 | -0.194 % |
