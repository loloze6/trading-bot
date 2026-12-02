# Backtest of 040-01_rising-swing-scaled-weeks-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/040-01_rising-swing-scaled-weeks-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | -0.003795 | 11.296 |
| w2 | 17 | 0.108627 | 61.319 |
| w3 | 35 | -0.036071 | 116.09 |
| w4 | 26 | -0.053154 | -20.841 |
| w5 | 24 | 0.107459 | 118.426 |
| w6 | 24 | 0.121652 | 116.236 |
| w7 | 4 | -0.082794 | -18.457 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.066089 | -0.476 |
| w11 | 30 | 0.041645 | 46.135 |
| w12 | 5 | -0.013341 | -20.346 |
| w13 | 3 | -0.097262 | -12.782 |
| w14 | 17 | 0.042369 | 35.215 |
| w15 | 26 | 0.11744 | 142.566 |
| w16 | 25 | -0.049854 | 12.567 |
| w17 | 1 | -0.219947 | -8.37 |
| w18 | 9 | -0.101621 | -9.32 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.207027 | 6.04 |
| w23 | 7 | 0.040931 | 1.521 |
| w24 | 14 | -0.084314 | 16.723 |
| w25 | 20 | 0.124854 | 56.338 |
| w26 | 10 | -0.072916 | -18.909 |
| w27 | 19 | 0.052016 | 48.091 |
| w28 | 7 | -0.05974 | -10.093 |
| w29 | 19 | 0.007128 | 1.74 |
| w30 | 13 | -0.109425 | -13.018 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.049849 | 0.0 |
| w2 | 6 | 0.111297 | 41.284 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | -0.020518 | 9.901 |
| w5 | 23 | 0.076468 | 66.47 |
| w6 | 24 | 0.099527 | 101.366 |
| w7 | 8 | -0.031123 | -6.874 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.063958 | 5.282 |
| w11 | 16 | 0.008037 | 2.63 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.137132 | -14.288 |
| w14 | 4 | -0.005333 | -1.73 |
| w15 | 11 | 0.029342 | 47.076 |
| w16 | 28 | -0.092871 | 13.732 |
| w17 | 6 | -0.105464 | -32.373 |
| w18 | 2 | -0.141926 | -12.253 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.057647 | -13.779 |
| w22 | 20 | 0.007757 | 10.482 |
| w23 | 5 | -0.070972 | -27.932 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.214353 | -11.251 |
| w26 | 7 | -0.079079 | -11.184 |
| w27 | 7 | 0.039515 | 15.384 |
| w28 | 11 | -0.103979 | -19.291 |
| w29 | 5 | -0.122363 | -8.655 |
| w30 | 7 | -0.414897 | -25.364 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.176842 | -13.689 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.094042 | -7.943 |
| w14 | 3 | -0.025278 | -11.774 |
| w15 | 19 | 0.199813 | 194.311 |
| w16 | 17 | 0.012721 | 62.168 |
| w17 | 5 | -0.098536 | -3.121 |
| w18 | 10 | -0.202882 | -7.637 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.10564 | 0.0 |
| w22 | 5 | -0.008196 | -6.884 |
| w23 | 10 | -0.049661 | 17.577 |
| w24 | 9 | -0.208154 | -15.221 |
| w25 | 4 | -0.078983 | -1.448 |
| w26 | 1 | -0.094747 | -1.507 |
| w27 | 9 | 0.096181 | 26.651 |
| w28 | 11 | -0.129294 | -12.193 |
| w29 | 10 | -0.056861 | -0.546 |
| w30 | 4 | -0.142351 | -5.16 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.028057 | -1.447 |
| w11 | 21 | -0.146728 | -24.124 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.036674 | -9.929 |
| w14 | 2 | -0.04941 | -5.46 |
| w15 | 6 | -0.023658 | 3.231 |
| w16 | 26 | 0.034971 | 57.377 |
| w17 | 4 | -0.07405 | -11.406 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.128012 | -16.064 |
| w23 | 2 | -0.063788 | -7.337 |
| w24 | 23 | -0.16696 | -9.472 |
| w25 | 21 | 0.020053 | 52.1 |
| w26 | 6 | -0.046274 | -13.489 |
| w27 | 7 | -0.004707 | 0.569 |
| w28 | 1 | -0.092527 | -1.641 |
| w29 | 6 | -0.100646 | 14.247 |
| w30 | 9 | -0.13258 | -8.979 |
| w31 | 5 | -0.037571 | -6.734 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 24 | 0.20217 | 183.665 |
| w5 | 31 | 0.119782 | 112.58 |
| w6 | 21 | 0.041651 | 48.977 |
| w7 | 11 | -0.020342 | -2.923 |
| w8 | 2 | -0.028571 | -2.779 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.073838 | -3.247 |
| w11 | 16 | 0.033714 | 3.392 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.122232 | -21.03 |
| w14 | 19 | 0.090608 | 81.894 |
| w15 | 21 | 0.017957 | 49.833 |
| w16 | 28 | -0.005569 | 80.156 |
| w17 | 13 | 0.001237 | 7.152 |
| w18 | 24 | 0.004573 | -4.781 |
| w19 | 1 | -0.037432 | -1.438 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.124194 | 5.195 |
| w23 | 16 | -0.154484 | -13.099 |
| w24 | 10 | -0.055611 | 5.376 |
| w25 | 15 | 0.137786 | 46.413 |
| w26 | 8 | 0.016846 | 1.026 |
| w27 | 5 | -0.043122 | -2.259 |
| w28 | 1 | -0.136974 | -1.51 |
| w29 | 10 | -0.104633 | 8.593 |
| w30 | 5 | -0.157188 | -11.186 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.169168 | -28.93 |
| w14 | 22 | -0.046556 | 39.882 |
| w15 | 9 | -0.106245 | -4.856 |
| w16 | 28 | 0.108787 | 105.902 |
| w17 | 15 | 0.068045 | 71.884 |
| w18 | 8 | -0.112869 | -11.459 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.173771 | -14.315 |
| w23 | 2 | -0.101484 | -18.143 |
| w24 | 10 | 0.105377 | 46.986 |
| w25 | 17 | 0.11695 | 15.403 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.002074 | 2.377 |
| w28 | 4 | -0.049266 | -3.281 |
| w29 | 2 | -0.015883 | -0.811 |
| w30 | 6 | -0.090072 | -3.397 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | -0.088873 | -9.568 |
| w16 | 14 | 0.053213 | 88.351 |
| w17 | 5 | -0.138672 | -30.044 |
| w18 | 7 | -0.127845 | 12.731 |
| w19 | 4 | -0.02454 | -8.238 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.124229 | -4.079 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.047061 | 10.679 |
| w25 | 20 | 0.106675 | 21.772 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.192807 | -26.783 |
| w28 | 1 | -0.176476 | -1.081 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.175774 | -23.855 |
| w18 | 12 | -0.179906 | -10.026 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.090846 | 34.882 |
| w25 | 22 | 0.098889 | 19.045 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.079986 | -3.02 |
| w28 | 6 | -0.068144 | -3.179 |
| w29 | 2 | -0.077202 | -3.906 |
| w30 | 2 | -0.161866 | -2.904 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.150309 | -17.432 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.065088 | -22.107 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.100465 | -2.746 |
| w23 | 33 | 0.0187 | 15.483 |
| w24 | 31 | -0.033045 | 58.178 |
| w25 | 13 | 0.075334 | 48.049 |
| w26 | 16 | -0.150574 | -29.154 |
| w27 | 21 | 0.037468 | 155.475 |
| w28 | 15 | -0.146362 | 1.843 |
| w29 | 34 | -0.013875 | 35.605 |
| w30 | 3 | -0.098726 | -8.259 |
| w31 | 7 | -0.037965 | 4.554 |
| w32 | 23 | 0.13829 | 14.291 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.12867 | -14.765 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.073021 | 28.304 |
| w25 | 21 | 0.125971 | 23.152 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.147245 | -22.587 |
| w28 | 1 | -0.11109 | -1.151 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.048967 | 45.166 |
| w25 | 11 | 0.069033 | 18.081 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.025776 | 6.907 |
| w28 | 1 | -0.08829 | -1.749 |
| w29 | 1 | -0.021707 | -0.601 |
| w30 | 9 | 0.061114 | 1.044 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.066787 | 36.36 |
| w25 | 23 | 0.091022 | 62.685 |
| w26 | 6 | -0.033905 | -11.465 |
| w27 | 4 | -0.064333 | -12.879 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.010205 | -8.684 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.075969 | -2.446 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 22 | -0.159672 | 15.758 |
| w28 | 5 | -0.110399 | -12.253 |
| w29 | 7 | -0.159295 | -9.51 |
| w30 | 6 | -0.109248 | -4.74 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.0322 | -3.109 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.074804 | -8.752 |
| w14 | 16 | 0.020923 | 44.824 |
| w15 | 5 | -0.108441 | -12.382 |
| w16 | 19 | -0.100778 | 43.701 |
| w17 | 4 | -0.144998 | -19.8 |
| w18 | 5 | -0.042909 | -11.651 |
| w19 | 2 | -0.058585 | -3.959 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.120219 | -4.876 |
| w25 | 2 | -0.102314 | -6.743 |
| w26 | 8 | -0.069051 | 2.665 |
| w27 | 11 | -0.060708 | 35.447 |
| w28 | 2 | -0.237864 | -2.706 |
| w29 | 1 | -0.105957 | -5.099 |
| w30 | 26 | 0.142496 | 323.746 |
| w31 | 4 | -0.132087 | -9.331 |
| w32 | 10 | 0.013973 | 40.37 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | -0.159988 | -22.691 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.117835 | -20.751 |
| w14 | 14 | 0.005627 | 42.574 |
| w15 | 22 | 0.001601 | 27.859 |
| w16 | 28 | 0.042193 | 43.047 |
| w17 | 9 | -0.015551 | -18.505 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.033611 | -1.039 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.070745 | -9.09 |
| w23 | 2 | -0.081654 | -1.978 |
| w24 | 11 | -0.135738 | -12.569 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.150421 | -10.454 |
| w27 | 9 | -0.083037 | -21.426 |
| w28 | 20 | 0.059657 | 27.814 |
| w29 | 14 | 0.156949 | 28.728 |
| w30 | 15 | -0.194961 | 3.922 |
| w31 | 5 | -0.082018 | -14.066 |
| w32 | 3 | 0.120015 | 28.874 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.104657 | -7.392 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.137927 | -8.575 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.029255 | -10.939 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.090081 | -9.757 |
| w28 | 1 | -0.006469 | -0.107 |
| w29 | 11 | -0.061294 | -7.384 |
| w30 | 2 | -0.160513 | -1.074 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.025652 | 6.149 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.140497 | -5.92 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.227496 | -2.458 |
| w25 | 19 | 0.052159 | -6.324 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.095735 | 64.629 |
| w28 | 3 | -0.063538 | -4.196 |
| w29 | 13 | -0.112484 | -9.451 |
| w30 | 3 | -0.066722 | -3.479 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | -0.064815 | 29.01 |
| w23 | 16 | 0.027383 | -6.127 |
| w24 | 17 | 0.140881 | 261.397 |
| w25 | 7 | -0.000722 | 0.697 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.044908 | -5.544 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.084434 | -6.579 |
| w30 | 5 | -0.113698 | -7.826 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.162409 | -21.283 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.184429 | -12.891 |
| w25 | 14 | -0.001077 | -20.619 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.094791 | -6.123 |
| w28 | 7 | -0.09083 | -11.576 |
| w29 | 1 | -0.028814 | -0.717 |
| w30 | 4 | -0.171868 | -3.49 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.105364 | -8.291 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.072793 | -5.453 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.040846 | 15.442 |
| w25 | 15 | 0.139354 | 16.531 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.003582 | -5.92 |
| w28 | 3 | -0.08917 | -3.075 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.095902 | -12.067 |
| w23 | 6 | -0.010768 | -26.839 |
| w24 | 6 | -0.040141 | 13.659 |
| w25 | 14 | 0.198373 | 60.958 |
| w26 | 7 | 0.004561 | -12.678 |
| w27 | 2 | -0.23052 | -28.309 |
| w28 | 1 | -0.11603 | -2.665 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.082184 | 4.769 |
| w18 | 2 | -0.099948 | -2.346 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.067389 | -6.759 |
| w22 | 4 | -0.065509 | -3.302 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.028048 | 9.946 |
| w25 | 16 | 0.120052 | 97.766 |
| w26 | 4 | -0.057178 | -13.556 |
| w27 | 11 | 0.193033 | 84.187 |
| w28 | 3 | -0.045663 | -4.656 |
| w29 | 2 | -0.001365 | -0.248 |
| w30 | 7 | -0.066847 | -9.164 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 7 | -0.095409 | 5.924 |
| w28 | 2 | -0.156512 | -4.433 |
| w29 | 2 | -0.028512 | 0.452 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

