# Backtest of 133-08.g1.b1_choppy-weekly-lead-more-coins_1d

- Plan: `../../../../03_test_plan/n1218_strongweak_run/plans/133-08.g1.b1_choppy-weekly-lead-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.017186 | -4.844 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 13 | 0.018598 | -0.719 |
| w8 | 12 | 0.082106 | 3.808 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | 0.02792 | 11.926 |
| w11 | 9 | 0.022876 | -0.385 |
| w12 | 2 | -0.049922 | -2.012 |
| w13 | 27 | -0.074639 | -31.918 |
| w14 | 12 | -0.043593 | -7.227 |
| w15 | 29 | -0.017345 | 4.287 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.030883 | -2.264 |
| w18 | 36 | 0.017731 | -2.137 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | -0.033108 | -13.235 |
| w22 | 7 | 0.144334 | 16.025 |
| w23 | 40 | 0.034991 | 32.91 |
| w24 | 13 | -0.039321 | -10.319 |
| w25 | 27 | 0.102225 | 5.554 |
| w26 | 9 | 0.134487 | 17.901 |
| w27 | 14 | 0.200449 | 41.629 |
| w28 | 9 | 0.026405 | -0.393 |
| w29 | 24 | -0.017359 | -6.224 |
| w30 | 21 | 0.147458 | 21.335 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.112063 | -0.685 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.031572 | -6.761 |
| w14 | 7 | 0.047961 | -5.084 |
| w15 | 22 | 0.103067 | 42.684 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.012697 | 39.417 |
| w18 | 11 | 0.060265 | 37.041 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.176941 | -6.528 |
| w23 | 14 | 0.00156 | -12.398 |
| w24 | 12 | -0.040537 | -33.722 |
| w25 | 10 | 0.006612 | -0.341 |
| w26 | 8 | -0.008269 | -3.37 |
| w27 | 10 | -0.337573 | -64.14 |
| w28 | 19 | 0.229821 | 49.973 |
| w29 | 29 | -0.080686 | -17.38 |
| w30 | 7 | 0.035372 | -1.406 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.031112 | 4.659 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 18 | 0.0135 | 4.659 |
| w8 | 11 | -0.042846 | -1.139 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.193864 | 8.37 |
| w11 | 12 | -0.120719 | -15.481 |
| w12 | 25 | -0.016998 | -13.276 |
| w13 | 31 | -0.029997 | -9.267 |
| w14 | 15 | -0.056927 | 1.607 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 26 | 0.112076 | 32.39 |
| w18 | 31 | 0.060667 | 2.032 |
| w19 | 24 | 0.028427 | 75.268 |
| w20 | 19 | 0.021498 | -16.704 |
| w21 | 8 | 0.007075 | 3.702 |
| w22 | 36 | 0.149952 | 14.224 |
| w23 | 49 | 0.04388 | -16.109 |
| w24 | 14 | 0.131916 | 30.688 |
| w25 | 23 | 0.174601 | 30.412 |
| w26 | 12 | -0.08614 | -16.96 |
| w27 | 42 | 0.092297 | 10.363 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.027488 | -1.898 |
| w30 | 29 | 0.051683 | -27.096 |
| w31 | 17 | 0.084664 | 7.623 |
| w32 | 35 | 0.070342 | -38.26 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 25 | 0.037569 | 2.031 |
| w22 | 7 | -0.15165 | -9.874 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.110023 | -3.303 |
| w25 | 10 | -0.004509 | 6.144 |
| w26 | 6 | 0.089971 | -0.045 |
| w27 | 13 | 0.079374 | -2.853 |
| w28 | 26 | 0.129746 | -12.073 |
| w29 | 15 | 0.221669 | 5.528 |
| w30 | 12 | 0.044605 | -8.964 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.03661 | 27.602 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.00081 | -2.366 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.051149 | -53.192 |
| w23 | 25 | 0.043628 | -11.196 |
| w24 | 9 | -0.085036 | -43.684 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.018715 | -14.032 |
| w27 | 10 | 0.235305 | -26.746 |
| w28 | 10 | -0.037869 | -5.075 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | 0.023161 | -17.152 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 24 | 0.152345 | -20.26 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.092744 | 16.208 |
| w18 | 19 | -0.005561 | -5.82 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | -0.248425 | -57.318 |
| w22 | 34 | 0.175298 | 15.085 |
| w23 | 18 | 0.022961 | 13.956 |
| w24 | 10 | 0.181064 | 30.514 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | 0.042707 | -6.998 |
| w27 | 9 | -0.00504 | -21.687 |
| w28 | 8 | 0.071257 | -2.035 |
| w29 | 16 | -0.007015 | -4.716 |
| w30 | 10 | -0.081795 | -4.254 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.050698 | 10.145 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 21 | -0.037829 | -19.072 |
| w18 | 23 | -0.012515 | -3.488 |
| w19 | 2 | 0.030744 | -6.237 |
| w20 | 52 | 0.038611 | 8.657 |
| w21 | 2 | -0.04333 | 0.891 |
| w22 | 35 | 0.075392 | 10.136 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.025892 | 6.483 |
| w26 | 40 | -0.193742 | -42.204 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.000939 | -8.27 |
| w31 | 24 | 0.229309 | 16.112 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.111614 | -18.818 |
| w23 | 40 | 0.066836 | 35.529 |
| w24 | 12 | 0.16407 | 24.059 |
| w25 | 18 | 0.122289 | 23.173 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.007183 | -0.284 |
| w28 | 10 | -0.087207 | -13.081 |
| w29 | 17 | -0.028425 | 12.277 |
| w30 | 12 | 0.094707 | 9.433 |
| w31 | 0 | None | 0.0 |
| w32 | 21 | -0.117268 | -17.662 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 12 | 0.107613 | 27.401 |
| w14 | 10 | -0.045934 | -14.582 |
| w15 | 6 | -0.093903 | -0.529 |
| w16 | 8 | 0.044348 | 12.465 |
| w17 | 17 | 0.048392 | -8.839 |
| w18 | 15 | 0.014869 | 0.118 |
| w19 | 29 | 0.010017 | 0.313 |
| w20 | 0 | None | 0.0 |
| w21 | 23 | 0.027681 | 10.071 |
| w22 | 32 | 0.031026 | 21.05 |
| w23 | 8 | -0.065453 | 0.516 |
| w24 | 18 | 0.077175 | 9.897 |
| w25 | 8 | 0.057563 | 1.287 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.03809 | -32.177 |
| w28 | 11 | 0.011512 | 4.117 |
| w29 | 19 | -0.065145 | 4.314 |
| w30 | 19 | 0.039504 | -17.227 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.141664 | -16.994 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.074197 | 29.227 |
| w18 | 30 | 0.099908 | 29.084 |
| w19 | 13 | -0.081516 | -17.329 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 43 | 0.04611 | 25.503 |
| w23 | 6 | 0.063117 | -6.183 |
| w24 | 8 | 0.05073 | 19.312 |
| w25 | 10 | 0.002497 | -0.768 |
| w26 | 20 | -0.015932 | -10.979 |
| w27 | 9 | -0.007097 | -5.672 |
| w28 | 12 | 0.078446 | -7.169 |
| w29 | 5 | 0.180681 | 11.076 |
| w30 | 24 | 0.001998 | 10.285 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | 0.011231 | 22.015 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.010009 | 2.401 |
| w23 | 9 | -0.001661 | -3.682 |
| w24 | 9 | -0.005198 | -30.617 |
| w25 | 7 | 0.03785 | 6.521 |
| w26 | 5 | -0.0204 | -0.499 |
| w27 | 15 | -0.029146 | 31.71 |
| w28 | 10 | -0.104272 | -16.1 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.137759 | 5.28 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.092187 | 13.9 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 15 | -0.021991 | -2.137 |
| w8 | 10 | 0.01754 | -5.999 |
| w9 | 29 | 0.116383 | 20.892 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | -0.015871 | 6.861 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.158151 | 19.153 |
| w14 | 13 | -0.19047 | -35.264 |
| w15 | 1 | -0.046515 | -5.746 |
| w16 | 22 | 0.159799 | 25.078 |
| w17 | 18 | -0.026408 | 39.96 |
| w18 | 36 | -0.090159 | -7.504 |
| w19 | 6 | -0.125883 | -12.216 |
| w21 | 5 | 0.101457 | 1.887 |
| w22 | 36 | -0.065599 | -15.101 |
| w23 | 0 | None | 0.0 |
| w24 | 38 | 0.043812 | -9.37 |
| w25 | 38 | 0.2577 | 20.241 |
| w26 | 14 | 0.061697 | -1.676 |
| w27 | 36 | -0.170725 | 55.852 |
| w28 | 13 | 0.021783 | -2.784 |
| w29 | 16 | -0.15041 | -35.319 |
| w30 | 21 | 0.086793 | 4.8 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.053342 | 5.989 |


## The regime (common/regime.md, A regime's measures)

27997 coin-days, 6859 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 425 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.8 % | 184 | 35.0 | 46.8 | 306 | 0.098 % |
| choppy | 23.6 % | 259 | 22.0 | 25.5 | 6184 | 0.026 % |
| falling | 45.6 % | 212 | 59.5 | 60.3 | 369 | 0.003 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 388 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.8 % | 209 | 64.0 | 61.4 | 3275 | 0.012 % |
| agitated | 29.1 % | 166 | 40.0 | 49.1 | 1800 | 0.060 % |
| unknown | 25.1 % | 243 | 19.0 | 28.9 | 1784 | 0.025 % |

**Regime**: false changes 69 of 696 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.0 % | 95 | 20.0 | 26.5 | 155 | 0.106 % |
| rising agitated | 13.6 % | 101 | 27.0 | 37.8 | 77 | 0.057 % |
| choppy calm | 11.5 % | 148 | 19.0 | 21.8 | 2978 | 0.012 % |
| choppy agitated | 6.1 % | 88 | 19.0 | 19.3 | 1591 | 0.074 % |
| falling calm | 25.3 % | 166 | 28.0 | 42.7 | 142 | -0.079 % |
| falling agitated | 9.4 % | 85 | 28.0 | 31.0 | 132 | -0.102 % |
| unknown | 25.1 % | 243 | 19.0 | 28.9 | 1784 | 0.025 % |
