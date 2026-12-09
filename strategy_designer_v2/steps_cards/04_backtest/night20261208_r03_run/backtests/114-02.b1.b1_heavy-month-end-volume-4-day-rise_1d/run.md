# Backtest of 114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.004406 | -1.788 |
| w9 | 7 | 0.016291 | 3.609 |
| w10 | 7 | -0.002491 | 13.14 |
| w11 | 6 | 0.017716 | -1.47 |
| w12 | 6 | -0.050593 | -3.303 |
| w13 | 7 | 0.022078 | 1.779 |
| w14 | 7 | 0.171287 | -4.765 |
| w15 | 5 | -0.147425 | -13.215 |
| w16 | 7 | 0.073305 | 1.938 |
| w17 | 5 | -0.045185 | -0.965 |
| w18 | 7 | 0.080023 | -0.438 |
| w19 | 5 | -0.044074 | -4.542 |
| w20 | 5 | -0.133051 | -3.753 |
| w21 | 5 | -0.072553 | 1.774 |
| w22 | 7 | 0.084211 | -3.896 |
| w23 | 5 | -0.071371 | -4.989 |
| w24 | 7 | 0.093986 | 0.91 |
| w25 | 5 | 0.020428 | 66.132 |
| w26 | 5 | -0.028159 | -16.347 |
| w27 | 5 | -0.070502 | -6.365 |
| w28 | 6 | -0.027547 | -1.163 |
| w29 | 4 | -0.149546 | -1.45 |
| w30 | 7 | -0.011379 | 1.291 |
| w31 | 5 | -0.030255 | 3.563 |
| w32 | 8 | -0.034623 | -28.354 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | -0.027487 | 1.386 |
| w14 | 6 | 0.082202 | 8.968 |
| w15 | 5 | -0.078553 | -3.789 |
| w16 | 7 | 0.146041 | 4.292 |
| w17 | 5 | -0.054014 | 1.022 |
| w18 | 7 | 0.022295 | 0.343 |
| w19 | 7 | 0.034034 | 2.16 |
| w20 | 6 | 0.038887 | 2.358 |
| w21 | 4 | -0.059648 | 0.878 |
| w22 | 7 | 0.262036 | 4.037 |
| w23 | 6 | 0.129211 | 1.885 |
| w24 | 7 | 0.027955 | 0.226 |
| w25 | 6 | 0.028037 | 3.948 |
| w26 | 7 | 0.036802 | -16.811 |
| w27 | 5 | -0.05863 | 0.079 |
| w28 | 6 | -0.072125 | -7.663 |
| w29 | 7 | -0.084941 | -0.99 |
| w30 | 7 | 0.020418 | -2.429 |
| w31 | 6 | -0.122416 | 1.235 |
| w32 | 7 | -0.055794 | -7.343 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 5 | 0.01633 | 6.926 |
| w7 | 6 | -0.081397 | -1.557 |
| w8 | 7 | 0.042968 | 1.209 |
| w9 | 7 | 0.04646 | 0.897 |
| w10 | 6 | 0.158846 | 14.773 |
| w11 | 7 | 0.020672 | -0.445 |
| w12 | 5 | -0.014416 | 0.995 |
| w13 | 7 | 0.010794 | 4.896 |
| w14 | 7 | 0.180531 | 4.246 |
| w15 | 6 | -0.12547 | -7.03 |
| w16 | 7 | 0.042534 | 3.82 |
| w17 | 5 | -0.056253 | 0.717 |
| w18 | 7 | -0.012385 | -8.993 |
| w19 | 6 | 0.075908 | 0.984 |
| w20 | 7 | 0.042627 | 0.525 |
| w21 | 6 | -0.006453 | 1.458 |
| w22 | 7 | 0.040906 | -6.132 |
| w23 | 7 | -0.027776 | -3.321 |
| w24 | 7 | 0.039993 | -1.393 |
| w25 | 7 | 0.007104 | 3.289 |
| w26 | 7 | -0.016655 | -1.324 |
| w27 | 6 | -0.103827 | 8.368 |
| w28 | 6 | 0.031587 | -0.235 |
| w29 | 4 | 0.11578 | -6.649 |
| w30 | 6 | 0.065912 | 4.003 |
| w31 | 6 | -0.218727 | -13.348 |
| w32 | 7 | -0.116925 | 3.156 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.015529 | 2.004 |
| w18 | 6 | 0.02234 | -4.166 |
| w19 | 7 | 0.140451 | 6.222 |
| w20 | 6 | -0.04595 | -1.991 |
| w21 | 5 | -0.052251 | 1.834 |
| w22 | 3 | 0.08301 | -1.394 |
| w23 | 5 | 0.188989 | 11.933 |
| w24 | 6 | 0.207848 | 16.931 |
| w25 | 5 | 0.152894 | 28.033 |
| w26 | 5 | 0.036613 | -9.013 |
| w27 | 5 | -0.06493 | 22.122 |
| w28 | 6 | 0.02985 | -4.123 |
| w29 | 6 | -0.107095 | -2.319 |
| w30 | 6 | 0.015822 | -1.75 |
| w31 | 6 | -0.072127 | -5.721 |
| w32 | 5 | 0.123284 | 1.2 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.023474 | 5.076 |
| w18 | 7 | 0.227801 | 1.357 |
| w19 | 5 | 0.044275 | -2.293 |
| w20 | 4 | -0.145859 | -10.947 |
| w21 | 5 | -0.025174 | 5.028 |
| w22 | 6 | 0.167726 | 0.342 |
| w23 | 5 | 0.102618 | 10.461 |
| w24 | 7 | 0.076625 | 0.133 |
| w25 | 6 | 0.008951 | 16.637 |
| w26 | 5 | -0.039731 | -9.121 |
| w27 | 5 | -0.101181 | 0.52 |
| w28 | 5 | -0.017036 | -1.81 |
| w29 | 6 | -0.097825 | -1.924 |
| w30 | 5 | 0.108187 | -0.38 |
| w31 | 7 | -0.070515 | 1.178 |
| w32 | 7 | 0.061109 | -2.43 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.072231 | -4.768 |
| w16 | 3 | -0.028481 | 3.24 |
| w17 | 4 | 0.031627 | -0.12 |
| w18 | 5 | -0.002654 | -4.542 |
| w19 | 7 | 0.041831 | 2.84 |
| w20 | 6 | -0.016253 | 0.162 |
| w21 | 4 | 0.115037 | 2.59 |
| w22 | 7 | 0.000368 | 2.046 |
| w23 | 4 | 0.097641 | 1.865 |
| w24 | 7 | 0.029065 | 5.657 |
| w25 | 4 | 0.216698 | 47.281 |
| w26 | 4 | -0.04781 | -10.239 |
| w27 | 4 | -0.08688 | -3.76 |
| w28 | 6 | 0.069604 | -2.265 |
| w29 | 6 | -0.054267 | -2.339 |
| w30 | 3 | 0.05889 | 0.91 |
| w31 | 5 | -0.028267 | 1.813 |
| w32 | 6 | 0.013233 | 7.901 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.073722 | 2.287 |
| w22 | 6 | 0.114409 | 1.054 |
| w23 | 7 | 0.019831 | 0.021 |
| w24 | 4 | 0.138796 | 28.107 |
| w25 | 4 | 0.058917 | 0.748 |
| w26 | 4 | -0.0142 | -19.953 |
| w27 | 4 | -0.072513 | -0.15 |
| w28 | 6 | -0.025662 | -8.86 |
| w29 | 6 | -0.110741 | -1.058 |
| w30 | 3 | 0.036035 | 0.061 |
| w31 | 7 | -0.038502 | -1.536 |
| w32 | 5 | 0.009436 | -4.31 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 3 | -0.087476 | -3.133 |
| w3 | 7 | -0.044182 | -18.533 |
| w4 | 7 | 0.101441 | 17.506 |
| w5 | 6 | -0.101498 | 2.069 |
| w6 | 6 | 0.053548 | 5.069 |
| w7 | 6 | -0.099118 | -7.855 |
| w8 | 6 | -0.004686 | 0.224 |
| w9 | 6 | 0.050419 | -2.043 |
| w10 | 5 | -0.002731 | -1.893 |
| w11 | 7 | -0.005997 | -4.942 |
| w12 | 6 | -0.056003 | -3.667 |
| w13 | 7 | 0.012699 | 3.865 |
| w14 | 6 | 0.313956 | 19.167 |
| w15 | 6 | -0.107597 | -8.077 |
| w16 | 7 | 0.142091 | 6.569 |
| w17 | 6 | -0.078759 | 1.618 |
| w18 | 7 | 0.109663 | -2.924 |
| w19 | 7 | 0.122916 | -1.768 |
| w20 | 5 | -0.090208 | -2.039 |
| w21 | 5 | -0.022689 | 4.683 |
| w22 | 6 | 0.122172 | 1.792 |
| w23 | 7 | -0.017919 | -0.055 |
| w24 | 7 | 0.148247 | 0.853 |
| w25 | 5 | 0.013828 | 4.54 |
| w26 | 6 | 0.006235 | -18.769 |
| w27 | 5 | -0.049312 | -2.04 |
| w28 | 6 | -0.028221 | -11.082 |
| w29 | 6 | -0.078382 | 2.537 |
| w30 | 7 | 0.042943 | 1.373 |
| w31 | 7 | -0.140508 | -11.576 |
| w32 | 6 | 0.041231 | 6.15 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 6 | 0.020091 | -4.7 |
| w12 | 6 | -0.038658 | -5.099 |
| w13 | 5 | 0.036096 | 1.465 |
| w14 | 7 | 0.242075 | 20.835 |
| w15 | 5 | -0.117102 | -9.628 |
| w16 | 5 | 0.013737 | -1.752 |
| w17 | 7 | -0.036696 | 0.77 |
| w18 | 7 | 0.085642 | -2.879 |
| w19 | 7 | 0.078662 | 0.234 |
| w20 | 4 | -0.179681 | -6.463 |
| w21 | 5 | -0.031443 | 2.674 |
| w22 | 6 | -0.007776 | -2.909 |
| w23 | 6 | 0.052569 | 1.586 |
| w24 | 5 | 0.149496 | 29.917 |
| w25 | 5 | 0.191521 | 14.992 |
| w26 | 7 | 0.080058 | -9.578 |
| w27 | 5 | 0.034913 | -2.542 |
| w28 | 5 | 0.044826 | 23.535 |
| w29 | 6 | -0.123927 | -1.053 |
| w30 | 7 | -0.001423 | -0.385 |
| w31 | 6 | -0.031581 | -2.289 |
| w32 | 6 | 0.09172 | -4.751 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.12563 | -7.264 |
| w16 | 7 | -0.065205 | 22.658 |
| w17 | 5 | -0.030517 | 1.337 |
| w18 | 7 | 0.032876 | -1.38 |
| w19 | 7 | 0.058511 | -7.391 |
| w20 | 4 | -0.011748 | -0.372 |
| w21 | 6 | -0.053587 | 1.364 |
| w22 | 7 | 0.06298 | 0.287 |
| w23 | 7 | 0.060861 | 4.668 |
| w24 | 6 | 0.135161 | 0.91 |
| w25 | 6 | 0.027023 | 0.084 |
| w26 | 6 | 0.050562 | 1.305 |
| w27 | 7 | -0.006129 | 49.693 |
| w28 | 5 | -0.038212 | 0.579 |
| w29 | 7 | -0.007055 | 3.621 |
| w30 | 6 | 0.089238 | 1.251 |
| w31 | 6 | -0.043752 | 0.716 |
| w32 | 7 | -0.125944 | -7.383 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.035857 | 0.035 |
| w19 | 6 | 0.075497 | -0.057 |
| w20 | 3 | -0.099412 | -0.876 |
| w21 | 6 | -0.025909 | 4.268 |
| w22 | 2 | 0.04966 | 5.016 |
| w23 | 7 | -0.059796 | 4.248 |
| w24 | 4 | 0.164093 | 11.408 |
| w25 | 6 | 0.169369 | 2.949 |
| w26 | 6 | -0.017994 | -11.085 |
| w27 | 5 | -0.109497 | -10.3 |
| w28 | 6 | -0.023984 | -7.722 |
| w29 | 6 | -0.082375 | -1.386 |
| w30 | 5 | 0.141751 | -0.793 |
| w31 | 6 | -0.049148 | -4.354 |
| w32 | 6 | -0.077536 | -9.254 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 170 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.033337 | -1.232 |
| w23 | 7 | 0.106285 | 3.961 |
| w24 | 7 | -0.00255 | -4.061 |
| w25 | 4 | -0.032572 | -6.443 |
| w26 | 4 | -0.037921 | -9.373 |
| w27 | 5 | -0.073521 | -7.277 |
| w28 | 4 | -0.149003 | -11.524 |
| w29 | 5 | -0.02856 | 3.287 |
| w30 | 7 | 0.083303 | -0.894 |
| w31 | 7 | -0.030496 | -6.848 |
| w32 | 4 | -0.016866 | 1.122 |


