# Backtest of 060-02.d1_volume-growth-fall-still-running_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d1_volume-growth-fall-still-running_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.145862 | 22.702 |
| w2 | 4 | 0.032525 | 0.443 |
| w3 | 4 | -0.179349 | -5.714 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.126122 | 12.911 |
| w8 | 8 | 0.106672 | 7.043 |
| w9 | 17 | 0.031089 | -3.523 |
| w10 | 4 | 0.115154 | 1.77 |
| w11 | 2 | 0.051013 | 3.864 |
| w12 | 31 | 0.004929 | 11.069 |
| w13 | 7 | 0.079399 | 4.532 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.034784 | -2.784 |
| w17 | 23 | -0.06967 | -35.394 |
| w18 | 7 | 0.05947 | 0.966 |
| w19 | 26 | 0.190669 | 33.24 |
| w20 | 21 | 0.148265 | 6.339 |
| w21 | 27 | 0.067233 | 12.762 |
| w22 | 2 | 0.013896 | -2.594 |
| w23 | 6 | -0.033691 | -4.033 |
| w24 | 2 | 0.119839 | -0.921 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.017768 | -4.339 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.023937 | -7.427 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.025396 | -7.771 |
| w31 | 15 | -0.074928 | -30.467 |
| w32 | 16 | 0.011089 | -5.178 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.088107 | 14.841 |
| w2 | 11 | 0.051218 | 7.761 |
| w3 | 0 | None | 0.0 |
| w4 | 6 | -0.02989 | -3.631 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | -0.024256 | -6.568 |
| w7 | 17 | 0.135866 | 23.266 |
| w8 | 33 | 0.145591 | 46.684 |
| w9 | 26 | 0.133255 | 23.137 |
| w10 | 0 | 0.023529 | 0.0 |
| w11 | 16 | 0.110276 | 20.286 |
| w12 | 27 | -0.040324 | 7.961 |
| w13 | 11 | -0.065185 | -13.242 |
| w14 | 5 | -0.033209 | -2.453 |
| w15 | 5 | -0.002746 | -5.598 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.027198 | 2.691 |
| w18 | 9 | 0.043807 | -2.802 |
| w19 | 22 | 0.087065 | 13.873 |
| w20 | 24 | -0.006032 | -9.662 |
| w21 | 12 | -0.059458 | -5.902 |
| w22 | 6 | -0.078111 | -6.248 |
| w23 | 9 | -0.008107 | 0.982 |
| w24 | 13 | -0.017803 | -1.224 |
| w25 | 4 | 0.011616 | 1.045 |
| w26 | 23 | 0.040258 | 7.078 |
| w27 | 2 | -0.051775 | -4.862 |
| w28 | 18 | -0.002459 | -2.4 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | 0.000362 | -4.755 |
| w31 | 28 | -0.189693 | -31.502 |
| w32 | 18 | -0.021822 | -14.389 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | 0.060975 | 18.18 |
| w8 | 21 | 0.042713 | 30.358 |
| w9 | 12 | 0.027173 | 13.355 |
| w10 | 14 | 0.084876 | 6.561 |
| w11 | 16 | 0.074272 | 15.778 |
| w12 | 30 | 0.15624 | 31.165 |
| w13 | 8 | 0.02028 | -5.139 |
| w14 | 3 | -0.138875 | -6.386 |
| w15 | 9 | -0.006561 | -5.389 |
| w16 | 4 | -0.214032 | -0.14 |
| w17 | 10 | 0.054548 | 7.967 |
| w18 | 14 | -0.061888 | -5.474 |
| w19 | 14 | 0.114728 | 33.316 |
| w21 | 6 | 0.071654 | 10.812 |
| w22 | 4 | -0.000979 | -1.521 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.068307 | -8.737 |
| w25 | 15 | -0.044031 | -4.409 |
| w26 | 20 | -0.008738 | 9.011 |
| w27 | 5 | -0.075666 | 0.768 |
| w28 | 7 | -0.001366 | -1.45 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | 0.007055 | 8.627 |
| w31 | 21 | -0.155516 | -50.271 |
| w32 | 31 | -0.052234 | -15.364 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 18 | -0.010531 | 5.862 |
| w9 | 28 | -0.15738 | -50.035 |
| w10 | 10 | -0.025272 | -0.135 |
| w11 | 11 | 0.105981 | 7.92 |
| w12 | 26 | -0.090777 | -7.333 |
| w13 | 16 | -0.040124 | -19.346 |
| w14 | 4 | -0.079166 | -1.411 |
| w15 | 10 | -0.107897 | -9.895 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.014874 | 1.84 |
| w18 | 23 | -0.024054 | -15.862 |
| w19 | 27 | 0.121869 | 39.361 |
| w20 | 17 | 0.081433 | 3.491 |
| w21 | 20 | -0.022448 | 7.389 |
| w22 | 12 | -0.036078 | -10.467 |
| w23 | 20 | -0.015282 | 6.97 |
| w24 | 3 | 0.011592 | 1.061 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.011905 | 2.725 |
| w27 | 7 | -0.040688 | -9.353 |
| w28 | 23 | -0.116603 | -7.076 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.022876 | 3.484 |
| w31 | 20 | -0.099894 | -9.31 |
| w32 | 14 | -0.150933 | -49.994 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 8 | -0.076483 | 0.019 |
| w3 | 19 | 0.011845 | -16.482 |
| w4 | 2 | 0.003206 | 14.439 |
| w5 | 2 | 0.000234 | 4.091 |
| w6 | 8 | -0.034146 | -7.072 |
| w7 | 17 | 0.231315 | 47.687 |
| w8 | 30 | 0.091214 | 42.039 |
| w9 | 27 | 0.080994 | -3.502 |
| w10 | 0 | -0.00505 | 0.0 |
| w11 | 13 | 0.088414 | 8.772 |
| w12 | 22 | 0.042386 | 16.039 |
| w13 | 6 | 0.08433 | 5.159 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | -0.028358 | -5.055 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.0517 | -8.603 |
| w18 | 1 | -0.036724 | -1.255 |
| w19 | 19 | 0.245121 | 59.606 |
| w20 | 23 | -0.015989 | -9.421 |
| w21 | 30 | 0.011184 | -13.761 |
| w22 | 2 | -0.04153 | -4.913 |
| w23 | 7 | -0.027599 | 0.578 |
| w24 | 13 | 0.032801 | 3.802 |
| w25 | 1 | None | -0.034 |
| w26 | 14 | -0.090776 | -24.352 |
| w27 | 9 | -0.03503 | -15.217 |
| w28 | 31 | 0.029282 | -0.403 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | 0.020267 | 1.315 |
| w31 | 12 | -0.07417 | -33.054 |
| w32 | 7 | 0.033982 | 2.438 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 14 | 0.07523 | 30.736 |
| w12 | 21 | -0.054601 | -7.996 |
| w13 | 10 | 0.044763 | -3.599 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | 0.006195 | -17.29 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.065268 | -2.917 |
| w18 | 14 | -0.02748 | -1.925 |
| w19 | 30 | -0.091514 | -28.983 |
| w20 | 14 | 0.081374 | 21.054 |
| w21 | 30 | 0.106256 | 27.079 |
| w22 | 2 | -0.071165 | -7.044 |
| w23 | 13 | 0.02469 | 12.779 |
| w24 | 6 | 0.061649 | -1.124 |
| w25 | 4 | 0.018318 | 5.454 |
| w26 | 32 | 0.028553 | 6.339 |
| w27 | 10 | 0.034575 | -9.306 |
| w28 | 23 | -0.07205 | -13.054 |
| w29 | 3 | -0.041452 | -8.793 |
| w30 | 22 | 0.009974 | -6.183 |
| w31 | 28 | 0.108104 | 34.443 |
| w32 | 4 | -0.049137 | -28.905 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | 0.083603 | 4.394 |
| w14 | 2 | 0.072528 | 6.781 |
| w15 | 11 | 0.06588 | 7.747 |
| w16 | 2 | -0.134104 | -4.235 |
| w17 | 14 | -0.032662 | -9.526 |
| w18 | 10 | 0.062425 | 4.787 |
| w19 | 26 | 0.014311 | 4.056 |
| w20 | 20 | 0.053729 | 17.157 |
| w21 | 17 | -0.014515 | 0.923 |
| w22 | 13 | -0.039319 | -7.363 |
| w23 | 30 | 0.047255 | 32.512 |
| w24 | 24 | 0.00184 | -1.941 |
| w25 | 9 | -0.112064 | -9.187 |
| w26 | 46 | 0.107276 | 12.773 |
| w27 | 4 | 0.002742 | 3.323 |
| w28 | 22 | 0.017822 | 2.941 |
| w29 | 6 | -0.100368 | -7.167 |
| w30 | 41 | 0.100347 | 28.169 |
| w31 | 21 | -0.059501 | -35.545 |
| w32 | 16 | -0.004461 | 1.349 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.001043 | 9.525 |
| w16 | 0 | 0.010803 | 0.0 |
| w17 | 17 | 0.011912 | 2.481 |
| w18 | 12 | -0.108143 | -13.41 |
| w19 | 24 | -0.053032 | 15.321 |
| w20 | 25 | -0.05101 | -21.964 |
| w21 | 24 | 0.017246 | -36.493 |
| w22 | 14 | -0.034899 | -1.421 |
| w23 | 34 | 0.080644 | 20.433 |
| w24 | 11 | 0.074904 | -18.481 |
| w25 | 7 | -0.142 | -12.781 |
| w26 | 27 | -0.004528 | 6.227 |
| w27 | 6 | 0.004571 | -11.296 |
| w28 | 28 | -0.01721 | -2.309 |
| w29 | 8 | 0.057144 | 13.861 |
| w30 | 38 | 0.105824 | 9.863 |
| w31 | 26 | 0.054723 | 24.114 |
| w32 | 20 | -0.018288 | -7.276 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.015985 | -3.671 |
| w16 | 2 | 0.010493 | 0.853 |
| w17 | 14 | 0.012611 | 4.599 |
| w18 | 8 | 0.060711 | 8.615 |
| w19 | 28 | 0.112522 | 30.079 |
| w20 | 10 | -0.106672 | -5.254 |
| w21 | 12 | 0.094431 | -7.945 |
| w22 | 2 | 0.013223 | -1.497 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.092492 | -15.361 |
| w26 | 2 | -0.061084 | 0.882 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.201406 | -10.588 |
| w29 | 0 | None | 0.0 |
| w30 | 34 | 0.019267 | 4.43 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | 0.006084 | -14.943 |
| w18 | 12 | -0.010462 | 0.399 |
| w19 | 28 | -0.063925 | -11.156 |
| w20 | 23 | -0.005926 | -9.707 |
| w21 | 21 | 0.042175 | 4.41 |
| w22 | 9 | -0.012101 | -5.524 |
| w23 | 24 | 0.096889 | 30.994 |
| w24 | 20 | 0.013704 | 15.444 |
| w25 | 7 | -0.040382 | -1.799 |
| w26 | 28 | 0.028557 | -6.889 |
| w27 | 10 | 0.015019 | -7.293 |
| w28 | 26 | -0.00398 | 3.764 |
| w29 | 12 | 0.099465 | 2.542 |
| w30 | 28 | 0.046642 | 3.75 |
| w31 | 25 | -0.090552 | -9.137 |
| w32 | 29 | -0.087182 | -53.287 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 26 | -0.027942 | -0.773 |
| w22 | 9 | -0.058 | -7.05 |
| w23 | 22 | 0.138514 | 34.177 |
| w24 | 14 | 0.134427 | 44.072 |
| w25 | 10 | -0.025061 | -3.431 |
| w26 | 28 | 0.017469 | -4.435 |
| w27 | 2 | 0.002051 | -8.941 |
| w28 | 27 | 0.114632 | 19.979 |
| w29 | 5 | -0.055764 | -19.872 |
| w30 | 21 | 0.084601 | 9.355 |
| w31 | 24 | -0.204746 | -28.785 |
| w32 | 18 | -0.078748 | -31.114 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.038654 | -7.568 |
| w23 | 31 | 0.13051 | 34.808 |
| w24 | 25 | -0.071899 | -17.635 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.060124 | -3.534 |
| w27 | 8 | -0.032926 | -9.917 |
| w28 | 32 | 0.168049 | 18.293 |
| w29 | 7 | -0.121742 | -8.319 |
| w30 | 22 | 0.039551 | -4.905 |
| w31 | 7 | -0.04363 | -9.311 |
| w32 | 3 | 0.069234 | 1.08 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 8 | 0.069439 | 7.663 |
| w26 | 32 | 0.124797 | 41.561 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | -0.115246 | -23.133 |
| w29 | 6 | -0.117651 | -18.675 |
| w30 | 19 | -0.010872 | -17.691 |
| w31 | 22 | -0.119177 | -18.815 |
| w32 | 16 | -0.024922 | -5.224 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 1 | -0.009425 | -0.527 |
| w6 | 10 | 0.067207 | 15.154 |
| w7 | 18 | 0.156251 | 36.509 |
| w8 | 16 | -0.048336 | -10.211 |
| w9 | 27 | -0.030993 | -24.087 |
| w10 | 8 | 0.058577 | -1.865 |
| w11 | 8 | 0.116078 | 26.857 |
| w12 | 30 | -0.181164 | -32.889 |
| w13 | 10 | 0.027607 | 18.199 |
| w14 | 0 | None | 0.0 |
| w15 | 16 | 0.005875 | 13.958 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.018499 | 6.065 |
| w18 | 3 | -0.041679 | -10.428 |
| w19 | 12 | -0.067603 | -16.956 |
| w20 | 19 | 0.039157 | 5.891 |
| w21 | 29 | 0.045339 | 19.097 |
| w22 | 14 | -0.06048 | -7.99 |
| w23 | 22 | 0.111226 | 31.31 |
| w24 | 13 | 0.016065 | -0.307 |
| w25 | 20 | -0.08185 | -23.68 |
| w26 | 17 | 0.051454 | 6.053 |
| w27 | 7 | -0.046023 | -14.954 |
| w28 | 20 | 0.108872 | 16.334 |
| w29 | 8 | 0.062868 | 4.771 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | -0.073515 | -7.891 |
| w32 | 3 | 0.006162 | -0.517 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.00123 | -6.804 |
| w7 | 32 | 0.082943 | 0.896 |
| w8 | 31 | 0.157254 | 49.711 |
| w9 | 23 | 0.091766 | -0.018 |
| w10 | 8 | 0.076087 | -2.313 |
| w11 | 8 | 0.034344 | -4.563 |
| w12 | 28 | -0.130086 | -11.678 |
| w13 | 11 | 0.134286 | 42.745 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.012705 | -0.901 |
| w18 | 11 | -0.063022 | -16.535 |
| w19 | 18 | -0.22516 | -33.346 |
| w20 | 14 | 0.215655 | 40.091 |
| w21 | 20 | -0.081337 | -6.837 |
| w22 | 6 | 0.225941 | 2.561 |
| w23 | 10 | -0.182474 | -7.257 |
| w24 | 10 | 0.028666 | -1.323 |
| w25 | 15 | 0.119674 | 34.206 |
| w26 | 8 | -0.110838 | -5.664 |
| w27 | 4 | 0.128093 | 0.483 |
| w28 | 6 | -0.138915 | -17.312 |
| w29 | 12 | 0.068335 | 12.901 |
| w30 | 4 | -0.04276 | -2.305 |
| w31 | 15 | 0.085188 | 9.212 |
| w32 | 7 | 0.037243 | 22.238 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 18 | 0.054429 | 3.318 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | -0.075167 | 8.858 |
| w20 | 17 | -0.038575 | -16.637 |
| w21 | 25 | -0.022239 | -3.055 |
| w22 | 8 | -0.067713 | -10.674 |
| w23 | 36 | 0.113101 | 12.205 |
| w24 | 7 | 0.034295 | -0.822 |
| w25 | 20 | -0.036266 | -9.627 |
| w26 | 16 | -0.035155 | -15.144 |
| w27 | 8 | 0.076937 | -3.192 |
| w28 | 11 | 0.14907 | 24.872 |
| w29 | 10 | 0.010808 | -1.23 |
| w30 | 23 | -0.048894 | -9.591 |
| w31 | 35 | 0.078039 | 7.523 |
| w32 | 4 | 0.078996 | 44.392 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 24 | -0.12675 | -17.11 |
| w19 | 14 | -0.100248 | -19.17 |
| w20 | 21 | -0.042356 | -3.233 |
| w21 | 19 | -0.051935 | -12.352 |
| w22 | 17 | -0.064092 | -22.036 |
| w23 | 29 | 0.312134 | 75.625 |
| w24 | 4 | 0.018273 | -8.077 |
| w25 | 10 | -0.048424 | -8.672 |
| w26 | 11 | -0.097959 | -2.192 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | 0.016918 | 5.9 |
| w29 | 0 | None | 0.0 |
| w30 | 26 | 0.141576 | 5.804 |
| w31 | 40 | 0.07113 | 24.171 |
| w32 | 17 | 0.053517 | 12.669 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 30 | 0.045035 | 7.779 |
| w21 | 9 | 0.143917 | 22.172 |
| w22 | 4 | 0.00662 | -4.786 |
| w23 | 8 | -0.044931 | 0.737 |
| w24 | 3 | 0.0845 | -4.371 |
| w25 | 6 | 8.5e-05 | 2.442 |
| w26 | 31 | -0.048444 | -4.062 |
| w27 | 5 | 0.015079 | -3.69 |
| w28 | 34 | -0.005315 | -8.001 |
| w29 | 2 | 0.183403 | 2.486 |
| w30 | 26 | 0.075202 | 16.63 |
| w31 | 23 | -0.10915 | -28.594 |
| w32 | 6 | -0.023005 | -2.841 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.070636 | 4.637 |
| w23 | 23 | -0.040968 | 1.024 |
| w24 | 13 | 0.031393 | -2.117 |
| w25 | 17 | -0.06106 | -2.915 |
| w26 | 26 | -0.038248 | 1.705 |
| w27 | 8 | -0.02014 | -8.208 |
| w28 | 18 | 0.022994 | 6.977 |
| w29 | 6 | 0.010222 | -0.58 |
| w30 | 19 | 0.054033 | 13.009 |
| w31 | 19 | 0.021142 | -2.199 |
| w32 | 8 | 0.018554 | 0.578 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 18 | -0.109104 | -16.613 |
| w29 | 6 | -0.082811 | -12.624 |
| w30 | 39 | 0.105039 | 50.502 |
| w31 | 24 | -0.073463 | -28.194 |
| w32 | 3 | 0.036257 | 4.198 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 23 | -0.10164 | -7.281 |
| w18 | 24 | 0.03274 | 8.897 |
| w19 | 30 | -0.026603 | -2.329 |
| w20 | 24 | -0.031004 | -8.726 |
| w21 | 23 | 0.131502 | 26.888 |
| w22 | 4 | 0.037688 | -0.249 |
| w23 | 20 | 0.073851 | 19.346 |
| w24 | 19 | 0.026559 | 18.431 |
| w25 | 2 | 0.032276 | 2.514 |
| w26 | 33 | -0.180916 | -17.973 |
| w27 | 6 | -0.027873 | -3.527 |
| w28 | 19 | 0.019206 | 22.118 |
| w29 | 7 | 0.042933 | 0.825 |
| w30 | 19 | 0.063902 | 122.261 |
| w31 | 8 | 0.046635 | 9.687 |
| w32 | 23 | 0.009388 | 4.1 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.074631 | -12.069 |
| w19 | 21 | 0.109006 | 13.486 |
| w20 | 20 | 0.081609 | 21.36 |
| w21 | 19 | -0.031672 | -11.759 |
| w22 | 9 | -0.026548 | -4.93 |
| w23 | 23 | 0.034206 | 1.439 |
| w24 | 18 | 0.028881 | 2.652 |
| w25 | 2 | -0.014391 | 2.816 |
| w26 | 25 | -0.075536 | -0.058 |
| w27 | 2 | -0.024747 | -6.827 |
| w28 | 22 | -0.02565 | -2.044 |
| w29 | 6 | -0.123339 | -13.554 |
| w30 | 28 | -0.044849 | -34.279 |
| w31 | 29 | 0.108363 | 14.163 |
| w32 | 15 | 0.027428 | 9.419 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 28 | 0.03839 | 4.931 |
| w29 | 11 | 0.094251 | 2.25 |
| w30 | 26 | 0.16987 | 35.973 |
| w31 | 12 | -0.042369 | -6.255 |
| w32 | 20 | -0.009795 | -2.243 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | 0.059442 | -1.531 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.025014 | 4.417 |
| w18 | 7 | -0.005561 | 1.661 |
| w19 | 15 | 0.057662 | 12.882 |
| w20 | 28 | 0.063218 | 2.228 |
| w21 | 19 | -0.033687 | 19.568 |
| w22 | 13 | -0.100574 | -10.78 |
| w23 | 8 | -0.004195 | 9.518 |
| w24 | 5 | 0.053166 | -1.486 |
| w25 | 3 | 0.020413 | -2.999 |
| w26 | 18 | 0.007989 | 6.225 |
| w27 | 9 | -0.011625 | -4.454 |
| w28 | 27 | -0.026427 | 10.11 |
| w29 | 4 | -0.065302 | -6.769 |
| w30 | 20 | 0.03952 | 23.275 |
| w31 | 20 | -0.082295 | -17.92 |
| w32 | 24 | 0.067441 | 5.133 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 12 | 0.022268 | -16.79 |
| w26 | 8 | -0.11229 | -15.975 |
| w27 | 6 | 0.021825 | -5.262 |
| w28 | 24 | 0.050926 | 6.239 |
| w29 | 5 | -0.081599 | -10.336 |
| w30 | 32 | 0.084629 | 2.273 |
| w31 | 11 | -0.027014 | -3.727 |
| w32 | 23 | -0.012112 | -27.533 |

