# Backtest of 040-01_agitated-daily-fall-next-day-rebound_1d

- Plan: `../../../../../03_test_plan/night7_chopreversal_run/plans/040-01_agitated-daily-fall-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.21834 | 14.762 |
| w2 | 32 | 0.05211 | 0.731 |
| w3 | 2 | 0.036203 | 2.271 |
| w4 | 26 | -0.103786 | -21.718 |
| w5 | 43 | 0.042404 | 29.215 |
| w6 | 34 | -0.058782 | 2.065 |
| w7 | 40 | 0.005833 | -1.931 |
| w8 | 0 | None | 0.0 |
| w9 | 20 | 0.178107 | 18.146 |
| w10 | 12 | 0.039585 | 2.927 |
| w11 | 44 | -0.072111 | -2.592 |
| w12 | 15 | -0.027261 | -5.708 |
| w13 | 21 | 0.259208 | 27.961 |
| w14 | 15 | 0.046276 | 7.59 |
| w15 | 20 | 0.028039 | 11.182 |
| w16 | 37 | 0.06541 | 16.778 |
| w17 | 41 | 0.196239 | 28.718 |
| w18 | 12 | 0.056713 | 4.599 |
| w19 | 13 | -0.057602 | -6.623 |
| w20 | 26 | 0.098307 | 1.981 |
| w21 | 24 | 0.208064 | 18.06 |
| w22 | 10 | 0.106486 | 7.857 |
| w23 | 0 | None | 0.0 |
| w24 | 23 | 0.264466 | 43.17 |
| w25 | 39 | 0.11409 | 23.974 |
| w26 | 39 | 0.05075 | 0.086 |
| w27 | 18 | 0.055615 | 9.9 |
| w28 | 25 | 0.192933 | 22.427 |
| w29 | 2 | -0.036521 | -0.404 |
| w30 | 34 | -0.000169 | -10.383 |
| w31 | 40 | -0.025031 | -21.836 |
| w32 | 20 | -0.02301 | -4.315 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.064081 | 0.0 |
| w3 | 4 | -0.094522 | -5.083 |
| w4 | 34 | 0.014497 | 8.983 |
| w5 | 43 | -0.021365 | 7.247 |
| w6 | 27 | 0.012592 | 5.414 |
| w7 | 25 | -0.017672 | 0.424 |
| w8 | 0 | None | 0.0 |
| w9 | 27 | 0.178808 | 16.348 |
| w10 | 41 | 0.044923 | 11.965 |
| w11 | 27 | 0.152929 | 16.296 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | 0.060985 | -4.696 |
| w14 | 10 | 0.030032 | 2.97 |
| w15 | 25 | 0.049753 | 11.685 |
| w16 | 44 | -0.094683 | -6.146 |
| w17 | 31 | 0.152329 | 17.766 |
| w18 | 21 | -0.054742 | -10.453 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | 0.089917 | 4.519 |
| w21 | 19 | 0.160189 | 20.066 |
| w22 | 9 | 0.134848 | 9.211 |
| w23 | 22 | 0.02596 | -1.141 |
| w24 | 1 | 0.066606 | 2.17 |
| w25 | 31 | 0.139017 | 30.318 |
| w26 | 26 | 0.118882 | 6.934 |
| w27 | 34 | -0.020872 | -1.12 |
| w28 | 46 | -0.082887 | -12.614 |
| w29 | 11 | 0.065986 | 5.644 |
| w30 | 30 | -0.024777 | -7.821 |
| w31 | 15 | 0.121341 | 5.562 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.081682 | 4.606 |
| w13 | 43 | 0.031877 | -7.083 |
| w14 | 7 | 0.045674 | 4.402 |
| w15 | 32 | 0.000158 | 5.182 |
| w16 | 43 | 0.007462 | 19.988 |
| w17 | 27 | 0.155514 | 11.833 |
| w18 | 4 | -0.031062 | -1.371 |
| w19 | 6 | 0.104946 | 3.809 |
| w21 | 0 | 0.149245 | 0.0 |
| w22 | 0 | 0.104684 | 0.0 |
| w23 | 25 | -0.03563 | 0.248 |
| w24 | 16 | 0.063067 | 7.869 |
| w25 | 35 | -0.014101 | -6.269 |
| w26 | 22 | -0.029154 | -2.676 |
| w27 | 33 | -0.037713 | 14.028 |
| w28 | 43 | 0.027829 | 0.636 |
| w29 | 11 | 0.084342 | 7.347 |
| w30 | 11 | 0.032975 | -1.089 |
| w31 | 17 | 0.283731 | 18.754 |
| w32 | 5 | -0.008051 | -0.847 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 40 | 0.076763 | 10.26 |
| w14 | 3 | 0.024274 | 0.732 |
| w15 | 24 | 0.065085 | 3.043 |
| w16 | 44 | 0.010918 | 11.706 |
| w17 | 30 | 0.301874 | 41.656 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.083102 | 2.056 |
| w20 | 50 | 0.084851 | -7.543 |
| w21 | 21 | 0.334225 | 27.191 |
| w22 | 0 | None | 0.0 |
| w23 | 22 | 0.142232 | 26.481 |
| w24 | 28 | 0.204133 | 26.718 |
| w25 | 40 | 0.03583 | 2.4 |
| w26 | 31 | -0.056477 | -15.766 |
| w27 | 21 | 0.000701 | -0.577 |
| w28 | 23 | -0.092801 | -14.626 |
| w29 | 4 | -0.01286 | -0.158 |
| w30 | 22 | 0.062196 | 2.986 |
| w31 | 14 | 0.24164 | 15.79 |
| w32 | 23 | -0.003598 | -14.4 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 24 | -0.087489 | -10.875 |
| w8 | 0 | None | 0.0 |
| w9 | 41 | 0.175631 | 18.992 |
| w10 | 16 | 0.175541 | 11.606 |
| w11 | 20 | 0.03331 | 3.64 |
| w12 | 13 | 0.044206 | 1.654 |
| w13 | 32 | 0.01459 | -9.503 |
| w14 | 16 | 0.040661 | 6.955 |
| w15 | 23 | 0.01191 | 0.879 |
| w16 | 33 | 0.08398 | 23.221 |
| w17 | 36 | 0.086284 | 17.141 |
| w18 | 9 | 0.067439 | 5.229 |
| w19 | 13 | -0.146887 | -13.543 |
| w20 | 47 | 0.041611 | -8.666 |
| w21 | 23 | 0.284552 | 28.685 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.171161 | 22.958 |
| w25 | 35 | -0.082026 | -13.615 |
| w26 | 42 | 0.094915 | -0.022 |
| w27 | 34 | 0.0086 | 5.532 |
| w28 | 47 | 0.080735 | -2.253 |
| w29 | 17 | 0.134424 | 22.21 |
| w30 | 22 | 0.041001 | -0.939 |
| w31 | 21 | -0.065488 | -17.005 |
| w32 | 10 | -0.007856 | -1.874 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 32 | 0.117881 | 26.963 |
| w17 | 25 | 0.143614 | 27.249 |
| w18 | 10 | 0.03428 | -0.642 |
| w19 | 12 | -0.182674 | -15.658 |
| w20 | 29 | 0.066363 | -0.348 |
| w21 | 14 | 0.186422 | 10.129 |
| w22 | 4 | 0.068458 | 3.945 |
| w23 | 20 | 0.055064 | 1.794 |
| w24 | 15 | 0.111881 | 18.08 |
| w25 | 49 | 0.085652 | 1.231 |
| w26 | 33 | 0.076675 | 2.338 |
| w27 | 19 | -0.037571 | 2.183 |
| w28 | 50 | -0.016159 | -7.075 |
| w29 | 12 | 0.140349 | 10.318 |
| w30 | 22 | 0.011281 | -8.317 |
| w31 | 22 | 0.030063 | -2.108 |
| w32 | 17 | 0.007874 | -3.918 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | 0.208689 | 29.295 |
| w19 | 7 | 0.174965 | 7.071 |
| w20 | 18 | -0.003032 | -3.839 |
| w21 | 25 | 0.1767 | 15.036 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.159018 | 19.851 |
| w25 | 45 | -0.090584 | -22.508 |
| w26 | 43 | -0.007308 | -24.429 |
| w27 | 39 | -0.064836 | -9.066 |
| w28 | 51 | -0.057978 | -16.47 |
| w29 | 3 | -0.001535 | -0.634 |
| w30 | 25 | 0.036912 | -6.638 |
| w31 | 14 | -0.0925 | -7.699 |
| w32 | 15 | -0.052581 | -9.023 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 24 | 0.007821 | -5.601 |
| w21 | 20 | -0.019847 | -9.688 |
| w22 | 26 | -0.117312 | -15.425 |
| w23 | 12 | -0.029346 | -11.277 |
| w24 | 16 | 0.081069 | 12.712 |
| w25 | 43 | -0.05715 | -17.528 |
| w26 | 24 | -0.060731 | -14.318 |
| w27 | 24 | 0.057973 | 15.377 |
| w28 | 46 | 0.008777 | -9.027 |
| w29 | 24 | -0.015027 | -3.642 |
| w30 | 1 | 0.013645 | -0.046 |
| w31 | 28 | 0.030769 | -0.793 |
| w32 | 3 | -0.03348 | -2.87 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.097898 | 3.846 |
| w22 | 24 | 0.113325 | 11.827 |
| w23 | 12 | -0.059713 | -5.741 |
| w24 | 15 | 0.038818 | 4.776 |
| w25 | 18 | 0.096463 | 9.513 |
| w26 | 19 | -0.041913 | -2.942 |
| w27 | 31 | -0.071954 | -7.344 |
| w28 | 45 | 0.032127 | 1.443 |
| w29 | 3 | 0.108388 | 5.104 |
| w30 | 12 | 0.298051 | 16.863 |
| w31 | 3 | 0.142261 | 4.505 |
| w32 | 11 | -0.033383 | -4.834 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.061458 | -5.193 |
| w23 | 0 | None | 0.0 |
| w24 | 23 | 0.092993 | 14.158 |
| w25 | 44 | -0.011386 | -13.262 |
| w26 | 41 | -0.121796 | -30.176 |
| w27 | 26 | -0.017501 | 2.773 |
| w28 | 39 | -0.139513 | -22.543 |
| w29 | 22 | -0.010832 | -6.699 |
| w30 | 29 | -0.019311 | -12.588 |
| w31 | 34 | 0.052286 | -0.867 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 34 | -0.007147 | -9.014 |
| w27 | 24 | -0.027887 | 2.13 |
| w28 | 46 | -0.022332 | -13.124 |
| w29 | 7 | -0.015456 | -1.016 |
| w30 | 19 | 0.004366 | -4.07 |
| w31 | 16 | -0.038183 | -4.746 |
| w32 | 5 | 0.171251 | 7.811 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 17 | -0.04732 | -3.433 |
| w28 | 34 | 0.083941 | -0.882 |
| w29 | 14 | -0.073209 | -6.659 |
| w30 | 24 | -0.11457 | -18.858 |
| w31 | 27 | -0.063762 | -6.749 |
| w32 | 20 | -0.039913 | -2.198 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 28 | 0.017369 | -5.753 |
| w31 | 17 | 0.169993 | 10.966 |
| w32 | 8 | -0.091407 | -9.194 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | 0.160206 | 4.009 |
| w11 | 29 | 0.053706 | 0.915 |
| w12 | 23 | 0.125429 | 7.462 |
| w13 | 48 | 0.021893 | 9.158 |
| w14 | 21 | -0.048847 | -2.916 |
| w15 | 27 | 0.014588 | -6.055 |
| w16 | 37 | 0.016867 | 17.87 |
| w17 | 36 | 0.23555 | 31.221 |
| w18 | 28 | 0.002941 | -0.049 |
| w19 | 15 | 0.141169 | 10.667 |
| w20 | 36 | 0.130237 | 7.578 |
| w21 | 9 | 0.209174 | 15.479 |
| w22 | 6 | -0.033887 | -1.441 |
| w23 | 17 | 0.107344 | 9.468 |
| w24 | 10 | 0.102736 | 7.663 |
| w25 | 56 | 0.041557 | -6.191 |
| w26 | 38 | -0.068347 | -4.889 |
| w27 | 40 | -0.02664 | 4.46 |
| w28 | 44 | -0.088222 | -18.12 |
| w29 | 13 | -0.060982 | -5.152 |
| w30 | 39 | -0.055312 | 8.25 |
| w31 | 57 | -0.097362 | -16.884 |
| w32 | 22 | -0.068641 | -2.06 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 29 | 0.003776 | -0.719 |
| w12 | 2 | 0.03494 | 0.551 |
| w13 | 31 | 0.079767 | 0.342 |
| w14 | 5 | 0.089388 | 6.606 |
| w15 | 22 | -0.032179 | -5.416 |
| w16 | 36 | 0.024787 | 20.485 |
| w17 | 36 | 0.227858 | 36.933 |
| w18 | 10 | -0.000264 | -3.021 |
| w19 | 26 | -0.061794 | -12.18 |
| w20 | 30 | 0.012362 | -5.732 |
| w21 | 10 | 0.107367 | 5.976 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.0538 | 2.62 |
| w25 | 47 | 0.25127 | 44.555 |
| w26 | 26 | 0.140868 | 16.698 |
| w27 | 19 | 0.093073 | 11.334 |
| w28 | 25 | 0.092814 | 11.051 |
| w29 | 28 | -0.187471 | -23.235 |
| w30 | 34 | -0.088538 | -6.949 |
| w31 | 24 | 0.037383 | -0.028 |
| w32 | 21 | -0.042802 | -2.678 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.068211 | -4.216 |
| w23 | 1 | 0.066974 | 0.429 |
| w24 | 17 | 0.105541 | 11.939 |
| w25 | 38 | 0.031508 | -6.41 |
| w26 | 42 | 0.126716 | 8.014 |
| w27 | 24 | 0.112669 | 29.921 |
| w28 | 47 | 0.026146 | 1.473 |
| w29 | 1 | 0.052056 | 2.041 |
| w30 | 14 | -0.026699 | -9.855 |
| w31 | 13 | 0.018964 | -2.298 |
| w32 | 18 | 0.066539 | 7.481 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.158029 | 11.92 |
| w24 | 32 | 0.0331 | 10.691 |
| w25 | 41 | -0.053435 | -16.911 |
| w26 | 32 | -0.047007 | -2.888 |
| w27 | 38 | 0.061351 | 21.942 |
| w28 | 46 | 0.060287 | -0.697 |
| w29 | 1 | 0.052219 | 1.209 |
| w30 | 22 | 0.055681 | -1.654 |
| w31 | 16 | 0.102334 | 5.034 |
| w32 | 24 | -0.071841 | -6.214 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 33 | 0.075247 | -3.038 |
| w26 | 32 | 0.005885 | -7.296 |
| w27 | 23 | 0.038829 | 3.914 |
| w28 | 36 | -0.026835 | -15.264 |
| w29 | 14 | -0.082811 | -8.638 |
| w30 | 30 | 0.065101 | -5.382 |
| w31 | 11 | -0.093509 | -7.455 |
| w32 | 19 | -0.058951 | -5.829 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 22 | -0.020471 | 0.282 |
| w28 | 38 | -0.061319 | -13.923 |
| w29 | 8 | -0.073281 | -6.259 |
| w30 | 16 | 0.111734 | 6.305 |
| w31 | 19 | -0.077205 | -13.327 |
| w32 | 12 | 0.006563 | -0.678 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 32 | 0.070226 | 12.341 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.041439 | 4.429 |
| w25 | 46 | -0.040948 | -13.938 |
| w26 | 32 | 0.075044 | -1.7 |
| w27 | 23 | -0.009055 | 2.293 |
| w28 | 32 | -0.033262 | -12.987 |
| w29 | 4 | 0.134779 | 6.317 |
| w30 | 33 | -0.108324 | -16.388 |
| w31 | 26 | 0.09831 | 2.787 |
| w32 | 24 | -0.076909 | -14.088 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 23 | 0.086967 | 10.872 |
| w25 | 54 | 0.007456 | 1.65 |
| w26 | 37 | 0.00854 | -10.957 |
| w27 | 20 | -0.0127 | 0.334 |
| w28 | 35 | -0.109964 | -23.23 |
| w29 | 15 | -0.096996 | -11.083 |
| w30 | 23 | -0.034042 | -15.56 |
| w31 | 12 | 0.228869 | 11.198 |
| w32 | 6 | 0.120558 | 5.941 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 28 | 0.223787 | 18.995 |
| w21 | 23 | -0.002469 | -1.862 |
| w22 | 13 | -0.171082 | -12.07 |
| w23 | 2 | 0.11427 | 4.224 |
| w24 | 15 | 0.057352 | 5.389 |
| w25 | 39 | -0.02535 | -0.656 |
| w26 | 51 | -0.039365 | -12.785 |
| w27 | 28 | -0.105418 | -0.798 |
| w28 | 48 | -0.003171 | -11.547 |
| w29 | 26 | 0.046852 | 8.788 |
| w30 | 14 | 0.037419 | -0.301 |
| w31 | 18 | -0.011775 | -1.859 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 10 | 0.035872 | -1.279 |
| w31 | 36 | -0.000501 | -3.286 |
| w32 | 6 | 0.025963 | 0.599 |

