# Backtest of 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d

- Plan: `../../../../../03_test_plan/retest_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 23 | 0.114892 | 72.011 |
| w11 | 39 | 0.106632 | -9.896 |
| w12 | 29 | 0.219266 | 15.307 |
| w13 | 26 | -0.056692 | -8.308 |
| w14 | 23 | -0.182535 | 39.224 |
| w15 | 35 | -0.066103 | 43.667 |
| w16 | 34 | 0.162627 | 24.322 |
| w17 | 21 | -0.01158 | -16.43 |
| w18 | 8 | 0.024147 | 0.403 |
| w19 | 23 | -0.07946 | -8.846 |
| w20 | 14 | -0.033566 | 3.955 |
| w21 | 23 | -0.167499 | -22.273 |
| w22 | 38 | 0.218096 | 42.095 |
| w23 | 30 | 0.115358 | 16.833 |
| w24 | 32 | 0.006143 | 15.353 |
| w25 | 57 | 0.109388 | 23.807 |
| w26 | 44 | 0.213037 | 40.924 |
| w27 | 49 | 0.16849 | 58.746 |
| w28 | 40 | -0.057867 | -21.767 |
| w29 | 28 | 0.17666 | 24.318 |
| w30 | 39 | 0.306882 | 65.402 |
| w31 | 24 | 0.05661 | -18.264 |
| w32 | 32 | 0.129259 | 27.797 |

- LTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 24 | 0.038432 | 51.419 |
| w11 | 15 | -0.028557 | -0.109 |
| w12 | 12 | 0.202635 | 4.175 |
| w13 | 23 | 0.01135 | 3.17 |
| w14 | 21 | 0.048267 | 43.086 |
| w15 | 36 | 0.083561 | 22.052 |
| w16 | 23 | 0.21824 | 2.309 |
| w17 | 27 | 0.066954 | 20.235 |
| w18 | 14 | 0.002605 | 3.851 |
| w19 | 42 | 0.003972 | -5.034 |
| w20 | 49 | -0.143245 | -28.106 |
| w21 | 30 | 0.036656 | 10.861 |
| w22 | 36 | 0.114302 | -6.465 |
| w23 | 35 | -0.005622 | -7.04 |
| w24 | 20 | 0.14677 | 13.863 |
| w25 | 30 | 0.190726 | 23.562 |
| w26 | 29 | 0.082058 | -1.11 |
| w27 | 38 | 0.03098 | 3.221 |
| w28 | 47 | 0.210307 | 70.495 |
| w29 | 24 | 0.229865 | 24.836 |
| w30 | 22 | -0.040889 | 2.232 |
| w31 | 40 | 0.148071 | 45.242 |
| w32 | 33 | 0.129233 | 47.741 |

- XRPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | 0.15921 | 0.0 |
| w22 | 0 | 0.123496 | 0.0 |
| w23 | 0 | 0.040831 | 0.0 |
| w24 | 0 | 0.120565 | 0.0 |
| w25 | 0 | 0.030541 | 0.0 |
| w26 | 0 | 0.067408 | 0.0 |
| w27 | 8 | -0.025336 | 3.888 |
| w28 | 30 | 0.064469 | 14.634 |
| w29 | 41 | 0.061916 | -6.501 |
| w30 | 41 | 0.076795 | 26.973 |
| w31 | 38 | -0.091571 | -13.023 |
| w32 | 35 | 0.128403 | 27.163 |

- BCHUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 37 | 0.313076 | 21.393 |
| w23 | 36 | 0.11441 | 61.737 |
| w24 | 21 | 0.094886 | 15.801 |
| w25 | 33 | 0.007633 | 1.685 |
| w26 | 32 | 0.079758 | -9.131 |
| w27 | 38 | 0.003842 | -10.261 |
| w28 | 55 | -0.08647 | -28.011 |
| w29 | 17 | 0.069203 | 32.735 |
| w30 | 36 | -0.136787 | -12.095 |
| w31 | 36 | -0.113989 | -18.798 |
| w32 | 29 | 0.004718 | -26.97 |

- ETHUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 33 | 0.270242 | 19.365 |
| w17 | 30 | 0.022365 | 32.364 |
| w18 | 10 | 0.132771 | 9.446 |
| w19 | 44 | -0.04419 | -11.943 |
| w20 | 37 | 0.058607 | 18.228 |
| w21 | 43 | -0.220625 | -41.062 |
| w22 | 23 | 0.123049 | 48.761 |
| w23 | 36 | 0.06301 | 7.217 |
| w24 | 39 | -0.005231 | -20.436 |
| w25 | 43 | -0.099902 | -44.305 |
| w26 | 30 | 0.175283 | 34.93 |
| w27 | 19 | 0.029863 | 9.459 |
| w28 | 31 | 0.133469 | 39.608 |
| w29 | 26 | 0.040059 | -12.205 |
| w30 | 27 | 0.098311 | 12.302 |
| w31 | 30 | -0.100545 | -15.181 |
| w32 | 33 | 0.084712 | 34.164 |

- ADAUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 43 | 0.039352 | -5.238 |
| w26 | 32 | 0.076154 | -2.093 |
| w27 | 21 | 0.140403 | 34.885 |
| w28 | 23 | -0.17458 | -20.254 |
| w29 | 48 | -0.030045 | -3.253 |
| w30 | 32 | 0.0221 | 35.81 |
| w31 | 22 | -0.036925 | -1.654 |
| w32 | 21 | 0.060561 | 18.901 |

- ATOMUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 31 | -0.029532 | -7.279 |
| w28 | 14 | 0.070021 | -0.245 |
| w29 | 10 | 0.011479 | 2.499 |
| w30 | 20 | 0.002784 | 22.178 |
| w31 | 61 | -0.233692 | -44.522 |
| w32 | 46 | -0.083894 | -31.962 |

- ALGOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 10 | 0.016962 | 2.327 |
| w30 | 15 | 0.032366 | 33.706 |
| w31 | 44 | -0.090544 | -31.278 |
| w32 | 50 | -0.085455 | -26.588 |

- TRXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 2 | 0.017608 | -7.844 |
| w30 | 1 | -0.082615 | -1.055 |
| w31 | 24 | -0.10987 | -0.438 |
| w32 | 45 | -0.059475 | -6.276 |

- DOTUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 52 | -0.139015 | -12.058 |
| w32 | 36 | -0.095034 | -18.03 |

- AVAXUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- NEARUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- SUIUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- ZECUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 33 | 0.006329 | 9.24 |
| w20 | 30 | 0.054676 | 12.007 |
| w21 | 33 | -0.035352 | -8.82 |
| w22 | 33 | 0.097912 | 26.04 |
| w23 | 34 | -0.280907 | -60.853 |
| w24 | 39 | 0.037389 | 23.506 |
| w25 | 26 | 0.106731 | 13.531 |
| w26 | 34 | 0.00511 | -13.302 |
| w27 | 49 | 0.045491 | 20.621 |
| w28 | 31 | 0.075293 | -3.013 |
| w29 | 32 | -0.014722 | -11.828 |
| w30 | 43 | -0.049895 | -42.577 |
| w31 | 30 | 0.039743 | -2.565 |
| w32 | 13 | 0.061435 | -5.757 |

- XMRUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 39 | -0.147623 | -44.772 |
| w21 | 27 | -0.222734 | -18.191 |
| w22 | 22 | 0.25408 | 13.2 |
| w23 | 36 | 0.129482 | 32.831 |
| w24 | 35 | 0.157709 | 9.147 |
| w25 | 41 | -0.083098 | -8.986 |
| w26 | 27 | 0.183696 | 7.91 |
| w27 | 40 | 0.069096 | 10.835 |
| w28 | 39 | 0.244999 | 33.892 |
| w29 | 24 | -0.03127 | -26.049 |
| w30 | 59 | 0.159245 | 23.629 |
| w31 | 20 | -0.168067 | -45.865 |
| w32 | 5 | 0.062144 | 3.964 |

- CRVUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 43 | -0.187631 | -17.409 |
| w32 | 38 | 0.111871 | 58.027 |

- AAVEUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 23 | 0.055637 | 18.03 |

- INJUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- LDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- FILUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 39 | 0.003641 | 21.236 |
| w32 | 15 | 0.060463 | 13.206 |

- GRTUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 30 | 0.084531 | 14.006 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- DOGEUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 6 | 0.081297 | 2.767 |
| w30 | 18 | 0.040625 | 27.835 |
| w31 | 43 | -0.162213 | -25.482 |
| w32 | 20 | -0.050101 | -17.994 |

- PEPEUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
