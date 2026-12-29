# Backtest of 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d

- Plan: `../../../../../03_test_plan/night3_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 55 | 0.091662 | 56.036 |
| w7 | 31 | 0.047061 | -0.718 |
| w8 | 22 | 0.134848 | 9.681 |
| w9 | 21 | -0.096731 | -1.482 |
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

- LTCUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 9 | 0.042842 | 14.631 |
| w8 | 31 | 0.178025 | -14.815 |
| w9 | 33 | -0.137033 | -7.759 |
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

- XRPUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1320 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 27 | 0.036349 | 17.708 |
| w17 | 27 | 0.064909 | 23.27 |
| w18 | 20 | -0.082961 | -7.418 |
| w19 | 16 | -0.060475 | -16.173 |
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

- BCHUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 31 | 0.068991 | 34.397 |
| w18 | 15 | 0.086602 | 10.361 |
| w19 | 19 | -0.031558 | -7.968 |
| w20 | 43 | -0.153296 | -17.078 |
| w21 | 25 | -0.212099 | -19.272 |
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

- ETHUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 29 | 0.038899 | -1.123 |
| w12 | 9 | 0.150294 | 6.038 |
| w13 | 30 | 0.046897 | -0.665 |
| w14 | 37 | -0.000453 | 53.184 |
| w15 | 24 | 0.045588 | 10.505 |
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

- ADAUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 38 | -0.083464 | -36.348 |
| w22 | 26 | 0.10615 | 22.008 |
| w23 | 9 | 0.025208 | 4.365 |
| w24 | 33 | -0.124653 | -74.381 |
| w25 | 43 | 0.039352 | -5.238 |
| w26 | 32 | 0.076154 | -2.093 |
| w27 | 21 | 0.140403 | 34.885 |
| w28 | 23 | -0.17458 | -20.254 |
| w29 | 48 | -0.030045 | -3.253 |
| w30 | 32 | 0.0221 | 35.81 |
| w31 | 22 | -0.036925 | -1.654 |
| w32 | 21 | 0.060561 | 18.901 |

- ATOMUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 29 | 0.171375 | 21.732 |
| w23 | 50 | -0.179492 | -32.931 |
| w24 | 48 | 0.143257 | -7.993 |
| w25 | 43 | 0.01415 | -20.735 |
| w26 | 21 | 0.061917 | -54.064 |
| w27 | 31 | -0.029532 | -7.279 |
| w28 | 14 | 0.070021 | -0.245 |
| w29 | 10 | 0.011479 | 2.499 |
| w30 | 20 | 0.002784 | 22.178 |
| w31 | 61 | -0.233692 | -44.522 |
| w32 | 46 | -0.083894 | -31.962 |

- ALGOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 59 | 0.035054 | -3.317 |
| w26 | 34 | 0.120651 | -4.415 |
| w27 | 22 | 0.049648 | 6.316 |
| w28 | 17 | 0.193421 | 12.587 |
| w29 | 10 | 0.016962 | 2.327 |
| w30 | 15 | 0.032366 | 33.706 |
| w31 | 44 | -0.090544 | -31.278 |
| w32 | 50 | -0.085455 | -26.588 |

- TRXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 31 | -0.084869 | -13.52 |
| w26 | 58 | -0.057911 | -24.539 |
| w27 | 45 | -0.134768 | -90.561 |
| w28 | 14 | -0.020588 | -2.621 |
| w29 | 2 | 0.017608 | -7.844 |
| w30 | 1 | -0.082615 | -1.055 |
| w31 | 24 | -0.10987 | -0.438 |
| w32 | 45 | -0.059475 | -6.276 |

- DOTUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 34 | 0.115966 | -18.477 |
| w27 | 40 | -0.067301 | -18.465 |
| w28 | 22 | 0.108313 | 2.159 |
| w29 | 10 | 0.014653 | 0.708 |
| w30 | 19 | 0.024539 | 13.351 |
| w31 | 52 | -0.139015 | -12.058 |
| w32 | 36 | -0.095034 | -18.03 |

- AVAXUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 18 | 0.108035 | 11.649 |
| w31 | 5 | -0.236021 | -2.483 |
| w32 | 18 | 0.07742 | 11.333 |

- NEARUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 51 | 0.145234 | 61.244 |

- SUIUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- ZECUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 35 | -0.189942 | -23.148 |
| w16 | 63 | 0.036238 | 33.241 |
| w17 | 37 | 0.017536 | 4.797 |
| w18 | 11 | 0.143577 | 8.373 |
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

- XMRUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | 0.019955 | 14.484 |
| w16 | 41 | 0.065344 | -4.993 |
| w17 | 37 | 0.133984 | 67.276 |
| w18 | 7 | 0.229042 | 10.073 |
| w19 | 30 | -0.028333 | -3.485 |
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

- CRVUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 30 | 0.103151 | -10.377 |
| w27 | 37 | -0.025221 | -45.527 |
| w28 | 41 | 0.04221 | 9.55 |
| w29 | 16 | 0.054136 | 0.789 |
| w30 | 20 | -0.03191 | 4.804 |
| w31 | 43 | -0.187631 | -17.409 |
| w32 | 38 | 0.111871 | 58.027 |

- AAVEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 44 | 0.185737 | -1.974 |
| w28 | 22 | 0.069772 | -14.874 |
| w29 | 39 | 0.174556 | 6.864 |
| w30 | 20 | 0.08784 | 7.728 |
| w31 | 28 | -0.200051 | -12.027 |
| w32 | 23 | 0.055637 | 18.03 |

- INJUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 18 | -0.085582 | -4.76 |
| w30 | 13 | 0.072667 | -3.498 |
| w31 | 10 | 0.067648 | 3.217 |
| w32 | 53 | 0.093785 | -18.042 |

- LDOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 37 | -0.10571 | -18.743 |
| w32 | 32 | 0.203159 | 71.724 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- FILUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 23 | 0.081635 | 0.96 |
| w28 | 15 | 0.083547 | 8.152 |
| w29 | 13 | -0.071038 | -4.973 |
| w30 | 16 | -0.025682 | -22.64 |
| w31 | 39 | 0.003641 | 21.236 |
| w32 | 15 | 0.060463 | 13.206 |

- GRTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 19 | 0.158949 | 18.907 |
| w28 | 24 | 0.079615 | 28.914 |
| w29 | 44 | -0.251246 | -21.446 |
| w30 | 24 | 0.040803 | 26.536 |
| w31 | 63 | -0.133189 | -18.267 |
| w32 | 30 | 0.084531 | 14.006 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- DOGEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 21 | 0.036929 | 26.451 |
| w25 | 26 | -0.059591 | -26.693 |
| w26 | 28 | 0.126589 | -12.724 |
| w27 | 55 | -0.110212 | -59.908 |
| w28 | 43 | 0.132026 | -0.436 |
| w29 | 6 | 0.081297 | 2.767 |
| w30 | 18 | 0.040625 | 27.835 |
| w31 | 43 | -0.162213 | -25.482 |
| w32 | 20 | -0.050101 | -17.994 |

- PEPEUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
