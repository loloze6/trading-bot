# Backtest of 031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.048904 | 3.26 |
| w2 | 7 | 0.204276 | 15.795 |
| w3 | 10 | -0.054346 | -0.332 |
| w4 | 8 | -0.041445 | -2.386 |
| w5 | 11 | 0.027236 | 6.318 |
| w6 | 10 | -0.105127 | -6.129 |
| w7 | 13 | 0.067027 | 6.396 |
| w8 | 17 | 0.038447 | 2.357 |
| w9 | 14 | 0.196522 | 26.035 |
| w10 | 14 | 0.028698 | 2.177 |
| w11 | 7 | 0.192328 | 23.958 |
| w12 | 10 | -0.023788 | -1.873 |
| w13 | 13 | 0.045415 | 2.37 |
| w14 | 7 | 0.054277 | 7.411 |
| w15 | 10 | -0.015568 | 1.053 |
| w16 | 11 | 0.048815 | 7.432 |
| w17 | 11 | -0.004254 | -0.762 |
| w18 | 10 | 0.043788 | 2.409 |
| w19 | 16 | 0.037215 | 2.984 |
| w20 | 14 | 0.055041 | 4.378 |
| w21 | 15 | -0.014642 | -2.731 |
| w22 | 14 | -0.018268 | 1.067 |
| w23 | 6 | -0.069715 | -4.707 |
| w24 | 11 | -0.048905 | -0.53 |
| w25 | 4 | -0.017478 | -0.326 |
| w26 | 6 | 0.019198 | 1.121 |
| w27 | 11 | -0.06093 | -1.779 |
| w28 | 9 | -0.009085 | -1.468 |
| w29 | 10 | 0.03346 | 1.927 |
| w30 | 11 | -0.013741 | -3.221 |
| w31 | 16 | 0.109774 | 14.491 |
| w32 | 16 | -0.012484 | -2.918 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.069718 | 0.0 |
| w2 | 0 | -0.053475 | 0.0 |
| w3 | 12 | -0.033714 | -7.892 |
| w4 | 13 | 0.022915 | -1.181 |
| w5 | 12 | 0.034628 | 3.978 |
| w6 | 9 | 0.004319 | 4.071 |
| w7 | 9 | -0.098263 | -8.063 |
| w8 | 17 | 0.064138 | 6.951 |
| w9 | 15 | 0.149376 | 20.141 |
| w10 | 14 | 0.071035 | 6.14 |
| w11 | 9 | 0.013812 | 1.259 |
| w12 | 12 | -0.094731 | -8.829 |
| w13 | 16 | 0.052668 | 2.202 |
| w14 | 12 | 0.24818 | 29.927 |
| w15 | 12 | 0.118464 | 10.249 |
| w16 | 11 | 0.02235 | 2.241 |
| w17 | 12 | 0.044644 | 3.479 |
| w18 | 17 | -0.012146 | -3.414 |
| w19 | 17 | 0.096321 | 8.022 |
| w20 | 15 | 0.078101 | 5.836 |
| w21 | 18 | 0.049058 | 3.897 |
| w22 | 11 | 0.009593 | -0.392 |
| w23 | 10 | -0.036323 | -3.293 |
| w24 | 10 | -0.090132 | -7.939 |
| w25 | 12 | 0.110406 | 12.531 |
| w26 | 18 | -0.014799 | -5.127 |
| w27 | 12 | 0.041681 | 7.83 |
| w28 | 10 | -0.143115 | -9.614 |
| w29 | 13 | 0.16007 | 17.441 |
| w30 | 14 | -0.122544 | -12.985 |
| w31 | 17 | 0.073942 | 6.303 |
| w32 | 17 | 0.058903 | 3.387 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 365 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 15 | 0.09435 | 13.093 |
| w10 | 14 | -0.022539 | -3.18 |
| w11 | 14 | -0.052704 | -8.136 |
| w12 | 15 | -0.052478 | -5.018 |
| w13 | 15 | 0.040881 | 0.738 |
| w14 | 13 | 0.278751 | 37.87 |
| w15 | 9 | 0.15967 | 32.297 |
| w16 | 10 | 0.093098 | 11.361 |
| w17 | 10 | 0.119188 | 11.528 |
| w18 | 11 | 0.075827 | 5.095 |
| w19 | 13 | 0.076607 | 9.363 |
| w21 | 0 | -0.050976 | 0.0 |
| w22 | 0 | -0.023304 | 0.0 |
| w23 | 8 | -0.050147 | -6.656 |
| w24 | 14 | -0.025851 | -1.585 |
| w25 | 12 | 0.047088 | 2.292 |
| w26 | 11 | -0.013524 | -8.13 |
| w27 | 12 | 0.21385 | 30.524 |
| w28 | 9 | -0.010565 | -0.771 |
| w29 | 7 | 0.055034 | 4.27 |
| w30 | 10 | -0.074628 | -6.244 |
| w31 | 16 | 0.046396 | 1.811 |
| w32 | 16 | -0.024426 | -6.744 |

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 15 | 0.077794 | 10.654 |
| w10 | 15 | 0.016429 | -0.917 |
| w11 | 15 | -0.012656 | -2.259 |
| w12 | 14 | -0.061274 | -8.19 |
| w13 | 11 | 0.004392 | -2.851 |
| w14 | 17 | 0.194357 | 20.239 |
| w15 | 16 | -0.048468 | -11.328 |
| w16 | 8 | 0.075522 | 4.75 |
| w17 | 11 | 0.04826 | 1.856 |
| w18 | 17 | 0.03978 | -0.27 |
| w19 | 15 | 0.120972 | 9.995 |
| w20 | 14 | -0.0137 | -2.302 |
| w21 | 14 | -0.023408 | -3.978 |
| w22 | 13 | -0.024997 | -6.563 |
| w23 | 11 | 0.06802 | -1.374 |
| w24 | 6 | 0.027862 | 2.228 |
| w25 | 6 | 0.353877 | 58.082 |
| w26 | 13 | -0.080354 | -13.063 |
| w27 | 13 | 0.009268 | -1.213 |
| w28 | 14 | -0.007181 | -4.232 |
| w29 | 11 | -0.099393 | -11.674 |
| w30 | 6 | -0.086916 | -9.188 |
| w31 | 8 | -0.025115 | -5.45 |
| w32 | 15 | -0.039233 | -6.344 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 11 | -0.042909 | -2.603 |
| w4 | 14 | -0.161931 | -12.507 |
| w5 | 11 | 0.000516 | 2.75 |
| w6 | 9 | -0.047102 | -0.006 |
| w7 | 10 | 0.096725 | 9.533 |
| w8 | 16 | 0.032397 | 5.249 |
| w9 | 15 | 0.161205 | 26.148 |
| w10 | 12 | -0.001692 | -1.221 |
| w11 | 12 | -0.037387 | -5.27 |
| w12 | 12 | -0.048311 | -4.814 |
| w13 | 13 | 0.091742 | 10.075 |
| w14 | 9 | 0.305957 | 32.563 |
| w15 | 8 | -0.046638 | -3.176 |
| w16 | 9 | -0.146182 | -10.222 |
| w17 | 7 | 0.108241 | 10.503 |
| w18 | 13 | 0.065502 | 5.444 |
| w19 | 11 | 0.069175 | 5.079 |
| w20 | 13 | 0.081404 | 7.538 |
| w21 | 15 | -0.008075 | -0.759 |
| w22 | 16 | -0.007198 | 0.731 |
| w23 | 6 | -0.122647 | -7.843 |
| w24 | 14 | -0.056674 | -6.194 |
| w25 | 6 | 0.018306 | 2.779 |
| w26 | 7 | 0.0228 | 0.785 |
| w27 | 12 | 0.070971 | 5.933 |
| w28 | 12 | -0.006016 | -1.825 |
| w29 | 14 | 0.085393 | 11.252 |
| w30 | 10 | -0.028222 | -2.794 |
| w31 | 16 | 0.074034 | 8.311 |
| w32 | 15 | -0.015517 | -3.017 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 16 | 0.043208 | 1.123 |
| w14 | 12 | 0.30887 | 31.568 |
| w15 | 6 | -0.080293 | -3.954 |
| w16 | 9 | 0.024186 | 6.106 |
| w17 | 11 | 0.022818 | 6.313 |
| w18 | 10 | -0.118879 | -14.134 |
| w19 | 15 | 0.128813 | 11.537 |
| w20 | 15 | -0.013988 | -1.411 |
| w21 | 17 | 0.004775 | 0.446 |
| w22 | 17 | -0.007322 | -3.121 |
| w23 | 14 | -0.018468 | -3.58 |
| w24 | 15 | 0.03905 | 0.979 |
| w25 | 6 | 0.143364 | 10.982 |
| w26 | 16 | -0.070595 | -13.062 |
| w27 | 12 | 0.053789 | 6.758 |
| w28 | 11 | -0.03674 | -6.418 |
| w29 | 15 | 0.104876 | 10.411 |
| w30 | 15 | -0.050008 | -6.7 |
| w31 | 15 | 0.068673 | 3.665 |
| w32 | 15 | 0.085089 | 6.769 |

- ATOMUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.105328 | 12.741 |
| w15 | 9 | -0.030806 | -4.431 |
| w16 | 7 | -0.088998 | -5.942 |
| w17 | 13 | 0.113639 | 14.449 |
| w18 | 10 | 0.012402 | 0.856 |
| w19 | 10 | 0.120884 | 6.905 |
| w20 | 12 | -0.036416 | -7.525 |
| w21 | 17 | 0.01993 | -1.322 |
| w22 | 16 | -0.02387 | -4.428 |
| w23 | 13 | 0.026682 | -0.705 |
| w24 | 16 | 0.065773 | -2.546 |
| w25 | 10 | 0.140774 | 9.817 |
| w26 | 18 | -0.090869 | -13.66 |
| w27 | 14 | -0.033521 | -11.569 |
| w28 | 12 | -0.023931 | -4.271 |
| w29 | 16 | 0.085747 | 4.234 |
| w30 | 14 | -0.100291 | -12.195 |
| w31 | 12 | 0.081766 | 3.93 |
| w32 | 15 | -0.004029 | -5.688 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.000719 | -0.763 |
| w18 | 11 | -0.027148 | -2.484 |
| w19 | 11 | 0.04832 | 1.172 |
| w20 | 14 | 0.021959 | 1.573 |
| w21 | 14 | -0.029816 | -7.229 |
| w22 | 14 | 0.036358 | 0.75 |
| w23 | 14 | 0.038191 | 3.166 |
| w24 | 15 | -0.06199 | -11.754 |
| w25 | 10 | 0.022313 | -1.847 |
| w26 | 17 | -0.02929 | -7.033 |
| w27 | 12 | -0.020489 | -6.788 |
| w28 | 9 | -0.048674 | -4.108 |
| w29 | 17 | 0.091878 | 7.014 |
| w30 | 15 | 0.014321 | -1.513 |
| w31 | 15 | 0.023115 | -0.576 |
| w32 | 14 | -0.101941 | -11.752 |

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | 0.064151 | 7.85 |
| w18 | 12 | -0.015244 | -1.516 |
| w19 | 16 | 0.104125 | 7.935 |
| w20 | 15 | -0.000221 | -3.17 |
| w21 | 15 | 0.104329 | 8.408 |
| w22 | 14 | 0.044249 | 3.055 |
| w23 | 8 | 0.018474 | 0.287 |
| w24 | 12 | 0.026602 | 2.769 |
| w25 | 8 | 0.122275 | 8.035 |
| w26 | 9 | 0.041168 | 5.569 |
| w27 | 11 | -0.007224 | 4.463 |
| w28 | 15 | -0.034026 | -1.837 |
| w29 | 15 | 0.007212 | -0.886 |
| w30 | 12 | -0.01936 | -5.414 |
| w31 | 12 | 0.139813 | 9.47 |
| w32 | 12 | 0.016699 | -1.442 |

- DOTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.027979 | -4.246 |
| w19 | 14 | 0.126843 | 10.201 |
| w20 | 13 | -0.031002 | -2.903 |
| w21 | 15 | -0.033394 | -5.061 |
| w22 | 15 | 0.117149 | 12.411 |
| w23 | 12 | -0.077789 | -10.76 |
| w24 | 15 | 0.064917 | -5.644 |
| w25 | 9 | 0.11266 | 4.538 |
| w26 | 17 | -0.164193 | -23.013 |
| w27 | 15 | -0.045425 | -9.816 |
| w28 | 13 | -0.130941 | -13.048 |
| w29 | 18 | 0.150199 | 14.923 |
| w30 | 16 | -0.058275 | -9.711 |
| w31 | 14 | 0.024348 | -0.034 |
| w32 | 16 | 0.036118 | 0.032 |

- AVAXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | 0.038788 | 3.224 |
| w23 | 13 | -0.127516 | -11.245 |
| w24 | 15 | 0.006016 | -0.534 |
| w25 | 7 | -0.01251 | -1.125 |
| w26 | 14 | -0.004518 | -3.392 |
| w27 | 14 | 0.007676 | -0.935 |
| w28 | 11 | 0.008485 | -0.75 |
| w29 | 16 | 0.104373 | 9.556 |
| w30 | 17 | -0.063847 | -8.072 |
| w31 | 16 | 0.115384 | 9.29 |
| w32 | 14 | -0.149663 | -16.643 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | 0.086863 | -0.065 |
| w25 | 7 | 0.016139 | 1.535 |
| w26 | 11 | -0.040548 | -5.27 |
| w27 | 15 | 0.132547 | 12.219 |
| w28 | 14 | -0.065725 | -7.867 |
| w29 | 17 | 0.148763 | 15.484 |
| w30 | 16 | 0.014486 | -0.498 |
| w31 | 16 | 0.129912 | 11.78 |
| w32 | 14 | 0.053993 | 3.398 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | 0.045256 | 8.588 |
| w28 | 10 | -0.061862 | -4.716 |
| w29 | 10 | 0.07457 | 4.626 |
| w30 | 15 | 0.008496 | 1.826 |
| w31 | 15 | 0.109097 | 8.472 |
| w32 | 17 | 0.000512 | -2.128 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | 0.064415 | 4.334 |
| w8 | 15 | 0.051532 | 4.546 |
| w9 | 15 | 0.107192 | 12.447 |
| w10 | 15 | -0.002209 | -0.096 |
| w11 | 17 | -0.048601 | -11.385 |
| w12 | 15 | -0.127908 | -13.966 |
| w13 | 15 | -0.044711 | -9.844 |
| w14 | 10 | 0.090419 | 8.815 |
| w15 | 9 | -0.015087 | -3.46 |
| w16 | 10 | 0.221395 | 28.117 |
| w17 | 15 | 0.046035 | 3.688 |
| w18 | 17 | -0.008237 | -2.047 |
| w19 | 14 | 0.1134 | 9.449 |
| w20 | 15 | 0.021625 | 1.525 |
| w21 | 17 | -0.095144 | -9.951 |
| w22 | 15 | 0.020264 | 0.62 |
| w23 | 13 | -0.041614 | -3.781 |
| w24 | 13 | 0.01218 | -2.388 |
| w25 | 13 | 0.161716 | 14.841 |
| w26 | 13 | -0.045758 | -9.477 |
| w27 | 8 | -0.022902 | -3.724 |
| w28 | 13 | -0.101291 | -9.896 |
| w29 | 16 | 0.098452 | 9.945 |
| w30 | 8 | 0.097865 | 9.239 |
| w31 | 12 | 0.031699 | 1.957 |
| w32 | 7 | 0.064901 | 8.237 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | -0.021981 | -2.263 |
| w9 | 15 | 0.102816 | 13.119 |
| w10 | 15 | -0.017247 | -2.871 |
| w11 | 15 | 0.023138 | -0.201 |
| w12 | 11 | -0.004509 | -2.615 |
| w13 | 14 | 0.02309 | -0.41 |
| w14 | 12 | 0.157271 | 21.719 |
| w15 | 8 | 0.109698 | 9.263 |
| w16 | 9 | 0.139825 | 14.934 |
| w17 | 12 | 0.041077 | 3.746 |
| w18 | 17 | -0.021334 | -5.632 |
| w19 | 12 | 0.168218 | 14.802 |
| w20 | 13 | -0.027274 | -5.786 |
| w21 | 16 | 0.030449 | 0.007 |
| w22 | 14 | -0.123035 | -16.097 |
| w23 | 12 | -0.099451 | -11.722 |
| w24 | 10 | -0.025111 | -3.204 |
| w25 | 14 | 0.079377 | 6.01 |
| w26 | 12 | 0.083908 | 5.101 |
| w27 | 11 | -0.073595 | -11.681 |
| w28 | 10 | -0.133421 | -5.803 |
| w29 | 8 | -0.035782 | -10.261 |
| w30 | 9 | 0.065543 | 6.219 |
| w31 | 13 | -0.022606 | -3.682 |
| w32 | 17 | -0.022213 | -5.421 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | 0.137825 | 9.172 |
| w20 | 16 | 0.004671 | -2.121 |
| w21 | 13 | 0.073878 | 4.995 |
| w22 | 15 | 0.031418 | -0.13 |
| w23 | 14 | -0.016692 | -2.652 |
| w24 | 14 | -0.053752 | -8.844 |
| w25 | 13 | 0.054889 | 0.569 |
| w26 | 17 | -0.19092 | -24.251 |
| w27 | 12 | -0.063192 | -8.027 |
| w28 | 13 | -0.120093 | -10.688 |
| w29 | 13 | -0.02008 | -6.06 |
| w30 | 14 | 0.062677 | 4.112 |
| w31 | 15 | 0.064212 | 2.642 |
| w32 | 17 | -0.004991 | -4.915 |

- AAVEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 17 | 0.059048 | 4.46 |
| w20 | 14 | 0.078538 | 6.987 |
| w21 | 14 | 0.035246 | 1.314 |
| w22 | 16 | 0.001443 | -0.736 |
| w23 | 15 | -0.031923 | -5.847 |
| w24 | 13 | -0.031075 | 0.648 |
| w25 | 7 | 0.037658 | 2.047 |
| w26 | 12 | -0.132549 | -14.595 |
| w27 | 6 | 0.037716 | 5.506 |
| w28 | 11 | -0.007758 | -1.542 |
| w29 | 10 | 0.118913 | 9.472 |
| w30 | 13 | -0.040103 | -5.08 |
| w31 | 14 | -0.053325 | -7.612 |
| w32 | 17 | 0.028615 | 0.299 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.009027 | -2.909 |
| w22 | 14 | -0.018507 | -1.946 |
| w23 | 6 | 0.042225 | 1.145 |
| w24 | 12 | -0.037587 | 3.557 |
| w25 | 7 | 0.056008 | 1.197 |
| w26 | 17 | 0.050454 | 2.427 |
| w27 | 14 | 0.076984 | 4.72 |
| w28 | 15 | -0.005807 | -3.039 |
| w29 | 17 | 0.086179 | 7.643 |
| w30 | 16 | -0.04956 | -8.072 |
| w31 | 16 | 0.048348 | 0.607 |
| w32 | 17 | -0.023171 | -8.979 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | -0.117154 | -16.958 |
| w25 | 10 | 0.022514 | 1.079 |
| w26 | 14 | -0.05779 | -6.719 |
| w27 | 15 | -0.001928 | -3.34 |
| w28 | 14 | -0.057916 | -6.007 |
| w29 | 16 | 0.171349 | 18.946 |
| w30 | 10 | 0.022748 | 0.714 |
| w31 | 16 | 0.009184 | -1.596 |
| w32 | 15 | -0.00173 | -3.974 |

- ONDOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 18 | 0.138094 | 12.532 |
| w30 | 17 | -0.040839 | -5.315 |
| w31 | 15 | 0.03318 | 0.407 |
| w32 | 15 | -0.165543 | -21.909 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | 0.206504 | 16.998 |
| w20 | 14 | 0.248817 | 30.478 |
| w21 | 14 | 0.040849 | 3.831 |
| w22 | 14 | 0.04839 | 2.835 |
| w23 | 15 | -0.003519 | -2.665 |
| w24 | 17 | 0.05602 | -2.625 |
| w25 | 9 | 0.153002 | 11.919 |
| w26 | 17 | -0.097336 | -15.751 |
| w27 | 16 | -0.009264 | -8.131 |
| w28 | 12 | -0.123976 | -11.593 |
| w29 | 17 | 0.062455 | 3.069 |
| w30 | 16 | -0.103954 | -16.774 |
| w31 | 16 | 0.029131 | 0.399 |
| w32 | 16 | -0.111473 | -16.814 |

- GRTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 14 | 0.058805 | 2.708 |
| w20 | 17 | -0.109471 | -10.325 |
| w21 | 15 | 0.015882 | 0.758 |
| w22 | 16 | 0.05532 | 7.694 |
| w23 | 14 | -0.073901 | -7.644 |
| w24 | 13 | -0.060105 | -8.755 |
| w25 | 6 | 0.219347 | 21.514 |
| w26 | 13 | -0.021932 | -4.003 |
| w27 | 15 | 0.002912 | -4.481 |
| w28 | 15 | -0.056981 | -6.434 |
| w29 | 17 | 0.121578 | 10.913 |
| w30 | 15 | -0.008474 | -2.736 |
| w31 | 13 | 0.041373 | -0.248 |
| w32 | 14 | -0.102342 | -16.744 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 14 | 0.045895 | 2.396 |
| w31 | 14 | 0.134184 | 13.135 |
| w32 | 13 | -0.016432 | -4.844 |

- DOGEUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.099658 | -8.458 |
| w17 | 13 | -0.041439 | -3.65 |
| w18 | 15 | -0.011298 | -2.1 |
| w19 | 15 | 0.139573 | 14.915 |
| w20 | 15 | 0.029119 | 2.516 |
| w21 | 14 | 0.224251 | 35.528 |
| w22 | 15 | 0.045053 | 2.275 |
| w23 | 15 | -0.05995 | -8.957 |
| w24 | 16 | -0.116084 | -14.22 |
| w25 | 8 | -0.099044 | -11.584 |
| w26 | 12 | -0.081216 | -8.773 |
| w27 | 8 | 0.128767 | 18.722 |
| w28 | 13 | -0.039342 | -5.088 |
| w29 | 17 | 0.180882 | 21.531 |
| w30 | 15 | -0.032011 | -3.867 |
| w31 | 15 | 0.004006 | -2.305 |
| w32 | 15 | -0.047612 | -8.025 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 365 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 7 | 0.008723 | 3.462 |
| w28 | 12 | -0.092818 | -9.479 |
| w29 | 18 | 0.10057 | 8.815 |
| w30 | 16 | -0.035784 | -6.316 |
| w31 | 15 | 0.037779 | 0.072 |
| w32 | 17 | 0.014929 | -2.304 |

