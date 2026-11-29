# Backtest of 031-02.g1.b2_volatile-coins-bounce-after-capitulation_1d

- Plan: `../../../../../03_test_plan/night6_indecision_run/plans/031-02.g1.b2_volatile-coins-bounce-after-capitulation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.218991 | 7.543 |
| w2 | 2 | -0.000789 | 1.728 |
| w3 | 1 | 0.0816 | 3.9 |
| w4 | 4 | -0.012295 | -0.024 |
| w5 | 1 | -0.078382 | -1.29 |
| w6 | 1 | 0.228148 | 5.388 |
| w7 | 3 | 0.114551 | 2.948 |
| w8 | 3 | 0.079101 | 2.042 |
| w9 | 4 | -0.06052 | -9.137 |
| w10 | 2 | 0.050938 | 1.637 |
| w11 | 1 | 0.044067 | 0.801 |
| w12 | 3 | -0.060927 | -2.645 |
| w13 | 2 | 0.20366 | 9.55 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.05905 | 2.968 |
| w16 | 1 | 0.127139 | 4.955 |
| w17 | 2 | 0.038965 | 1.209 |
| w18 | 2 | -0.07298 | -2.748 |
| w19 | 5 | -0.011332 | -1.363 |
| w20 | 3 | 0.053661 | 2.137 |
| w21 | 3 | 0.285396 | 13.448 |
| w22 | 3 | -0.088932 | -2.301 |
| w23 | 3 | 0.210981 | 6.103 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.278197 | 9.964 |
| w26 | 2 | -0.04685 | -2.05 |
| w27 | 1 | -0.116119 | -1.879 |
| w28 | 4 | -0.01687 | -1.616 |
| w29 | 1 | -0.04916 | -1.292 |
| w30 | 4 | -0.083557 | -5.052 |
| w31 | 3 | 0.327182 | 18.986 |
| w32 | 2 | -0.265487 | -11.065 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | 0.094872 | 1.881 |
| w2 | 1 | 0.001882 | 0.018 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.139903 | 8.21 |
| w7 | 2 | 0.087733 | 2.529 |
| w8 | 2 | -0.092086 | -2.997 |
| w9 | 3 | -0.067829 | -5.95 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.015551 | 0.264 |
| w12 | 3 | 0.181839 | 5.865 |
| w13 | 4 | 0.230665 | 13.395 |
| w14 | 1 | 0.078002 | 1.688 |
| w15 | 1 | 0.088047 | 4.731 |
| w16 | 1 | 0.042921 | 0.896 |
| w17 | 3 | 0.014172 | 0.711 |
| w18 | 1 | 0.103758 | 1.779 |
| w19 | 3 | -0.014848 | -0.88 |
| w20 | 5 | 0.030373 | 0.979 |
| w21 | 3 | 0.367549 | 21.883 |
| w22 | 4 | -0.057628 | -2.418 |
| w23 | 2 | -0.032261 | -1.223 |
| w24 | 1 | -0.035034 | -0.691 |
| w25 | 1 | 0.021283 | 0.531 |
| w26 | 2 | -0.143952 | -6.979 |
| w27 | 1 | -0.024644 | -0.48 |
| w28 | 4 | -0.069853 | -2.73 |
| w29 | 1 | 0.038238 | 0.693 |
| w30 | 2 | -0.032666 | -1.123 |
| w31 | 1 | 0.288004 | 9.067 |
| w32 | 2 | -0.050664 | -2.72 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 122 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | 0.000462 | -0.199 |
| w8 | 3 | -0.026306 | -2.659 |
| w9 | 1 | 0.01451 | 0.168 |
| w10 | 1 | 0.273998 | 4.327 |
| w11 | 1 | 0.098211 | 1.708 |
| w12 | 3 | 0.006298 | -1.217 |
| w13 | 3 | 0.199317 | 10.084 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.286505 | 13.84 |
| w16 | 1 | 0.040907 | 0.866 |
| w17 | 2 | 0.071577 | 1.299 |
| w18 | 2 | 0.090138 | 2.026 |
| w19 | 4 | 0.009423 | -0.44 |
| w21 | 3 | 0.31004 | 12.321 |
| w22 | 1 | -0.009006 | -0.059 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.035166 | -1.091 |
| w26 | 3 | -0.059663 | -5.56 |
| w27 | 1 | -0.069997 | -1.686 |
| w28 | 2 | 0.009431 | 0.38 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.070011 | -2.219 |
| w31 | 2 | 0.425619 | 17.103 |
| w32 | 2 | -0.019265 | -1.083 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | 0.077139 | 1.261 |
| w8 | 2 | -0.001532 | -0.887 |
| w9 | 6 | -0.038968 | -8.164 |
| w10 | 2 | 0.017682 | 1.133 |
| w11 | 1 | 0.015798 | 0.295 |
| w12 | 4 | -0.069939 | -7.615 |
| w13 | 3 | 0.181916 | 7.925 |
| w14 | 1 | 0.064642 | 1.069 |
| w15 | 3 | 0.192101 | 10.009 |
| w16 | 1 | 0.055514 | 1.357 |
| w17 | 2 | -0.044439 | -0.639 |
| w18 | 2 | -0.060389 | -2.824 |
| w19 | 4 | -0.021938 | -2.426 |
| w20 | 7 | 0.139001 | 6.979 |
| w21 | 4 | 0.107322 | 2.05 |
| w22 | 1 | -0.056057 | -0.808 |
| w23 | 2 | -0.054317 | 1.44 |
| w24 | 2 | 0.080188 | 1.857 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.001417 | -1.388 |
| w27 | 1 | -0.021672 | -0.332 |
| w28 | 3 | 0.008308 | -0.28 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.388493 | 13.99 |
| w32 | 4 | -0.021444 | -8.655 |

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | 0.046165 | 0.941 |
| w2 | 2 | -0.136062 | -8.626 |
| w3 | 1 | 0.389778 | 14.682 |
| w4 | 1 | 0.066589 | 5.136 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.236271 | 4.636 |
| w7 | 3 | 0.096858 | 3.658 |
| w8 | 6 | 0.094324 | 1.032 |
| w9 | 3 | -0.012618 | -3.413 |
| w10 | 1 | 0.087346 | 1.651 |
| w11 | 3 | 0.038815 | 1.596 |
| w12 | 2 | 0.112689 | 2.062 |
| w13 | 2 | 0.255143 | 13.86 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.009093 | 0.631 |
| w16 | 1 | 0.152187 | 5.983 |
| w17 | 1 | -0.009827 | -0.075 |
| w18 | 3 | 0.116826 | 4.204 |
| w19 | 4 | -0.016679 | -0.924 |
| w20 | 6 | -0.006378 | -2.004 |
| w21 | 4 | 0.34362 | 16.239 |
| w22 | 3 | -0.066677 | -1.919 |
| w23 | 1 | 0.042991 | 0.78 |
| w24 | 1 | 0.09107 | 3.601 |
| w25 | 1 | 0.299119 | 12.422 |
| w26 | 4 | -0.280927 | -14.926 |
| w27 | 1 | -0.103766 | -1.338 |
| w28 | 4 | -0.001412 | -1.497 |
| w29 | 1 | 0.038702 | 0.687 |
| w30 | 2 | -0.086997 | -2.592 |
| w31 | 2 | 0.298398 | 14.012 |
| w32 | 3 | -0.042137 | -1.884 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 4 | 0.175794 | 6.696 |
| w12 | 3 | 0.211681 | 8.502 |
| w13 | 3 | 0.173325 | 7.867 |
| w14 | 1 | 0.014776 | 0.487 |
| w15 | 1 | 0.105352 | 3.374 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.031381 | -0.289 |
| w18 | 2 | 0.066241 | 1.507 |
| w19 | 2 | 0.083416 | 2.254 |
| w20 | 5 | -0.053564 | -4.684 |
| w21 | 3 | 0.366944 | 15.031 |
| w22 | 2 | -0.095007 | -2.64 |
| w23 | 3 | -0.103449 | -7.4 |
| w24 | 2 | -0.01706 | 0.065 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.068631 | -3.641 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.013317 | 0.172 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.294216 | 6.744 |
| w32 | 4 | -0.25451 | -18.971 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.117569 | 4.61 |
| w14 | 1 | 0.03793 | 1.386 |
| w15 | 2 | 0.239737 | 11.313 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.062759 | -0.78 |
| w18 | 2 | 0.047573 | 0.961 |
| w19 | 3 | 0.121675 | 3.23 |
| w20 | 3 | 0.079657 | 4.074 |
| w21 | 2 | 0.406667 | 13.775 |
| w22 | 3 | 0.003579 | -0.358 |
| w23 | 4 | 0.076383 | 0.901 |
| w24 | 1 | 0.167525 | 6.772 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.21903 | -9.648 |
| w27 | 1 | -0.020933 | -0.569 |
| w28 | 3 | 0.024348 | 0.146 |
| w29 | 2 | -0.059955 | -2.177 |
| w30 | 3 | 0.03402 | -0.096 |
| w31 | 1 | 0.273468 | 5.925 |
| w32 | 3 | 0.132618 | 4.388 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.116802 | 2.326 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.034589 | 0.774 |
| w18 | 2 | 0.053898 | 2.422 |
| w19 | 3 | -0.207057 | -8.133 |
| w20 | 5 | 0.047756 | 2.553 |
| w21 | 4 | 0.315928 | 15.276 |
| w22 | 4 | -0.07053 | -3.21 |
| w23 | 2 | -0.056211 | -2.491 |
| w24 | 2 | 0.047737 | 2.771 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.030559 | -0.172 |
| w27 | 1 | -0.055034 | -1.611 |
| w28 | 3 | 0.048909 | 1.124 |
| w29 | 2 | 0.004186 | -0.038 |
| w30 | 2 | -0.167377 | -5.784 |
| w31 | 2 | 0.169266 | 6.702 |
| w32 | 1 | 0.000624 | -0.132 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.000951 | -0.048 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.06275 | -0.818 |
| w18 | 2 | 0.080746 | 1.781 |
| w19 | 5 | -0.004038 | -0.703 |
| w20 | 5 | -0.073427 | 0.452 |
| w21 | 3 | 0.355767 | 15.581 |
| w22 | 5 | 0.256024 | 16.792 |
| w23 | 2 | -0.140333 | -5.916 |
| w24 | 2 | 0.15047 | 5.906 |
| w25 | 2 | 0.203105 | 9.347 |
| w26 | 3 | -0.028564 | -1.677 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.152409 | 3.014 |
| w29 | 2 | -0.005935 | 0.086 |
| w30 | 2 | 0.056375 | 0.508 |
| w31 | 2 | 0.119131 | 4.754 |
| w32 | 5 | -0.131165 | -10.994 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | -0.007738 | 0.567 |
| w17 | 2 | -0.084572 | -1.599 |
| w18 | 2 | -0.069662 | -2.707 |
| w19 | 4 | 0.00509 | -0.389 |
| w20 | 3 | 0.082957 | 3.293 |
| w21 | 3 | 0.242568 | 9.608 |
| w22 | 1 | -0.088978 | -1.541 |
| w23 | 1 | None | -0.231 |
| w24 | 2 | 0.050465 | 2.66 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.067778 | 1.448 |
| w27 | 1 | -0.119389 | -3.658 |
| w28 | 6 | -0.012554 | -2.382 |
| w29 | 2 | -0.081088 | -2.891 |
| w30 | 1 | -0.045332 | -1.211 |
| w31 | 3 | 0.177847 | 5.075 |
| w32 | 2 | 0.069838 | 1.268 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.022739 | 0.282 |
| w21 | 5 | 0.373182 | 19.042 |
| w22 | 1 | -0.074431 | -1.458 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.087539 | 5.144 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.040747 | -0.744 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.042392 | -2.563 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.096499 | 2.192 |
| w31 | 2 | 0.216637 | 6.608 |
| w32 | 3 | -0.032476 | -2.486 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.044508 | -1.571 |
| w23 | 2 | 0.038731 | 0.646 |
| w24 | 1 | -0.04664 | -1.233 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.146398 | -2.509 |
| w27 | 1 | 0.019655 | 0.545 |
| w28 | 5 | -0.018539 | -2.345 |
| w29 | 1 | -0.017702 | -0.33 |
| w30 | 3 | 0.071488 | 1.429 |
| w31 | 1 | 0.235 | 7.052 |
| w32 | 2 | -0.19143 | -7.485 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.045954 | -3.231 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.031673 | 1.492 |
| w29 | 1 | 0.033144 | 0.369 |
| w30 | 3 | 0.194209 | 4.834 |
| w31 | 1 | 0.323568 | 8.345 |
| w32 | 3 | -0.059947 | -1.684 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 3 | 0.054754 | 2.705 |
| w7 | 1 | -0.029859 | -0.541 |
| w8 | 3 | -0.001421 | -0.822 |
| w9 | 4 | -0.090056 | -8.318 |
| w10 | 2 | 0.011113 | 0.05 |
| w11 | 5 | 0.168778 | 5.787 |
| w12 | 3 | -0.083371 | -3.934 |
| w13 | 3 | 0.02696 | 1.005 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.12055 | 5.176 |
| w16 | 1 | 0.120234 | 3.725 |
| w17 | 3 | 0.098638 | 4.025 |
| w18 | 2 | -0.067398 | -2.601 |
| w19 | 5 | -0.192161 | -8.06 |
| w20 | 5 | 0.067262 | 2.077 |
| w21 | 3 | 0.311242 | 14.342 |
| w22 | 1 | -0.03803 | -0.624 |
| w23 | 1 | -0.049386 | -1.386 |
| w24 | 4 | 0.086395 | 5.059 |
| w25 | 2 | -0.028892 | -0.524 |
| w26 | 1 | -0.01662 | -0.334 |
| w27 | 1 | -0.00249 | 0.118 |
| w28 | 3 | 0.019588 | -0.148 |
| w29 | 1 | 0.151486 | 3.7 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.236476 | 5.325 |
| w32 | 1 | -0.208062 | -6.563 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 1 | 0.16619 | 3.192 |
| w7 | 1 | 0.043667 | 0.671 |
| w8 | 4 | 0.157827 | 5.175 |
| w9 | 4 | -0.031701 | -5.948 |
| w10 | 2 | 0.034679 | 0.964 |
| w11 | 3 | 0.08233 | 3.471 |
| w12 | 6 | 0.11747 | 3.723 |
| w13 | 3 | 0.129313 | 6.461 |
| w14 | 2 | 0.081665 | 3.777 |
| w15 | 2 | 0.174952 | 9.03 |
| w16 | 1 | 0.068493 | 3.458 |
| w17 | 3 | 0.386365 | 21.526 |
| w18 | 4 | -0.041608 | -2.828 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.1112 | -5.984 |
| w21 | 3 | 0.314076 | 12.477 |
| w22 | 4 | 0.056835 | 2.339 |
| w23 | 2 | -0.005988 | -0.663 |
| w24 | 2 | 0.058034 | 1.712 |
| w25 | 3 | 0.433571 | 31.103 |
| w26 | 4 | 0.206148 | 9.185 |
| w27 | 4 | 0.075532 | 4.326 |
| w28 | 2 | 0.126345 | 3.455 |
| w29 | 1 | 0.09172 | 1.273 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.170726 | 8.237 |
| w32 | 3 | 0.064475 | 6.553 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.091976 | 3.402 |
| w18 | 1 | -0.100621 | -3.735 |
| w19 | 3 | -0.018573 | -0.6 |
| w20 | 3 | -0.121022 | -8.537 |
| w21 | 4 | 0.033598 | -5.23 |
| w22 | 2 | -0.043714 | -1.393 |
| w23 | 2 | 0.178593 | 7.068 |
| w24 | 2 | -0.041667 | -1.599 |
| w25 | 1 | 0.347086 | 11.189 |
| w26 | 2 | -0.075108 | -3.345 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.059062 | 1.904 |
| w29 | 3 | -0.013736 | -0.841 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.287157 | 7.104 |
| w32 | 2 | -0.06856 | -3.22 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.110156 | 5.194 |
| w18 | 3 | -0.025724 | -2.364 |
| w19 | 1 | -0.197371 | -4.372 |
| w20 | 3 | -0.018559 | -1.057 |
| w21 | 4 | 0.314825 | 15.034 |
| w22 | 2 | -0.004951 | -0.18 |
| w23 | 2 | -0.023603 | -1.136 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.040719 | -1.011 |
| w26 | 1 | -0.012424 | -0.096 |
| w27 | 2 | -0.06821 | -1.515 |
| w28 | 4 | 0.174149 | 6.165 |
| w29 | 1 | 0.065254 | 1.202 |
| w30 | 3 | -0.029967 | -2.079 |
| w31 | 4 | -0.023034 | -3.264 |
| w32 | 3 | -0.06318 | -1.928 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.027133 | -2.523 |
| w20 | 3 | -0.158773 | -9.906 |
| w21 | 4 | 0.108962 | 3.47 |
| w22 | 1 | -0.009178 | 0.24 |
| w23 | 2 | -0.038596 | -1.079 |
| w24 | 1 | 0.001082 | 0.823 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.075713 | -2.355 |
| w27 | 1 | -0.04466 | -0.647 |
| w28 | 6 | -0.039671 | -3.974 |
| w29 | 1 | -0.036867 | -0.689 |
| w30 | 2 | 0.021948 | -0.012 |
| w31 | 1 | 0.23282 | 5.231 |
| w32 | 1 | -0.087994 | -3.383 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.015698 | -0.569 |
| w23 | 1 | 0.292842 | 4.201 |
| w24 | 4 | 0.103501 | 7.525 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.01185 | -1.112 |
| w27 | 1 | -0.126215 | -2.572 |
| w28 | 4 | 0.017814 | -0.149 |
| w29 | 1 | 0.014411 | 0.417 |
| w30 | 3 | 0.047241 | 0.606 |
| w31 | 2 | 0.186122 | 7.634 |
| w32 | 2 | 0.092116 | 2.887 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.022006 | 0.461 |
| w29 | 1 | 0.034671 | 0.498 |
| w30 | 1 | -0.058212 | -1.548 |
| w31 | 2 | 0.259421 | 8.496 |
| w32 | 0 | None | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.114755 | 2.357 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.126158 | -5.23 |
| w20 | 5 | -0.019401 | -2.442 |
| w21 | 3 | 0.23979 | 9.571 |
| w22 | 2 | 0.014807 | 0.339 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.080218 | 5.12 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.008124 | -0.657 |
| w27 | 1 | -0.121696 | -2.385 |
| w28 | 4 | 0.0048 | -0.878 |
| w29 | 3 | 0.116473 | 3.78 |
| w30 | 1 | -0.04987 | -2.123 |
| w31 | 1 | 0.231803 | 5.959 |
| w32 | 3 | 0.104728 | 3.365 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.039525 | -0.717 |
| w18 | 1 | 0.004274 | -0.006 |
| w19 | 2 | -0.07626 | -1.513 |
| w20 | 3 | -0.06797 | -4.44 |
| w21 | 5 | 0.321484 | 15.82 |
| w22 | 4 | -0.016889 | 1.01 |
| w23 | 1 | 0.124002 | 1.479 |
| w24 | 1 | -0.123965 | -3.331 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.033713 | -1.971 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.043875 | 0.376 |
| w29 | 2 | 0.053268 | 1.161 |
| w30 | 3 | 0.158011 | 5.351 |
| w31 | 2 | 0.288094 | 7.936 |
| w32 | 4 | 0.000587 | -1.694 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 3 | -0.034132 | -2.253 |
| w29 | 2 | 0.207884 | 5.999 |
| w30 | 1 | -0.133941 | -2.282 |
| w31 | 2 | 0.181921 | 7.344 |
| w32 | 3 | 0.05948 | 1.265 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.032107 | 1.898 |
| w15 | 4 | 0.321871 | 14.15 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.063094 | 1.024 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.053412 | 2.13 |
| w20 | 4 | 5.7e-05 | -0.4 |
| w21 | 3 | 0.083296 | 2.291 |
| w22 | 2 | -0.021851 | -0.658 |
| w23 | 1 | -0.278682 | -4.864 |
| w24 | 1 | -0.02289 | -0.278 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.015611 | 0.275 |
| w27 | 2 | -0.086758 | -2.828 |
| w28 | 3 | 0.019227 | 0.129 |
| w29 | 3 | -0.017085 | -0.884 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.26924 | 7.507 |
| w32 | 1 | -0.040854 | -1.403 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 1 | -0.012737 | 0.019 |
| w26 | 1 | -0.007038 | -0.132 |
| w27 | 1 | 0.022622 | 1.023 |
| w28 | 2 | 0.011275 | -0.066 |
| w29 | 1 | 0.004111 | 0.088 |
| w30 | 1 | 0.236329 | 3.226 |
| w31 | 1 | 0.225318 | 4.371 |
| w32 | 2 | 0.02571 | 0.72 |

