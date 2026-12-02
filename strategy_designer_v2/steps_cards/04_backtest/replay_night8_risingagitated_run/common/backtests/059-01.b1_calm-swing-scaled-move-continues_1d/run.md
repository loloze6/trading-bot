# Backtest of 059-01.b1_calm-swing-scaled-move-continues_1d

- Plan: `../../../../../03_test_plan/replay_night8_risingagitated_run/plans/059-01.b1_calm-swing-scaled-move-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 50 | 0.051113 | 88.252 |
| w4 | 2 | -0.099075 | -23.039 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 48 | -0.014939 | -2.213 |
| w9 | 51 | 0.065676 | 58.628 |
| w10 | 19 | 0.100707 | 39.052 |
| w11 | 10 | 0.152241 | 44.831 |
| w12 | 28 | -0.083289 | -23.127 |
| w13 | 38 | 0.080137 | 23.32 |
| w14 | 24 | 0.090214 | 37.985 |
| w15 | 36 | 0.078765 | 79.932 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 48 | 0.022512 | 5.066 |
| w19 | 57 | -0.091945 | -16.122 |
| w20 | 8 | 0.082639 | 19.26 |
| w21 | 31 | -0.171107 | -15.49 |
| w22 | 50 | -0.029233 | 36.163 |
| w23 | 68 | -0.054309 | -14.617 |
| w24 | 44 | 0.031089 | 57.19 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | -0.074588 | -2.64 |
| w28 | 20 | -0.000465 | -6.149 |
| w29 | 33 | -0.017043 | -1.244 |
| w30 | 58 | -0.071501 | -3.106 |
| w31 | 13 | -0.001932 | 3.757 |
| w32 | 21 | 0.211471 | -4.619 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.235225 | -0.093 |
| w4 | 1 | -0.09372 | -15.412 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | -0.126108 | -5.553 |
| w7 | 6 | -0.048125 | -3.047 |
| w8 | 55 | 0.019201 | 30.377 |
| w9 | 58 | -0.037823 | -3.003 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 44 | -0.047278 | -20.425 |
| w13 | 33 | 0.054115 | 16.001 |
| w14 | 27 | 0.030977 | 30.525 |
| w15 | 1 | -0.162477 | -11.495 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 51 | 0.016979 | 5.956 |
| w19 | 58 | -0.171891 | -38.599 |
| w20 | 10 | 0.039522 | 15.625 |
| w21 | 53 | -0.086233 | -25.767 |
| w22 | 48 | -0.001651 | 0.441 |
| w23 | 32 | -0.099102 | -23.704 |
| w24 | 34 | -0.112294 | -25.16 |
| w25 | 42 | 0.048822 | 22.925 |
| w26 | 16 | 0.06771 | -0.563 |
| w27 | 17 | -0.065521 | 3.035 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | 0.049152 | 15.643 |
| w30 | 20 | -0.371778 | -40.044 |
| w31 | 47 | 0.00961 | 9.714 |
| w32 | 60 | 0.100032 | 30.521 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 24 | 0.036791 | 8.49 |
| w14 | 27 | 0.097196 | 36.854 |
| w15 | 20 | 0.18407 | 107.663 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.002283 | -1.112 |
| w18 | 58 | -0.095241 | -13.343 |
| w19 | 62 | -0.054947 | -4.881 |
| w21 | 0 | 0.024737 | 0.0 |
| w22 | 0 | -0.014051 | 0.0 |
| w23 | 0 | -0.074739 | 0.0 |
| w24 | 25 | 0.007338 | 8.091 |
| w25 | 41 | 0.047181 | 22.318 |
| w26 | 15 | 0.021691 | 2.915 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | 0.07059 | 36.825 |
| w30 | 53 | -0.114309 | -9.711 |
| w31 | 4 | 0.34302 | 58.801 |
| w32 | 47 | 0.089614 | 24.302 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 25 | 0.032488 | 25.017 |
| w15 | 41 | 0.037248 | -30.776 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 52 | -0.049023 | -9.675 |
| w19 | 55 | -0.081899 | -16.183 |
| w20 | 7 | 0.127131 | 20.333 |
| w21 | 15 | 0.0089 | 2.342 |
| w22 | 55 | -0.017957 | -11.786 |
| w23 | 28 | 0.073363 | 12.945 |
| w24 | 22 | -0.195684 | -21.085 |
| w25 | 1 | -0.110147 | -10.222 |
| w26 | 17 | 0.028211 | 8.96 |
| w27 | 22 | 0.012825 | 13.725 |
| w28 | 0 | None | 0.0 |
| w29 | 45 | -0.070996 | -2.622 |
| w30 | 63 | -0.184623 | -39.579 |
| w31 | 6 | 0.180568 | 23.44 |
| w32 | 9 | 0.21607 | 102.931 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 47 | 0.059102 | 39.664 |
| w9 | 16 | -0.053643 | -1.66 |
| w10 | 9 | -0.104431 | -12.402 |
| w11 | 58 | 0.047337 | 5.278 |
| w12 | 48 | -0.078827 | -30.076 |
| w13 | 24 | 0.031014 | 42.361 |
| w14 | 20 | 0.16921 | 80.455 |
| w15 | 6 | 0.000961 | -7.12 |
| w16 | 2 | 0.337375 | 43.446 |
| w17 | 0 | None | 0.0 |
| w18 | 54 | -0.015207 | 0.386 |
| w19 | 50 | 0.010646 | 9.91 |
| w20 | 21 | 0.18841 | 49.518 |
| w21 | 3 | -0.210026 | -35.596 |
| w22 | 34 | -0.137531 | -16.075 |
| w23 | 61 | -0.143881 | -22.24 |
| w24 | 52 | -0.02993 | -16.61 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.118657 | -1.51 |
| w31 | 14 | 0.202231 | 39.814 |
| w32 | 42 | 0.143006 | 14.604 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 40 | -0.112628 | -1.087 |
| w19 | 50 | -0.096001 | -29.304 |
| w20 | 5 | -0.0096 | 4.956 |
| w21 | 59 | -0.117017 | -10.267 |
| w22 | 51 | 0.001279 | 9.678 |
| w23 | 52 | -0.000854 | -4.943 |
| w24 | 30 | 0.145906 | 95.169 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.07481 | -17.005 |
| w27 | 14 | 0.216796 | -9.665 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | -0.025205 | -9.145 |
| w30 | 55 | -0.051994 | 16.553 |
| w31 | 23 | -0.015895 | 4.813 |
| w32 | 52 | 0.192585 | 84.089 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 50 | -0.022179 | 2.543 |
| w20 | 37 | 0.079166 | 28.475 |
| w21 | 81 | -0.087046 | -24.687 |
| w22 | 60 | 0.028833 | 1.495 |
| w23 | 68 | 0.000813 | 26.993 |
| w24 | 40 | 0.004252 | -1.535 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.040752 | 2.192 |
| w27 | 14 | -0.011898 | -7.917 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | -0.087756 | -22.876 |
| w30 | 19 | 0.026546 | 6.489 |
| w31 | 48 | -0.108034 | -24.548 |
| w32 | 67 | -0.013053 | -1.829 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 37 | -0.098093 | -26.629 |
| w22 | 29 | 0.012255 | -13.502 |
| w23 | 50 | -0.090743 | 0.781 |
| w24 | 47 | -0.017224 | 6.86 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.105491 | -16.419 |
| w27 | 43 | 0.069947 | 12.433 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | 0.023733 | 7.272 |
| w30 | 70 | -0.190045 | 10.317 |
| w31 | 50 | 0.018712 | -16.329 |
| w32 | 48 | -0.035573 | -8.967 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | -0.087979 | 0.567 |
| w23 | 36 | -0.009942 | 0.44 |
| w24 | 55 | -0.04855 | 20.779 |
| w25 | 23 | -0.086986 | -3.194 |
| w26 | 29 | 0.008233 | 2.869 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | 0.024713 | 29.878 |
| w30 | 75 | -0.050685 | 2.497 |
| w31 | 65 | 0.035275 | 23.078 |
| w32 | 52 | 0.103314 | 10.751 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 56 | 0.005591 | 13.385 |
| w24 | 54 | 0.044954 | 3.17 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.01095 | 2.209 |
| w27 | 46 | -0.003424 | -20.11 |
| w28 | 0 | None | 0.0 |
| w29 | 39 | -0.044097 | -13.208 |
| w30 | 17 | -0.02549 | 0.775 |
| w31 | 2 | -0.275516 | -5.472 |
| w32 | 37 | 0.135515 | 22.187 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 50 | 2.6e-05 | 17.1 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.004152 | 1.564 |
| w30 | 17 | 0.144299 | 16.619 |
| w31 | 40 | -0.043046 | 1.117 |
| w32 | 54 | 0.078356 | -2.621 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 20 | -0.06398 | -7.125 |
| w30 | 39 | -0.011103 | -14.259 |
| w31 | 33 | -0.083152 | -9.127 |
| w32 | 16 | 0.067781 | 11.562 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 25 | 0.020858 | 7.888 |
| w32 | 69 | 0.051014 | -47.607 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 28 | -0.072936 | -23.966 |
| w13 | 4 | 0.293848 | 63.081 |
| w14 | 23 | 0.050043 | 30.85 |
| w15 | 8 | -0.04431 | -6.145 |
| w16 | 5 | -0.087041 | -13.269 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | 0.08238 | 5.356 |
| w19 | 51 | 0.060947 | 6.815 |
| w20 | 12 | 0.037993 | 5.286 |
| w21 | 71 | -0.071972 | -4.499 |
| w22 | 60 | -0.092318 | -22.687 |
| w23 | 53 | -0.026506 | 0.594 |
| w24 | 60 | -0.07147 | -17.182 |
| w25 | 5 | 0.024741 | 5.738 |
| w26 | 2 | 0.140975 | -8.448 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.073178 | -24.058 |
| w30 | 23 | 0.088224 | 107.156 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.127903 | 45.958 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 50 | -0.081941 | -20.714 |
| w13 | 32 | -0.010696 | -6.153 |
| w14 | 23 | 0.062879 | 48.788 |
| w15 | 15 | -0.059916 | -4.644 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 53 | -0.039078 | -13.407 |
| w19 | 48 | -0.240739 | -41.129 |
| w20 | 3 | -0.107558 | -0.459 |
| w21 | 51 | -0.071699 | -24.426 |
| w22 | 64 | -0.030572 | -13.733 |
| w23 | 62 | -0.002381 | 8.372 |
| w24 | 69 | -0.121178 | -11.531 |
| w25 | 1 | 0.119439 | 1.675 |
| w26 | 0 | None | 0.0 |
| w27 | 47 | 0.060544 | -18.544 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.251633 | 61.386 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.098902 | 8.603 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 65 | -0.03443 | -2.192 |
| w24 | 52 | -0.078416 | -19.466 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.205991 | 78.714 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | 0.093278 | 24.662 |
| w30 | 35 | -0.023941 | -28.107 |
| w31 | 56 | 0.020471 | 6.317 |
| w32 | 58 | -0.011 | -24.799 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 49 | -0.119876 | -12.567 |
| w25 | 2 | 0.155263 | 29.655 |
| w26 | 3 | -0.044308 | -8.183 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 38 | -0.100328 | -29.695 |
| w30 | 70 | -0.139053 | 3.225 |
| w31 | 31 | -0.023811 | -4.285 |
| w32 | 37 | 0.138001 | 12.316 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | -0.125741 | -16.625 |
| w27 | 43 | -0.033935 | -19.193 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | -0.084571 | -5.734 |
| w30 | 22 | -0.068071 | -11.503 |
| w31 | 40 | -0.007888 | -0.326 |
| w32 | 19 | 0.123718 | 55.564 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 37 | -0.034252 | -12.189 |
| w30 | 17 | -0.163887 | -5.222 |
| w31 | 52 | 0.064475 | 25.643 |
| w32 | 57 | 0.064363 | 8.208 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 40 | -0.066322 | -11.972 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.143094 | -21.48 |
| w27 | 49 | 0.035102 | -11.997 |
| w28 | 0 | None | 0.0 |
| w29 | 53 | -0.065824 | -16.806 |
| w30 | 22 | -0.031433 | -3.692 |
| w31 | 5 | -0.231008 | -4.938 |
| w32 | 50 | -0.04329 | -10.606 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 37 | 0.025814 | 9.52 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.078938 | -10.27 |
| w27 | 47 | -0.029915 | 3.215 |
| w28 | 4 | -0.147901 | -8.326 |
| w29 | 28 | 0.05548 | 5.401 |
| w30 | 62 | -0.047285 | 15.011 |
| w31 | 46 | -0.062891 | -4.05 |
| w32 | 50 | 0.093391 | 64.107 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 17 | 0.222976 | -77.651 |
| w22 | 40 | -0.019299 | 1.912 |
| w23 | 62 | -0.002219 | -7.429 |
| w24 | 71 | -0.020016 | -12.989 |
| w25 | 1 | 0.157336 | 3.852 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.104637 | 29.141 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | -0.01041 | 3.364 |
| w30 | 45 | -0.045981 | 5.421 |
| w31 | 57 | -0.03549 | -1.283 |
| w32 | 54 | 0.078547 | 10.199 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 10 | 0.077792 | 12.29 |
| w32 | 59 | 0.073455 | -0.504 |

