# Backtest of 133-03.g1.g2_calm-day-turn-move-reverses_1h

- Plan: `../../../../03_test_plan/n1217_hour_run/plans/133-03.g1.g2_calm-day-turn-move-reverses_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 2967 before the window); w2 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 4248 before the window); w3 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 5740 before the window); w4 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 6761 before the window); w5 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 8664 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | 0.021661 | 0.0 |
| w7 | 0 | 0.00558 | 0.0 |
| w8 | 0 | 0.028675 | 0.0 |
| w9 | 0 | -0.0056 | 0.0 |
| w10 | 0 | 0.007197 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 140 | 0.05988 | -0.834 |
| w13 | 103 | 0.030018 | 18.859 |
| w14 | 103 | 0.02079 | 12.591 |
| w15 | 8 | 0.020215 | -0.1 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 174 | 0.00768 | 7.813 |
| w19 | 183 | 0.02344 | -17.037 |
| w20 | 64 | 0.027232 | 4.836 |
| w21 | 179 | 0.026116 | 2.808 |
| w22 | 122 | -0.042782 | -12.795 |
| w23 | 161 | -0.000596 | -3.553 |
| w24 | 148 | 0.018428 | 1.597 |
| w25 | 102 | 0.006302 | -18.508 |
| w26 | 50 | -0.03695 | -14.308 |
| w27 | 6 | 0.014551 | -8.57 |
| w28 | 0 | None | 0.0 |
| w29 | 115 | 0.00245 | -1.699 |
| w30 | 56 | -0.035375 | -20.717 |
| w31 | 137 | 0.003155 | -14.41 |
| w32 | 189 | 0.031572 | -14.786 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | -0.009513 | -7.488 |
| w15 | 47 | -0.044885 | -15.211 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 172 | -0.029047 | -8.076 |
| w19 | 192 | 0.000551 | -7.335 |
| w20 | 22 | 0.028038 | -4.675 |
| w21 | 178 | 0.019459 | -4.347 |
| w22 | 179 | -0.057406 | -34.451 |
| w23 | 92 | 0.008267 | -29.092 |
| w24 | 106 | 0.012535 | -16.286 |
| w25 | 0 | None | 0.0 |
| w26 | 51 | -0.041164 | -10.42 |
| w27 | 106 | -0.024952 | -39.578 |
| w28 | 0 | None | 0.0 |
| w29 | 114 | -0.031894 | -14.12 |
| w30 | 153 | -0.02071 | -20.413 |
| w31 | 128 | 0.007524 | -21.686 |
| w32 | 173 | -0.012304 | -36.589 |

- XMRUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked); w8 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10580 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | -0.009858 | 0.0 |
| w10 | 0 | -0.022857 | 0.0 |
| w11 | 108 | 0.054837 | -7.04 |
| w12 | 111 | 0.047749 | 14.782 |
| w13 | 63 | -0.001675 | 12.965 |
| w14 | 90 | 0.013207 | 9.619 |
| w15 | 71 | -0.014356 | -6.992 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 165 | -0.006783 | -21.296 |
| w19 | 185 | 0.027117 | -16.649 |
| w20 | 10 | -0.001714 | 1.603 |
| w21 | 182 | 0.022448 | 2.635 |
| w22 | 200 | -0.029778 | -21.277 |
| w23 | 180 | 0.001855 | -17.137 |
| w24 | 196 | -0.001947 | 0.972 |
| w25 | 4 | -0.010408 | -0.408 |
| w26 | 0 | None | 0.0 |
| w27 | 92 | 0.036826 | 12.621 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.013382 | 15.726 |
| w30 | 62 | 0.007886 | -0.066 |
| w31 | 0 | None | 0.0 |
| w32 | 116 | 0.009068 | 2.366 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 82 | 0.040049 | 5.874 |
| w21 | 151 | 0.026093 | 20.486 |
| w22 | 119 | 0.019171 | -4.491 |
| w23 | 155 | 0.013771 | -11.627 |
| w24 | 165 | 0.038029 | 10.731 |
| w25 | 9 | -0.004653 | -0.474 |
| w26 | 0 | None | 0.0 |
| w27 | 36 | 0.036671 | -10.709 |
| w28 | 0 | None | 0.0 |
| w29 | 170 | 0.003401 | -12.495 |
| w30 | 153 | -0.044603 | -26.451 |
| w31 | 186 | 0.011358 | -28.097 |
| w32 | 174 | 0.005286 | -23.017 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 18 | 0.024547 | -3.051 |
| w21 | 183 | 0.03 | -8.182 |
| w22 | 29 | -0.010041 | -13.615 |
| w23 | 137 | -0.01662 | -2.072 |
| w24 | 192 | 0.028378 | -4.922 |
| w25 | 4 | 0.022752 | 0.529 |
| w26 | 46 | -0.03419 | -4.953 |
| w27 | 147 | 0.01339 | -16.258 |
| w28 | 0 | None | 0.0 |
| w29 | 156 | -0.006298 | -16.007 |
| w30 | 63 | -0.004558 | -16.36 |
| w31 | 67 | 0.009337 | -8.578 |
| w32 | 66 | 0.038703 | -18.051 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 9315 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 177 | 0.01102 | 43.728 |
| w19 | 182 | -0.005225 | -23.619 |
| w20 | 66 | 0.015107 | 3.182 |
| w21 | 103 | -0.027029 | 13.922 |
| w22 | 96 | 5.8e-05 | -5.88 |
| w23 | 166 | -0.018472 | 9.456 |
| w24 | 193 | 0.01444 | 4.468 |
| w25 | 0 | -0.020781 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.008822 | 0.624 |
| w28 | 0 | None | 0.0 |
| w29 | 178 | -0.0048 | -9.141 |
| w30 | 180 | -0.011875 | -27.503 |
| w31 | 151 | -0.039464 | -30.154 |
| w32 | 190 | 0.00986 | -20.511 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 156 | 0.002427 | -10.956 |
| w24 | 101 | 0.001236 | 7.832 |
| w25 | 0 | None | 0.0 |
| w26 | 95 | -0.040712 | -10.972 |
| w27 | 159 | 0.015737 | -15.579 |
| w28 | 0 | None | 0.0 |
| w29 | 100 | 0.007922 | 6.738 |
| w30 | 119 | 0.016655 | -9.573 |
| w31 | 185 | -0.030184 | -25.083 |
| w32 | 179 | 0.017289 | -16.154 |

- ATOMUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked); w15 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10880 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 22 | -0.01817 | -1.353 |
| w17 | 0 | None | 0.0 |
| w18 | 109 | 0.022093 | 1.939 |
| w19 | 168 | -0.014105 | -12.22 |
| w20 | 70 | 0.013213 | -8.377 |
| w21 | 176 | 0.035151 | 15.552 |
| w22 | 182 | -0.028608 | -15.01 |
| w23 | 182 | 0.011236 | -14.674 |
| w24 | 118 | -0.02491 | -15.953 |
| w25 | 0 | None | 0.0 |
| w26 | 53 | -0.065293 | -20.59 |
| w27 | 129 | -0.019411 | -32.221 |
| w28 | 0 | None | 0.0 |
| w29 | 137 | 0.001052 | -12.092 |
| w30 | 134 | -0.014463 | -23.328 |
| w31 | 102 | 0.005618 | -25.647 |
| w32 | 187 | -0.014449 | -27.114 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 40 | -0.066818 | -14.039 |
| w27 | 138 | -0.014574 | -16.326 |
| w28 | 0 | None | 0.0 |
| w29 | 156 | -0.03588 | -15.293 |
| w30 | 119 | 0.000446 | -15.944 |
| w31 | 148 | -0.005841 | -18.559 |
| w32 | 52 | -0.003402 | -5.156 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.043275 | -3.553 |
| w21 | 182 | 0.031685 | 3.573 |
| w22 | 81 | 0.021651 | -3.528 |
| w23 | 122 | -0.007922 | -1.709 |
| w24 | 179 | 0.002255 | -3.351 |
| w25 | 0 | None | 0.0 |
| w26 | 45 | -0.044783 | -12.37 |
| w27 | 124 | 0.012041 | -23.902 |
| w28 | 0 | None | 0.0 |
| w29 | 182 | -0.02906 | -17.686 |
| w30 | 113 | -0.056883 | -25.847 |
| w31 | 136 | 0.006672 | -16.923 |
| w32 | 195 | 0.010943 | -19.649 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | -0.028017 | 0.0 |
| w11 | 82 | -0.029235 | 27.95 |
| w12 | 164 | 0.038114 | 25.599 |
| w13 | 80 | 0.026389 | 9.276 |
| w14 | 44 | 0.035504 | -0.994 |
| w15 | 5 | -0.004081 | -6.322 |
| w16 | 0 | None | 0.0 |
| w17 | 49 | -0.008113 | 2.743 |
| w18 | 176 | 0.003036 | 8.907 |
| w19 | 181 | 0.002624 | -28.773 |
| w21 | 0 | 0.055985 | 0.0 |
| w22 | 0 | 0.006808 | 0.0 |
| w23 | 0 | 0.012643 | 0.0 |
| w24 | 84 | 0.041988 | 4.538 |
| w25 | 94 | 0.034519 | -6.89 |
| w26 | 45 | -0.069409 | -14.158 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 111 | -0.029444 | -1.96 |
| w30 | 187 | -0.012659 | -23.913 |
| w31 | 29 | -0.049865 | -9.229 |
| w32 | 178 | 0.013925 | -36.359 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 176 | -0.008604 | -24.277 |
| w19 | 182 | 0.002755 | -32.884 |
| w20 | 22 | -0.021364 | -9.076 |
| w21 | 194 | 0.032982 | -16.079 |
| w22 | 133 | -0.049813 | -11.189 |
| w23 | 111 | -0.031527 | -6.12 |
| w24 | 193 | 0.001341 | -15.767 |
| w25 | 154 | 0.015914 | -4.537 |
| w26 | 147 | -0.009354 | -30.054 |
| w27 | 102 | 0.001527 | -15.355 |
| w28 | 0 | None | 0.0 |
| w29 | 103 | -0.021423 | -7.172 |
| w30 | 190 | -0.001409 | -19.526 |
| w31 | 186 | 0.027716 | -14.489 |
| w32 | 196 | 0.009193 | -17.832 |


## The regime (common/regime.md, A regime's measures)

23865 coin-days, 10115 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 393 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 27.4 % | 161 | 29.0 | 40.6 | 1725 | -0.122 % |
| choppy | 28.2 % | 243 | 24.0 | 27.7 | 2965 | -0.076 % |
| falling | 44.4 % | 185 | 54.0 | 57.3 | 5425 | -0.163 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 16 of 303 changes (5 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 55.6 % | 186 | 73.0 | 71.4 | 10115 | -0.131 % |
| agitated | 28.7 % | 135 | 39.0 | 50.8 | 0 | - |
| unknown | 15.6 % | 178 | 20.0 | 21.0 | 0 | - |

**Regime**: false changes 60 of 621 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 83 | 21.0 | 28.0 | 1725 | -0.122 % |
| rising agitated | 13.2 % | 85 | 26.0 | 37.0 | 0 | - |
| choppy calm | 16.1 % | 157 | 22.0 | 24.4 | 2965 | -0.076 % |
| choppy agitated | 7.4 % | 84 | 20.0 | 21.1 | 0 | - |
| falling calm | 29.8 % | 162 | 29.0 | 43.9 | 5425 | -0.163 % |
| falling agitated | 8.1 % | 68 | 24.5 | 28.6 | 0 | - |
| unknown | 15.6 % | 178 | 20.0 | 21.0 | 0 | - |
