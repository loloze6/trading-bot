# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 38 | 0.17155 | 12.629 |
| w2 | 46 | -0.03255 | -4.3 |
| w3 | 38 | -0.006025 | 10.74 |
| w4 | 28 | -0.090911 | -20.114 |
| w5 | 44 | 0.064085 | 34.213 |
| w6 | 36 | -0.101392 | -4.485 |
| w7 | 53 | -0.00814 | -4.698 |
| w8 | 49 | 0.082089 | 4.476 |
| w9 | 50 | 0.086722 | -17.971 |
| w10 | 33 | 0.090253 | 10.761 |
| w11 | 46 | -0.008274 | 11.927 |
| w12 | 52 | 0.052112 | -4.678 |
| w13 | 47 | 0.204669 | 36.784 |
| w14 | 37 | 0.07928 | 16.576 |
| w15 | 41 | -0.043575 | 9.94 |
| w16 | 47 | 0.031648 | 12.273 |
| w17 | 57 | 0.246604 | 39.311 |
| w18 | 48 | -0.068145 | -14.062 |
| w19 | 50 | 0.007182 | -8.348 |
| w20 | 55 | 0.054031 | -14.644 |
| w21 | 52 | -0.021411 | -17.5 |
| w22 | 46 | -0.033259 | 9.056 |
| w23 | 51 | 0.002365 | -12.788 |
| w24 | 46 | 0.133668 | 34.706 |
| w25 | 42 | 0.125072 | 25.708 |
| w26 | 53 | 0.03263 | -3.129 |
| w27 | 47 | -0.088184 | 0.203 |
| w28 | 49 | 0.091383 | 7.286 |
| w29 | 49 | -0.004431 | -1.133 |
| w30 | 58 | -0.07041 | -27.045 |
| w31 | 51 | -0.036032 | -25.355 |
| w32 | 48 | -0.108931 | -19.078 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | 0.341272 | 40.201 |
| w2 | 50 | -0.093361 | -20.944 |
| w3 | 52 | 0.0828 | 22.022 |
| w4 | 44 | -0.022178 | 4.464 |
| w5 | 40 | 0.004162 | 10.162 |
| w6 | 46 | 0.133151 | 47.401 |
| w7 | 53 | 0.043948 | 6.625 |
| w8 | 53 | 0.16179 | 3.225 |
| w9 | 53 | 0.183178 | 9.076 |
| w10 | 47 | 0.041833 | 11.746 |
| w11 | 56 | 0.001301 | -5.297 |
| w12 | 51 | -0.017143 | -18.125 |
| w13 | 43 | 0.115577 | 15.758 |
| w14 | 50 | 0.213141 | 39.509 |
| w15 | 41 | 0.04327 | 16.942 |
| w16 | 45 | -0.059349 | -0.932 |
| w17 | 49 | 0.191876 | 30.531 |
| w18 | 48 | -0.093674 | -21.855 |
| w19 | 57 | 0.046707 | -7.983 |
| w20 | 54 | 0.1143 | 4.964 |
| w21 | 53 | 0.014327 | 1.784 |
| w22 | 49 | 0.03295 | 2.631 |
| w23 | 43 | -0.0481 | -11.027 |
| w24 | 51 | 0.069947 | 8.541 |
| w25 | 42 | 0.075202 | 10.377 |
| w26 | 46 | 0.051945 | -10.177 |
| w27 | 49 | -0.041085 | -1.678 |
| w28 | 48 | -0.107968 | -13.971 |
| w29 | 50 | 0.136334 | 23.001 |
| w30 | 55 | 0.003472 | -7.709 |
| w31 | 51 | 0.116067 | 0.317 |
| w32 | 55 | -0.092465 | -31.974 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 350 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 51 | 0.079814 | 11.057 |
| w10 | 49 | 0.218136 | 19.284 |
| w11 | 50 | 0.066262 | 6.984 |
| w12 | 57 | 0.015621 | -13.247 |
| w13 | 45 | 0.040298 | -4.26 |
| w14 | 45 | 0.136502 | 25.603 |
| w15 | 50 | -0.021804 | 0.005 |
| w16 | 38 | -0.008509 | 11.1 |
| w17 | 46 | 0.217312 | 28.901 |
| w18 | 50 | 0.096784 | 5.049 |
| w19 | 50 | 0.042288 | -7.425 |
| w21 | 25 | 0.201296 | -6.006 |
| w22 | 50 | 0.306053 | 78.885 |
| w23 | 48 | 0.014248 | 31.305 |
| w24 | 41 | 0.143737 | 21.527 |
| w25 | 53 | 0.076 | 10.924 |
| w26 | 45 | -0.054828 | -11.616 |
| w27 | 46 | -0.092241 | 7.081 |
| w28 | 47 | 0.06397 | 5.408 |
| w29 | 52 | 0.124455 | 21.525 |
| w30 | 56 | -0.035237 | -19.668 |
| w31 | 60 | -0.037195 | -20.631 |
| w32 | 56 | -0.152954 | -35.376 |

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 57 | -0.120371 | -45.903 |
| w10 | 44 | 0.047687 | 7.847 |
| w11 | 47 | 0.086841 | 1.951 |
| w12 | 55 | -0.132489 | -39.14 |
| w13 | 45 | 0.112343 | 25.849 |
| w14 | 44 | 0.216466 | 24.181 |
| w15 | 45 | 0.011915 | -8.962 |
| w16 | 45 | 0.034537 | 14.26 |
| w17 | 50 | 0.284538 | 40.621 |
| w18 | 52 | 0.043994 | -12.392 |
| w19 | 58 | 0.006513 | -20.831 |
| w20 | 55 | 0.086387 | -8.67 |
| w21 | 51 | 0.181293 | 7.563 |
| w22 | 42 | 0.027268 | -2.068 |
| w23 | 51 | 0.121526 | 43.291 |
| w24 | 50 | 0.190817 | 25.024 |
| w25 | 46 | 0.049442 | 9.487 |
| w26 | 56 | -0.065011 | -20.172 |
| w27 | 47 | 0.01211 | 4.755 |
| w28 | 49 | -0.023636 | -13.215 |
| w29 | 51 | 0.05001 | 7.422 |
| w30 | 53 | 0.052178 | -1.527 |
| w31 | 48 | 0.228262 | 13.819 |
| w32 | 59 | -0.115302 | -53.05 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 51 | 0.057856 | -7.536 |
| w4 | 41 | -0.015515 | 17.636 |
| w5 | 44 | -0.015989 | 8.031 |
| w6 | 44 | 0.156527 | 35.683 |
| w7 | 51 | -0.084805 | -7.996 |
| w8 | 52 | 0.106784 | -3.907 |
| w9 | 53 | 0.086074 | -6.485 |
| w10 | 44 | 0.134722 | 12.006 |
| w11 | 50 | 0.022932 | 5.174 |
| w12 | 52 | -0.008406 | -12.906 |
| w13 | 48 | 0.061958 | 9.228 |
| w14 | 44 | 0.130873 | 25.82 |
| w15 | 40 | 0.052286 | 12.68 |
| w16 | 37 | 0.081816 | 24.609 |
| w17 | 44 | 0.115834 | 26.408 |
| w18 | 53 | 0.127969 | 17.129 |
| w19 | 50 | -0.073145 | -19.208 |
| w20 | 51 | 0.014804 | -18.596 |
| w21 | 44 | 0.104731 | 4.754 |
| w22 | 49 | 0.095681 | 25.622 |
| w23 | 54 | 0.108121 | 4.82 |
| w24 | 50 | 0.137864 | 30.957 |
| w25 | 43 | -0.006007 | 0.152 |
| w26 | 52 | 0.055601 | -5.954 |
| w27 | 52 | -0.07203 | -3.368 |
| w28 | 56 | 0.116172 | 2.68 |
| w29 | 40 | -0.01094 | 12.28 |
| w30 | 53 | -0.048867 | -17.535 |
| w31 | 53 | -0.099626 | -29.082 |
| w32 | 45 | -0.075079 | -14.244 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 43 | 0.091834 | 14.842 |
| w14 | 44 | 0.2074 | 36.973 |
| w15 | 51 | 0.080358 | 15.272 |
| w16 | 39 | 0.07857 | 23.221 |
| w17 | 47 | 0.21999 | 52.255 |
| w18 | 53 | 0.095202 | -7.526 |
| w19 | 56 | -0.031248 | -16.543 |
| w20 | 54 | 0.110478 | 3.068 |
| w21 | 54 | 0.0436 | -14.373 |
| w22 | 49 | 0.158706 | 34.158 |
| w23 | 56 | 0.077474 | -2.879 |
| w24 | 42 | 0.020326 | 20.832 |
| w25 | 56 | 0.143521 | 8.574 |
| w26 | 59 | 0.04761 | -8.722 |
| w27 | 41 | -0.11646 | -6.28 |
| w28 | 46 | 0.001382 | -3.191 |
| w29 | 49 | 0.033201 | 2.596 |
| w30 | 58 | 0.016878 | -22.29 |
| w31 | 54 | 0.099884 | 2.075 |
| w32 | 56 | -0.249569 | -49.568 |

- ATOMUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 43 | 0.199263 | 55.668 |
| w15 | 43 | 0.150678 | 18.59 |
| w16 | 55 | 0.066278 | 21.987 |
| w17 | 46 | 0.156999 | 30.059 |
| w18 | 51 | 0.110761 | 18.655 |
| w19 | 56 | 0.192772 | 5.786 |
| w20 | 56 | -0.007116 | -14.415 |
| w21 | 48 | 0.037246 | -5.089 |
| w22 | 51 | 0.199146 | 30.421 |
| w23 | 53 | 0.004389 | -30.497 |
| w24 | 50 | 0.086253 | 13.675 |
| w25 | 51 | -0.011527 | -10.243 |
| w26 | 55 | 0.019303 | -27.722 |
| w27 | 54 | -0.089843 | -13.53 |
| w28 | 51 | -0.045673 | -13.21 |
| w29 | 54 | -0.103952 | -21.832 |
| w30 | 55 | -0.020228 | -29.023 |
| w31 | 56 | 0.010531 | -9.746 |
| w32 | 61 | 0.003844 | -17.335 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 49 | 0.316754 | 51.219 |
| w18 | 49 | 0.171197 | 44.627 |
| w19 | 47 | 0.011429 | -26.6 |
| w20 | 54 | 0.080745 | -3.249 |
| w21 | 50 | 0.013429 | -10.786 |
| w22 | 45 | 0.002095 | -6.096 |
| w23 | 55 | -0.045334 | -29.68 |
| w24 | 44 | 0.033527 | 20.06 |
| w25 | 50 | 0.030135 | -5.285 |
| w26 | 54 | -0.049724 | -23.388 |
| w27 | 53 | -0.045657 | -2.943 |
| w28 | 46 | 0.036944 | -3.962 |
| w29 | 53 | -0.011147 | -7.35 |
| w30 | 53 | -0.014663 | -23.433 |
| w31 | 53 | -0.061857 | -16.992 |
| w32 | 52 | -0.163024 | -29.482 |

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 43 | 0.300859 | 27.865 |
| w18 | 49 | 0.145259 | 18.539 |
| w19 | 50 | 0.046608 | -3.317 |
| w20 | 47 | 0.315656 | 44.895 |
| w21 | 52 | 0.041366 | -14.716 |
| w22 | 42 | 0.130423 | 18.881 |
| w23 | 44 | -0.042504 | -5.963 |
| w24 | 39 | 0.061745 | 15.594 |
| w25 | 45 | -0.033544 | -14.445 |
| w26 | 49 | -0.094079 | -9.143 |
| w27 | 46 | -0.076619 | -8.358 |
| w28 | 42 | 0.098314 | 9.211 |
| w29 | 48 | 0.052364 | 16.112 |
| w30 | 50 | 0.081847 | -6.775 |
| w31 | 49 | 0.043464 | 4.876 |
| w32 | 39 | -0.226482 | -24.985 |

- DOTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 53 | 0.009319 | -6.4 |
| w19 | 51 | -0.025669 | -20.756 |
| w20 | 55 | 0.087056 | -6.127 |
| w21 | 58 | 0.155909 | -1.815 |
| w22 | 47 | 0.119028 | 18.081 |
| w23 | 51 | 0.020445 | -22.147 |
| w24 | 49 | -0.002145 | -0.994 |
| w25 | 49 | 0.074973 | -1.094 |
| w26 | 52 | -0.162303 | -37.109 |
| w27 | 54 | -0.085732 | -12.305 |
| w28 | 50 | -0.044876 | -14.007 |
| w29 | 51 | -0.03955 | -17.409 |
| w30 | 53 | -0.071042 | -27.605 |
| w31 | 53 | 0.012809 | -9.509 |
| w32 | 60 | -0.080348 | -34.443 |

- AVAXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 48 | -0.027192 | 1.831 |
| w23 | 57 | 0.078471 | -12.212 |
| w24 | 40 | -0.121768 | -2.799 |
| w25 | 52 | 0.107723 | 9.617 |
| w26 | 53 | -0.085993 | -23.221 |
| w27 | 56 | -0.048924 | 2.101 |
| w28 | 49 | -0.039399 | -14.527 |
| w29 | 48 | -0.069757 | -11.729 |
| w30 | 53 | -0.057076 | -18.313 |
| w31 | 53 | 0.055552 | -4.29 |
| w32 | 53 | 0.02642 | -15.525 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 42 | 0.06435 | 28.196 |
| w25 | 49 | 0.03702 | 12.727 |
| w26 | 50 | -0.117404 | -23.945 |
| w27 | 50 | -0.05475 | -4.743 |
| w28 | 49 | -0.005948 | -16.697 |
| w29 | 51 | -0.029799 | -7.158 |
| w30 | 52 | -0.101099 | -21.382 |
| w31 | 56 | -0.022244 | -10.611 |
| w32 | 55 | -0.0057 | 12.342 |

- SUIUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 56 | -0.070688 | -22.21 |
| w27 | 46 | 0.093605 | 26.263 |
| w28 | 53 | 0.014608 | -0.892 |
| w29 | 51 | 0.08423 | 12.346 |
| w30 | 60 | 0.031884 | -16.038 |
| w31 | 50 | -0.019887 | -11.823 |
| w32 | 53 | -0.041775 | -4.399 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 57 | 0.084768 | 7.85 |
| w8 | 55 | 0.159108 | 10.812 |
| w9 | 54 | 0.107068 | -9.869 |
| w10 | 51 | 0.205756 | 16.652 |
| w11 | 55 | 0.109835 | 11.117 |
| w12 | 53 | 0.018742 | -13.334 |
| w13 | 49 | 0.01439 | 8.351 |
| w14 | 50 | 0.023827 | 12.125 |
| w15 | 45 | 0.084073 | 5.487 |
| w16 | 42 | -0.008214 | 14.142 |
| w17 | 45 | 0.265254 | 42.095 |
| w18 | 49 | -1.2e-05 | 1.132 |
| w19 | 47 | -0.008837 | -4.179 |
| w20 | 54 | 0.141849 | 6.511 |
| w21 | 44 | 0.110935 | 2.417 |
| w22 | 50 | 0.085967 | 7.835 |
| w23 | 46 | -0.014332 | -13.447 |
| w24 | 44 | 0.149296 | 23.603 |
| w25 | 56 | 0.035023 | -7.828 |
| w26 | 53 | -0.085659 | -6.89 |
| w27 | 54 | -0.080984 | -4.345 |
| w28 | 48 | -0.07925 | -15.268 |
| w29 | 54 | 0.010291 | 1.909 |
| w30 | 41 | -0.025073 | 27.302 |
| w31 | 56 | -0.059536 | -9.155 |
| w32 | 45 | 0.026962 | 14.074 |

- XMRUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 51 | 0.134778 | 20.822 |
| w8 | 57 | 0.186644 | 13.393 |
| w9 | 55 | 0.145453 | 1.691 |
| w10 | 46 | 0.194995 | 22.287 |
| w11 | 49 | -0.009976 | -3.261 |
| w12 | 57 | 0.055337 | -10.131 |
| w13 | 53 | 0.121045 | 16.204 |
| w14 | 38 | 0.347624 | 60.97 |
| w15 | 45 | 0.150705 | 30.109 |
| w16 | 40 | 0.038022 | 22.079 |
| w17 | 48 | 0.260531 | 44.389 |
| w18 | 44 | 0.005783 | -10.509 |
| w19 | 52 | -0.031339 | -14.009 |
| w20 | 48 | 0.094445 | 4.291 |
| w21 | 42 | 0.14119 | 5.23 |
| w22 | 47 | 0.152748 | 16.843 |
| w23 | 44 | 0.027148 | -15.093 |
| w24 | 51 | 0.17763 | 16.649 |
| w25 | 47 | 0.231685 | 31.823 |
| w26 | 41 | 0.199481 | 29.715 |
| w27 | 44 | 0.04519 | 2.235 |
| w28 | 39 | 0.11523 | 16.211 |
| w29 | 55 | -0.117097 | -26.05 |
| w30 | 42 | -0.083682 | -5.699 |
| w31 | 40 | 0.084744 | 9.97 |
| w32 | 42 | 0.110415 | 30.412 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 55 | -0.028565 | -16.834 |
| w20 | 50 | -0.012353 | -12.446 |
| w21 | 57 | 0.145995 | 0.308 |
| w22 | 46 | 0.100537 | 19.883 |
| w23 | 56 | 0.198551 | 8.017 |
| w24 | 52 | 0.115061 | 19.1 |
| w25 | 51 | 0.125966 | 7.492 |
| w26 | 56 | 0.10924 | 2.65 |
| w27 | 49 | 0.043042 | 30.379 |
| w28 | 49 | 0.001842 | -1.612 |
| w29 | 55 | -0.04459 | -9.238 |
| w30 | 57 | -0.064595 | -23.949 |
| w31 | 55 | 0.086296 | -7.28 |
| w32 | 49 | -0.023911 | -4.373 |

- AAVEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 56 | -0.043926 | -18.627 |
| w20 | 60 | 0.041491 | -1.04 |
| w21 | 43 | 0.093757 | -0.003 |
| w22 | 47 | 0.092409 | 17.282 |
| w23 | 51 | -0.025685 | -13.17 |
| w24 | 51 | -0.037482 | 3.538 |
| w25 | 49 | 0.072775 | 5.608 |
| w26 | 52 | -0.100024 | -10.241 |
| w27 | 51 | 0.018791 | 18.559 |
| w28 | 49 | 0.107376 | 5.075 |
| w29 | 51 | 0.027514 | 12.551 |
| w30 | 52 | -0.004925 | -19.077 |
| w31 | 49 | 0.062488 | -1.982 |
| w32 | 58 | -0.078433 | -7.469 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 50 | 0.173 | 16.685 |
| w22 | 43 | -0.017214 | 27.082 |
| w23 | 56 | 0.025637 | -5.727 |
| w24 | 46 | 0.016219 | 31.692 |
| w25 | 47 | 0.097834 | -2.349 |
| w26 | 55 | 0.025954 | -7.743 |
| w27 | 53 | -0.010047 | -4.604 |
| w28 | 51 | -0.03729 | -19.152 |
| w29 | 51 | -0.108161 | -15.589 |
| w30 | 59 | 0.027168 | -19.787 |
| w31 | 53 | 0.066276 | -1.859 |
| w32 | 62 | 0.010647 | 3.247 |

- LDOUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 53 | 0.097707 | 2.381 |
| w24 | 48 | 0.230192 | 52.929 |
| w25 | 50 | -0.090859 | -21.093 |
| w26 | 58 | 0.020786 | -9.572 |
| w27 | 48 | -0.09274 | -9.539 |
| w28 | 55 | 0.026271 | -8.006 |
| w29 | 55 | -0.137396 | -17.607 |
| w30 | 55 | 0.121995 | 1.355 |
| w31 | 56 | 0.023909 | -10.927 |
| w32 | 52 | -0.091007 | -14.212 |

- ONDOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 49 | 0.008345 | -2.536 |
| w30 | 62 | 0.008349 | -22.763 |
| w31 | 51 | 0.051029 | -3.967 |
| w32 | 56 | 0.007953 | 4.688 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 57 | -0.034965 | -27.984 |
| w20 | 55 | 0.008522 | -14.519 |
| w21 | 48 | 0.022934 | -16.064 |
| w22 | 48 | 0.110214 | 26.236 |
| w23 | 53 | -0.035055 | -24.819 |
| w24 | 44 | -0.007886 | 4.929 |
| w25 | 50 | -0.015486 | -10.024 |
| w26 | 50 | 0.08641 | -6.9 |
| w27 | 48 | -0.067376 | -7.497 |
| w28 | 48 | -0.041809 | -15.084 |
| w29 | 56 | -0.013371 | -14.507 |
| w30 | 55 | -0.118706 | -26.603 |
| w31 | 47 | 0.093539 | -2.204 |
| w32 | 55 | 0.07998 | 2.08 |

- GRTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 57 | 0.040488 | -10.92 |
| w20 | 51 | 0.035153 | -8.343 |
| w21 | 48 | 0.005374 | -17.333 |
| w22 | 47 | 0.056283 | 21.803 |
| w23 | 49 | -0.113044 | -26.956 |
| w24 | 47 | 0.075698 | 23.105 |
| w25 | 58 | 0.027327 | 4.974 |
| w26 | 56 | 0.008132 | -15.8 |
| w27 | 52 | -0.106145 | -14.644 |
| w28 | 52 | -0.022632 | -17.648 |
| w29 | 51 | -0.033183 | -11.558 |
| w30 | 55 | -0.002624 | -28.903 |
| w31 | 50 | 0.079689 | -5.085 |
| w32 | 66 | -0.000236 | -25.183 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 57 | -0.04812 | -11.692 |
| w31 | 51 | -0.026347 | -4.342 |
| w32 | 54 | 0.069669 | 8.971 |

- DOGEUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 28 | 0.258881 | 93.596 |
| w17 | 43 | 0.118709 | 11.651 |
| w18 | 52 | 0.123293 | 9.031 |
| w19 | 53 | 0.069083 | 6.489 |
| w20 | 52 | 0.082379 | -3.515 |
| w21 | 56 | 0.020431 | 7.325 |
| w22 | 50 | 0.076794 | 13.461 |
| w23 | 49 | 0.053058 | -0.657 |
| w24 | 44 | 0.06333 | 18.072 |
| w25 | 46 | -0.024999 | -0.478 |
| w26 | 54 | -0.055459 | -14.112 |
| w27 | 41 | -0.13653 | -1.86 |
| w28 | 51 | 0.005568 | -9.476 |
| w29 | 47 | -0.027095 | -3.112 |
| w30 | 54 | 0.035748 | -8.641 |
| w31 | 54 | -0.006356 | -5.261 |
| w32 | 54 | -0.10451 | -30.321 |

- PEPEUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 350 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 58 | -0.056065 | -8.112 |
| w27 | 49 | -0.092828 | -2.773 |
| w28 | 51 | 0.029547 | -10.16 |
| w29 | 53 | -0.09551 | -13.557 |
| w30 | 54 | 0.026536 | -19.492 |
| w31 | 58 | 0.053691 | 1.762 |
| w32 | 57 | -0.138822 | -37.09 |

