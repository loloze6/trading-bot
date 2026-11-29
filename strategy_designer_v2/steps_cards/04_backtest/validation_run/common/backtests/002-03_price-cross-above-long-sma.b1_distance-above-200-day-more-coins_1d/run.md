# Backtest of 002-03_price-cross-above-long-sma.b1_distance-above-200-day-more-coins_1d

- Plan: `../../../../../03_test_plan/validation_run/plans/002-03_price-cross-above-long-sma.b1_distance-above-200-day-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | -0.20095 | -17.091 |
| w2 | 19 | -0.074839 | 21.49 |
| w3 | 23 | -0.001673 | 53.767 |
| w4 | 27 | -0.16969 | -9.197 |
| w5 | 22 | -0.094919 | 132.175 |
| w6 | 24 | -0.090612 | 83.272 |
| w7 | 9 | -0.082151 | -8.921 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.050942 | 0.718 |
| w11 | 18 | 0.017044 | 82.931 |
| w12 | 3 | -0.018482 | -3.191 |
| w13 | 10 | -0.106279 | -7.61 |
| w14 | 29 | -0.149427 | 12.653 |
| w15 | 14 | 0.094842 | 194.943 |
| w16 | 16 | 0.030918 | 63.71 |
| w17 | 3 | -0.150132 | -8.169 |
| w18 | 29 | -0.099463 | -19.5 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.189079 | 10.309 |
| w23 | 16 | -0.021614 | -5.509 |
| w24 | 12 | -0.03225 | 46.641 |
| w25 | 23 | 0.045516 | 56.425 |
| w26 | 9 | -0.014005 | -1.003 |
| w27 | 10 | -0.010936 | 49.098 |
| w28 | 17 | -0.045014 | -10.552 |
| w29 | 28 | -0.184042 | -6.862 |
| w30 | 19 | 0.021679 | -5.879 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.038945 | 2.912 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.036553 | 0.0 |
| w2 | 24 | -0.021341 | -0.404 |
| w3 | 8 | -0.131544 | -8.188 |
| w4 | 27 | 0.115834 | 88.449 |
| w5 | 11 | 0.011226 | 68.006 |
| w6 | 14 | 0.015653 | 30.856 |
| w7 | 14 | -0.123211 | -8.547 |
| w8 | 0 | -0.017723 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | -0.083054 | 6.475 |
| w11 | 25 | 0.104825 | 15.051 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.099487 | -7.925 |
| w14 | 19 | -0.068853 | -4.673 |
| w15 | 23 | 0.06799 | 63.762 |
| w16 | 22 | -0.083193 | 38.266 |
| w17 | 5 | -0.066883 | -8.189 |
| w18 | 20 | -0.150248 | -19.513 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.089517 | -4.356 |
| w22 | 34 | -0.149992 | -8.072 |
| w23 | 18 | -0.165095 | -12.265 |
| w24 | 0 | -0.241789 | 0.0 |
| w25 | 22 | -0.027402 | -1.891 |
| w26 | 8 | -0.035355 | -2.623 |
| w27 | 15 | 0.009956 | 24.204 |
| w28 | 28 | -0.016099 | -8.764 |
| w29 | 22 | -0.128369 | -11.288 |
| w30 | 17 | -0.096419 | -24.781 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.09669 | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 500 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 32 | -0.110303 | -17.385 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.077685 | -4.809 |
| w14 | 9 | 0.047024 | 21.556 |
| w15 | 27 | 0.019055 | 51.587 |
| w16 | 30 | -0.042015 | 72.105 |
| w17 | 19 | -0.162379 | -16.827 |
| w18 | 11 | -0.203686 | -11.038 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.184623 | 0.0 |
| w22 | 15 | -0.115104 | -10.822 |
| w23 | 30 | -0.129411 | 23.052 |
| w24 | 16 | -0.123237 | -3.897 |
| w25 | 31 | -0.160543 | -25.451 |
| w26 | 21 | -0.172163 | -14.931 |
| w27 | 18 | 0.190042 | 226.07 |
| w28 | 9 | -0.015072 | -3.741 |
| w29 | 13 | -0.152555 | -8.221 |
| w30 | 10 | -0.026928 | -11.122 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.075756 | -1.754 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | -0.121908 | -2.592 |
| w11 | 18 | -0.036194 | -4.407 |
| w12 | 0 | -0.016212 | 0.0 |
| w13 | 16 | -0.088158 | -8.794 |
| w14 | 15 | -0.170751 | -9.175 |
| w15 | 43 | -0.089672 | -18.698 |
| w16 | 20 | -0.06763 | 97.591 |
| w17 | 9 | -0.049598 | -4.049 |
| w18 | 4 | -0.211687 | -3.589 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.320864 | -9.801 |
| w23 | 12 | -0.002034 | 39.64 |
| w24 | 19 | -0.156722 | -1.07 |
| w25 | 18 | 0.047406 | 63.887 |
| w26 | 11 | 0.012066 | -5.322 |
| w27 | 20 | -0.09918 | -7.443 |
| w28 | 15 | -0.085159 | -8.824 |
| w29 | 21 | -0.107367 | 10.714 |
| w30 | 28 | -0.125066 | -15.768 |
| w31 | 8 | -0.040258 | -4.533 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | 0.11797 | 320.968 |
| w5 | 13 | 0.059279 | 118.423 |
| w6 | 8 | -0.064835 | 8.052 |
| w7 | 16 | -0.046031 | 0.478 |
| w8 | 2 | -0.012111 | -1.411 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.091273 | -2.605 |
| w11 | 23 | 0.012037 | 10.611 |
| w12 | 1 | -0.039856 | -1.302 |
| w13 | 18 | -0.096052 | -11.971 |
| w14 | 23 | 0.003652 | 87.489 |
| w15 | 32 | -0.311562 | 5.285 |
| w16 | 13 | -0.007374 | 122.742 |
| w17 | 13 | -0.082752 | -2.472 |
| w18 | 18 | -0.201978 | -11.351 |
| w19 | 2 | -0.08041 | -1.588 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.210177 | -2.597 |
| w23 | 25 | -0.057999 | -11.467 |
| w24 | 16 | -0.049476 | 10.53 |
| w25 | 22 | 0.005559 | 30.171 |
| w26 | 9 | 0.00655 | -2.133 |
| w27 | 17 | -0.128822 | -6.484 |
| w28 | 15 | -0.041109 | -8.84 |
| w29 | 9 | 0.005844 | 56.35 |
| w30 | 12 | -0.009178 | -12.347 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.033235 | 2.236 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | -0.002066 | 79.844 |
| w15 | 22 | -0.209231 | -8.292 |
| w16 | 14 | 0.019942 | 186.674 |
| w17 | 17 | -0.081578 | 6.273 |
| w18 | 4 | -0.083775 | -7.238 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.130198 | -4.889 |
| w23 | 6 | -0.079954 | -5.847 |
| w24 | 16 | 0.073367 | 85.897 |
| w25 | 25 | -0.013486 | -17.596 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.056585 | 72.793 |
| w28 | 18 | -0.098896 | -16.895 |
| w29 | 16 | -0.102816 | -12.146 |
| w30 | 16 | 0.013838 | -13.284 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.047027 | 0.0 |

- ATOMUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 32 | -0.154696 | 63.467 |
| w17 | 13 | -0.132398 | -13.078 |
| w18 | 34 | -0.167637 | -9.571 |
| w19 | 16 | -0.056354 | -7.412 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.135373 | -4.088 |
| w22 | 29 | -0.211519 | -18.608 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | -0.124692 | -8.223 |
| w25 | 25 | -0.040319 | -11.312 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.095346 | -6.094 |
| w28 | 8 | -0.091983 | -5.591 |
| w29 | 9 | -0.260548 | -9.081 |
| w30 | 4 | -0.006187 | -1.358 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.099857 | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 46 | -0.262262 | -18.328 |
| w19 | 3 | -0.125425 | -3.621 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.210001 | -2.071 |
| w22 | 0 | -0.227238 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.040641 | 30.669 |
| w25 | 28 | -0.073899 | -15.538 |
| w26 | 0 | -0.038587 | 0.0 |
| w27 | 9 | 0.054086 | 59.376 |
| w28 | 14 | -0.037985 | -13.633 |
| w29 | 19 | -0.182929 | -9.855 |
| w30 | 6 | -0.022914 | -3.286 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.145684 | -1.78 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 24 | -0.213139 | -18.751 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | -0.259722 | -13.897 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.305563 | -21.317 |
| w23 | 33 | -0.118764 | 1.019 |
| w24 | 33 | -0.220875 | 49.034 |
| w25 | 24 | 0.005861 | 3.424 |
| w26 | 22 | -0.00737 | 11.396 |
| w27 | 14 | 0.016737 | 310.197 |
| w28 | 21 | -0.152461 | -7.379 |
| w29 | 20 | -0.06176 | 32.29 |
| w30 | 12 | -0.028585 | -12.074 |
| w31 | 16 | -0.032521 | 3.939 |
| w32 | 34 | -0.041969 | -7.332 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | -0.054634 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.30582 | -11.99 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.084764 | 45.972 |
| w25 | 29 | -0.007829 | -14.208 |
| w26 | 0 | -0.070895 | 0.0 |
| w27 | 16 | -0.06265 | 0.291 |
| w28 | 9 | -0.078027 | -6.884 |
| w29 | 0 | -0.119639 | 0.0 |
| w30 | 9 | -0.072463 | -6.73 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.125088 | 116.738 |
| w25 | 19 | -0.032538 | -6.169 |
| w26 | 0 | -0.073802 | 0.0 |
| w27 | 17 | -0.053295 | 4.194 |
| w28 | 9 | -0.038661 | -5.948 |
| w29 | 10 | -0.166693 | -5.479 |
| w30 | 8 | 0.007652 | -7.515 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 22 | -0.069709 | 34.048 |
| w26 | 10 | 0.031236 | -3.979 |
| w27 | 16 | -0.123766 | -11.866 |
| w28 | 7 | -0.093713 | -3.904 |
| w29 | 2 | -0.182055 | -1.34 |
| w30 | 9 | -0.116329 | -9.585 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | -0.137257 | -3.998 |

- SUIUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 9 | -0.053533 | -7.141 |
| w29 | 30 | -0.158763 | -14.942 |
| w30 | 12 | -0.013904 | -9.897 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.211954 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | -0.021221 | -8.939 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | -0.138644 | -10.395 |
| w14 | 32 | -0.080584 | 22.315 |
| w15 | 41 | -0.370872 | -34.628 |
| w16 | 18 | -0.175733 | 65.216 |
| w17 | 7 | -0.112437 | -25.764 |
| w18 | 22 | -0.138606 | -19.549 |
| w19 | 21 | -0.06219 | -7.548 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.224981 | -10.97 |
| w25 | 24 | -0.0559 | -11.067 |
| w26 | 22 | -0.040916 | 3.351 |
| w27 | 35 | -0.051242 | 35.117 |
| w28 | 8 | -0.09899 | -8.377 |
| w29 | 19 | -0.214062 | -11.579 |
| w30 | 17 | 0.028525 | 322.277 |
| w31 | 4 | -0.156217 | -9.017 |
| w32 | 31 | -0.035397 | 32.89 |

- XMRUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.194054 | -1.545 |
| w11 | 37 | -0.105016 | -10.833 |
| w12 | 0 | -0.157897 | 0.0 |
| w13 | 22 | -0.098311 | -11.581 |
| w14 | 26 | -0.008503 | 36.975 |
| w15 | 34 | -0.261999 | 17.287 |
| w16 | 26 | -0.107872 | 56.817 |
| w17 | 17 | -0.169471 | -29.725 |
| w18 | 2 | -0.203143 | -2.906 |
| w19 | 17 | -0.076409 | -7.854 |
| w20 | 3 | -0.320316 | -3.823 |
| w21 | 1 | -0.05892 | -0.978 |
| w22 | 40 | -0.183935 | -25.72 |
| w23 | 19 | -0.056183 | -7.031 |
| w24 | 35 | -0.140985 | -4.86 |
| w25 | 10 | -0.278267 | -34.548 |
| w26 | 35 | -0.230054 | -15.664 |
| w27 | 32 | -0.091741 | -15.098 |
| w28 | 35 | -0.085753 | 20.619 |
| w29 | 14 | 0.070696 | 16.327 |
| w30 | 37 | -0.162475 | -4.988 |
| w31 | 8 | -0.005428 | -5.153 |
| w32 | 12 | 0.119688 | 47.793 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.378872 | -13.187 |
| w23 | 3 | -0.061399 | -1.8 |
| w24 | 9 | -0.190723 | -5.865 |
| w25 | 19 | -0.032371 | -11.653 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.095456 | 78.376 |
| w28 | 12 | -0.122024 | -14.324 |
| w29 | 18 | -0.07225 | -10.479 |
| w30 | 14 | -0.015176 | -6.153 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.018252 | 5.382 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.150007 | 0.0 |
| w22 | 30 | -0.347093 | -16.469 |
| w23 | 14 | -0.104522 | -5.186 |
| w24 | 12 | -0.04132 | 36.157 |
| w25 | 33 | -0.096558 | -22.3 |
| w26 | 16 | -0.036176 | 0.275 |
| w27 | 29 | -0.268757 | 69.605 |
| w28 | 15 | -0.031137 | -10.739 |
| w29 | 30 | -0.165777 | -9.098 |
| w30 | 14 | -0.020203 | -10.84 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.025968 | -1.743 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.088617 | 97.561 |
| w23 | 14 | -0.117622 | -9.0 |
| w24 | 16 | 0.051575 | 137.73 |
| w25 | 19 | 0.010632 | -11.036 |
| w26 | 0 | None | 0.0 |
| w27 | 22 | -0.092225 | -7.406 |
| w28 | 4 | -0.125291 | -4.671 |
| w29 | 17 | -0.174917 | -8.788 |
| w30 | 8 | 0.001905 | -5.963 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.285046 | -11.901 |

- LDOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 35 | 0.019968 | -13.628 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | -0.117254 | -7.137 |
| w28 | 23 | -0.077161 | -10.971 |
| w29 | 10 | -0.102011 | -8.879 |
| w30 | 17 | -0.071679 | -9.958 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.09576 | -3.233 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 12 | -0.005029 | -4.529 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.269437 | -12.931 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.262612 | -15.414 |
| w23 | 1 | -0.034933 | -0.457 |
| w24 | 23 | 0.003706 | 16.531 |
| w25 | 29 | 0.005662 | -9.111 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | -0.064487 | -1.893 |
| w28 | 9 | -0.043906 | -5.457 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.166979 | -5.644 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.145328 | 0.0 |

- GRTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.194274 | 8.101 |
| w23 | 5 | -0.137454 | -6.96 |
| w24 | 15 | -0.043601 | 20.474 |
| w25 | 25 | 0.030278 | 30.519 |
| w26 | 6 | 0.027068 | -1.027 |
| w27 | 18 | -0.108715 | -9.012 |
| w28 | 10 | -0.06393 | -5.007 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.047573 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 6 | -0.121425 | -6.098 |
| w32 | 13 | -0.150337 | -8.273 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | -0.111454 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.157492 | -11.646 |
| w22 | 24 | -0.217189 | -12.913 |
| w23 | 4 | -0.186177 | -2.731 |
| w24 | 21 | -0.038869 | 5.055 |
| w25 | 31 | 0.036166 | 43.08 |
| w26 | 12 | 0.009668 | -1.727 |
| w27 | 17 | 0.020126 | 90.159 |
| w28 | 10 | 0.007416 | -9.316 |
| w29 | 17 | -0.18511 | -10.816 |
| w30 | 19 | -0.014474 | -9.921 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.07756 | 0.0 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 500 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 11 | -0.072006 | -10.699 |
| w29 | 20 | -0.1835 | -13.604 |
| w30 | 5 | -0.017182 | -3.081 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.115412 | -4.224 |