## The regime (common/regime.md, A regime's measures)

28126 coin-days, 2624 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 412 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 188 | 36.0 | 49.7 | 837 | 0.284 % |
| choppy | 21.3 % | 243 | 21.0 | 24.7 | 552 | 0.165 % |
| falling | 45.2 % | 209 | 61.0 | 60.9 | 1235 | -0.077 % |
| unknown | 0.2 % | 3 | 21.0 | 21.3 | 0 | - |

**Agitation**: false changes 27 of 371 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.5 % | 200 | 58.5 | 61.2 | 1222 | 0.017 % |
| agitated | 29.8 % | 162 | 45.5 | 51.7 | 791 | 0.146 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 611 | 0.159 % |

**Regime**: false changes 57 of 665 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 98 | 19.0 | 27.9 | 281 | 0.144 % |
| rising agitated | 13.9 % | 99 | 31.0 | 39.5 | 347 | 0.445 % |
| choppy calm | 10.2 % | 133 | 19.0 | 21.6 | 269 | 0.062 % |
| choppy agitated | 5.4 % | 85 | 19.0 | 17.9 | 134 | -0.036 % |
| falling calm | 23.6 % | 156 | 30.0 | 42.5 | 672 | -0.054 % |
| falling agitated | 10.5 % | 85 | 32.0 | 34.7 | 310 | -0.111 % |
| unknown | 26.7 % | 240 | 19.0 | 31.3 | 611 | 0.159 % |
