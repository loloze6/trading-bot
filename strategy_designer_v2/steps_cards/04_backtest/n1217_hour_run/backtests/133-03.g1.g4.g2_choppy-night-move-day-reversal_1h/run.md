# Backtest of 133-03.g1.g4.g2_choppy-night-move-day-reversal_1h

- Plan: `../../../../03_test_plan/n1217_hour_run/plans/133-03.g1.g4.g2_choppy-night-move-day-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 5280 bars asked, 2967 before the window); w2 (the coin's 1h history is shorter than the plan's warm-up: 5280 bars asked, 4248 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.036771 | 0.0 |
| w4 | 0 | 0.091269 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | -0.007779 | 0.0 |
| w8 | 0 | -0.003109 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 75 | 0.013026 | 16.602 |
| w11 | 37 | 0.003016 | 0.49 |
| w12 | 8 | -0.000158 | -0.76 |
| w13 | 127 | 0.046936 | -7.641 |
| w14 | 56 | 0.016403 | -8.087 |
| w15 | 168 | 0.010446 | 16.357 |
| w16 | 0 | None | 0.0 |
| w17 | 85 | 0.013423 | 0.836 |
| w18 | 195 | 0.019507 | -22.176 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 86 | -0.033341 | -18.512 |
| w22 | 57 | 0.005008 | -4.108 |
| w23 | 227 | 0.013136 | -30.84 |
| w24 | 56 | -0.012259 | -6.351 |
| w25 | 210 | 0.00446 | 12.94 |
| w26 | 114 | -0.041391 | -29.171 |
| w27 | 105 | -0.030069 | -19.37 |
| w28 | 86 | 0.012127 | 17.879 |
| w29 | 143 | 0.007338 | 35.213 |
| w30 | 121 | 0.01157 | -23.386 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.015767 | 8.756 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 129 | 0.015938 | 52.888 |
| w14 | 36 | -0.004917 | 6.928 |
| w15 | 127 | 0.020713 | 4.758 |
| w16 | 0 | None | 0.0 |
| w17 | 54 | -0.009584 | 5.39 |
| w18 | 62 | -0.013505 | -6.48 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 184 | 0.034485 | 28.123 |
| w23 | 107 | -0.015668 | -24.689 |
| w24 | 53 | 0.012757 | -9.987 |
| w25 | 45 | 0.0277 | 12.469 |
| w26 | 32 | -0.00675 | 1.81 |
| w27 | 62 | -0.052409 | -37.089 |
| w28 | 117 | 0.026161 | 0.922 |
| w29 | 199 | -0.003659 | 66.201 |
| w30 | 48 | 0.049155 | -1.484 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.033477 | 10.987 |

- XMRUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked); w6 (the coin's 1h history is shorter than the plan's warm-up: 5280 bars asked, 4840 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | 0.005796 | 0.0 |
| w8 | 0 | -0.014066 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 68 | 0.009399 | -4.838 |
| w11 | 63 | -0.053982 | -8.911 |
| w12 | 82 | 0.000263 | 0.38 |
| w13 | 152 | 0.013048 | -16.582 |
| w14 | 115 | 0.003082 | 4.079 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 180 | 0.033848 | 54.65 |
| w18 | 252 | 0.016614 | -15.419 |
| w19 | 126 | -0.00564 | -17.642 |
| w20 | 129 | -0.003376 | -23.678 |
| w21 | 127 | 0.001378 | 44.719 |
| w22 | 234 | -0.008389 | 14.645 |
| w23 | 234 | 0.043921 | 0.196 |
| w24 | 95 | 0.005288 | 11.547 |
| w25 | 136 | 0.031732 | 20.899 |
| w26 | 174 | -0.033826 | -13.35 |
| w27 | 205 | 0.018788 | -29.847 |
| w28 | 52 | -0.011039 | 0.956 |
| w29 | 60 | 0.015754 | 5.736 |
| w30 | 167 | 0.004124 | 0.397 |
| w31 | 150 | 0.036476 | -0.061 |
| w32 | 220 | 0.016322 | -29.739 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 127 | 0.031009 | 22.274 |
| w18 | 128 | 0.043299 | -10.957 |
| w19 | 89 | -0.01488 | 10.84 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 163 | 0.021499 | 4.101 |
| w23 | 129 | 0.011071 | -16.667 |
| w24 | 70 | 0.008679 | -6.48 |
| w25 | 163 | 0.017137 | -13.021 |
| w26 | 5 | 0.005851 | -0.566 |
| w27 | 54 | 0.014078 | -23.58 |
| w28 | 187 | 0.016067 | -0.687 |
| w29 | 142 | 0.040203 | -26.834 |
| w30 | 93 | 0.012538 | -13.279 |
| w31 | 0 | None | 0.0 |
| w32 | 51 | -0.034634 | -23.613 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 85 | 0.001509 | -20.605 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 157 | 0.019933 | 12.171 |
| w23 | 54 | 0.011797 | -4.872 |
| w24 | 64 | 0.030203 | 8.271 |
| w25 | 40 | 0.001973 | 4.807 |
| w26 | 109 | -0.015081 | -8.711 |
| w27 | 92 | 0.038276 | 18.323 |
| w28 | 76 | -0.086517 | 8.629 |
| w29 | 0 | None | 0.0 |
| w30 | 115 | 0.029263 | -4.109 |
| w31 | 0 | None | 0.0 |
| w32 | 51 | 0.005998 | -1.98 |

- DOGEUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked); w15 (the coin's 1h history is shorter than the plan's warm-up: 5280 bars asked, 3982 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 63 | -0.007619 | 8.549 |
| w18 | 201 | 0.018209 | -12.728 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 115 | 0.012118 | 25.135 |
| w22 | 203 | 0.001967 | 96.749 |
| w23 | 138 | 0.048107 | 7.42 |
| w24 | 83 | 0.027645 | -18.049 |
| w25 | 0 | None | 0.0 |
| w26 | 108 | -0.050152 | 6.774 |
| w27 | 54 | -0.016465 | -26.326 |
| w28 | 97 | 0.019594 | -5.082 |
| w29 | 94 | -0.041413 | -3.004 |
| w30 | 92 | -0.023626 | -7.306 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | 0.025949 | 1.173 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 193 | 0.020777 | 84.345 |
| w23 | 92 | 0.016772 | -0.22 |
| w24 | 52 | -0.019934 | -12.158 |
| w25 | 42 | 0.018183 | 10.547 |
| w26 | 125 | 0.013646 | -0.774 |
| w27 | 53 | 0.004499 | -5.652 |
| w28 | 43 | -0.043401 | 0.977 |
| w29 | 102 | -0.006593 | 29.194 |
| w30 | 59 | 0.061959 | 11.952 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | 0.014636 | 4.508 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 67 | 0.030335 | -29.639 |
| w14 | 49 | 0.021406 | 27.593 |
| w15 | 56 | 0.024538 | 27.031 |
| w16 | 36 | -0.004269 | -6.733 |
| w17 | 122 | 0.020719 | 70.485 |
| w18 | 70 | 0.013216 | -18.3 |
| w19 | 229 | 0.006651 | -5.619 |
| w20 | 0 | None | 0.0 |
| w21 | 168 | -0.005864 | -11.328 |
| w22 | 194 | 0.039797 | 3.432 |
| w23 | 51 | 0.026707 | -6.066 |
| w24 | 81 | 0.033158 | 0.658 |
| w25 | 46 | 0.036004 | 7.732 |
| w26 | 5 | 0.00438 | -2.678 |
| w27 | 80 | -0.000794 | -10.543 |
| w28 | 98 | -0.021161 | -13.441 |
| w29 | 134 | -0.007083 | 32.756 |
| w30 | 104 | 0.00887 | -36.109 |
| w31 | 0 | None | 0.0 |
| w32 | 140 | 0.038943 | -13.309 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | 0.02171 | 7.673 |
| w24 | 68 | -0.015093 | -9.939 |
| w25 | 0 | None | 0.0 |
| w26 | 141 | -0.003571 | 2.138 |
| w27 | 140 | 0.007709 | -6.701 |
| w28 | 93 | 0.005788 | 11.266 |
| w29 | 104 | 0.011829 | 7.191 |
| w30 | 197 | 0.020349 | -23.157 |
| w31 | 0 | None | 0.0 |
| w32 | 151 | -0.010988 | -5.279 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 119 | -0.029145 | -7.85 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 71 | 0.043869 | 30.119 |
| w23 | 135 | -0.004375 | -10.851 |
| w24 | 61 | 0.010731 | -6.583 |
| w25 | 0 | None | 0.0 |
| w26 | 55 | -0.03041 | -6.143 |
| w27 | 101 | -0.021249 | -2.597 |
| w28 | 109 | -0.004585 | 2.89 |
| w29 | 48 | 0.009178 | 4.057 |
| w30 | 82 | 0.003217 | -31.436 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | 0.012152 | 0.0 |
| w8 | 0 | 0.000273 | 0.0 |
| w9 | 169 | 0.008098 | 32.75 |
| w10 | 29 | 0.025735 | 5.686 |
| w11 | 90 | -0.006535 | -1.39 |
| w12 | 0 | None | 0.0 |
| w13 | 97 | 0.025627 | -21.958 |
| w14 | 139 | -0.016804 | 12.768 |
| w15 | 19 | 0.036628 | -5.749 |
| w16 | 118 | 0.02016 | -22.46 |
| w17 | 109 | 0.041549 | -30.572 |
| w18 | 200 | -0.00607 | -19.77 |
| w19 | 84 | -0.018174 | -16.949 |
| w21 | 30 | -0.025971 | -5.034 |
| w22 | 226 | 0.019269 | 14.203 |
| w23 | 36 | 0.018054 | -4.57 |
| w24 | 184 | 0.008112 | -8.33 |
| w25 | 236 | 0.030878 | 30.02 |
| w26 | 114 | -0.000203 | 5.632 |
| w27 | 225 | -0.019361 | -37.086 |
| w28 | 51 | 0.014841 | 7.199 |
| w29 | 101 | 0.016468 | -6.511 |
| w30 | 91 | -0.009399 | 9.763 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.068438 | -21.615 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 30 | -0.002486 | 3.766 |
| w17 | 162 | -0.003516 | -11.784 |
| w18 | 136 | 0.004281 | -14.61 |
| w19 | 15 | 0.006117 | -4.048 |
| w20 | 292 | 0.001717 | 36.004 |
| w21 | 19 | 0.016572 | 4.177 |
| w22 | 149 | 0.036133 | -7.125 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 46 | 0.016657 | 5.99 |
| w26 | 190 | -0.041496 | 52.551 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 53 | 0.015365 | -1.979 |
| w31 | 115 | 0.04268 | -7.568 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27266 coin-days, 6966 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 72 of 447 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 27.7 % | 183 | 29.0 | 41.2 | 94 | -0.085 % |
| choppy | 28.3 % | 277 | 24.0 | 27.9 | 6773 | 0.015 % |
| falling | 44.0 % | 211 | 51.0 | 56.8 | 99 | -0.211 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 19 of 328 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.6 % | 198 | 73.0 | 69.6 | 3750 | -0.020 % |
| agitated | 25.5 % | 141 | 38.0 | 49.4 | 1669 | 0.084 % |
| unknown | 23.9 % | 213 | 20.0 | 30.6 | 1547 | 0.004 % |

**Regime**: false changes 62 of 656 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.9 % | 91 | 21.0 | 26.6 | 41 | 0.031 % |
| rising agitated | 11.7 % | 87 | 26.0 | 36.7 | 18 | -0.142 % |
| choppy calm | 14.6 % | 163 | 22.0 | 24.4 | 3662 | -0.017 % |
| choppy agitated | 6.6 % | 87 | 20.0 | 20.5 | 1622 | 0.092 % |
| falling calm | 27.1 % | 168 | 29.0 | 44.0 | 47 | -0.256 % |
| falling agitated | 7.3 % | 71 | 23.0 | 28.0 | 29 | -0.228 % |
| unknown | 23.9 % | 213 | 20.0 | 30.6 | 1547 | 0.004 % |
