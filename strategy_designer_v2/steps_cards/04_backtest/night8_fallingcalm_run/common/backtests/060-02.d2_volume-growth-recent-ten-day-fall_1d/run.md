# Backtest of 060-02.d2_volume-growth-recent-ten-day-fall_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d2_volume-growth-recent-ten-day-fall_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | 0.041821 | 1.717 |
| w2 | 5 | -0.005958 | 0.265 |
| w3 | 6 | -0.163628 | -7.9 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 19 | 0.142297 | 27.05 |
| w8 | 10 | 0.089837 | 2.0 |
| w9 | 17 | -0.032439 | -16.254 |
| w10 | 5 | 0.092574 | 2.647 |
| w11 | 2 | 0.052017 | 3.943 |
| w12 | 24 | 0.020337 | 11.497 |
| w13 | 14 | 0.089758 | 8.138 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.034784 | -2.784 |
| w17 | 23 | 0.006408 | -10.151 |
| w18 | 8 | 0.076411 | 2.691 |
| w19 | 25 | 0.125174 | 11.309 |
| w20 | 23 | 0.139104 | 6.12 |
| w21 | 35 | 0.080629 | 7.516 |
| w22 | 2 | -0.000928 | -6.218 |
| w23 | 5 | -0.001579 | 0.239 |
| w24 | 6 | 0.123896 | 3.047 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.018009 | -6.194 |
| w27 | 0 | None | 0.0 |
| w28 | 17 | 0.002534 | -0.007 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.078969 | -9.804 |
| w31 | 17 | -0.015631 | -21.622 |
| w32 | 18 | 0.053793 | 7.271 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.061244 | 12.876 |
| w2 | 6 | 0.04783 | 6.673 |
| w3 | 2 | -0.060632 | -2.604 |
| w4 | 6 | -8.5e-05 | -3.541 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | 0.01802 | -4.296 |
| w7 | 21 | 0.131854 | 16.996 |
| w8 | 26 | 0.166782 | 38.504 |
| w9 | 27 | 0.129958 | 18.705 |
| w10 | 4 | -0.059565 | 1.371 |
| w11 | 14 | 0.090621 | 15.823 |
| w12 | 28 | 0.043619 | 6.682 |
| w13 | 13 | -4.3e-05 | -13.092 |
| w14 | 7 | -0.003017 | -2.969 |
| w15 | 7 | -0.064415 | -15.038 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.036515 | 8.141 |
| w18 | 10 | 0.027438 | -3.665 |
| w19 | 22 | -0.079501 | -6.151 |
| w20 | 24 | -0.055738 | -26.667 |
| w21 | 9 | -0.058345 | -5.232 |
| w22 | 8 | -0.047029 | -2.604 |
| w23 | 8 | -0.007096 | -1.386 |
| w24 | 10 | -0.0231 | -1.326 |
| w25 | 2 | 0.017508 | 5.7 |
| w26 | 27 | -0.014687 | 4.487 |
| w27 | 6 | -0.038548 | -8.01 |
| w28 | 14 | 0.059391 | 5.081 |
| w29 | 2 | -0.257981 | -7.98 |
| w30 | 27 | 0.012752 | -3.34 |
| w31 | 27 | -0.144749 | -23.216 |
| w32 | 16 | 0.065799 | 0.644 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 12 | 0.058384 | 20.301 |
| w8 | 19 | 0.038379 | 29.522 |
| w9 | 12 | -0.048277 | 9.414 |
| w10 | 21 | 0.059447 | 11.291 |
| w11 | 14 | 0.063629 | 12.068 |
| w12 | 21 | 0.144928 | 14.189 |
| w13 | 12 | 0.058183 | -0.333 |
| w14 | 4 | -0.076584 | -2.544 |
| w15 | 8 | 0.015685 | -2.62 |
| w16 | 6 | -0.201868 | -0.522 |
| w17 | 12 | 0.059119 | 11.877 |
| w18 | 16 | -0.084903 | -3.394 |
| w19 | 16 | 0.104624 | 23.028 |
| w21 | 10 | 0.03822 | 5.897 |
| w22 | 4 | -0.03277 | -2.589 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.061915 | -5.442 |
| w25 | 14 | -0.093253 | -7.1 |
| w26 | 17 | 0.012322 | 3.522 |
| w27 | 5 | -0.067279 | -0.293 |
| w28 | 11 | 0.002453 | -0.49 |
| w29 | 1 | 0.035987 | -1.559 |
| w30 | 25 | -0.0182 | 11.119 |
| w31 | 24 | -0.131043 | -50.529 |
| w32 | 23 | -0.037543 | -9.772 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 23 | 0.026082 | 11.057 |
| w9 | 23 | -0.208757 | -59.06 |
| w10 | 13 | -0.038645 | -2.408 |
| w11 | 14 | 0.072347 | 4.772 |
| w12 | 26 | -0.085956 | -2.494 |
| w13 | 18 | 0.006244 | 1.117 |
| w14 | 10 | -0.109102 | -7.373 |
| w15 | 8 | -0.106459 | -9.537 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.019424 | 3.912 |
| w18 | 20 | -0.049268 | -14.242 |
| w19 | 23 | 0.094973 | 37.836 |
| w20 | 17 | 0.092193 | -6.372 |
| w21 | 20 | -0.074292 | -4.841 |
| w22 | 13 | -0.062325 | -9.898 |
| w23 | 19 | 0.002631 | 4.611 |
| w24 | 4 | 1.3e-05 | -0.549 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | 0.068505 | 10.378 |
| w27 | 7 | -0.124637 | -11.755 |
| w28 | 24 | -0.108915 | -11.95 |
| w29 | 2 | 0.142667 | 4.649 |
| w30 | 17 | 0.220305 | 18.094 |
| w31 | 21 | -0.083584 | -4.142 |
| w32 | 17 | -0.125297 | -48.24 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 8 | 0.036932 | -2.844 |
| w3 | 22 | 0.082598 | -16.582 |
| w4 | 0 | None | 0.0 |
| w5 | 6 | 0.007083 | -0.297 |
| w6 | 7 | -0.041645 | -7.314 |
| w7 | 15 | 0.173483 | 31.085 |
| w8 | 26 | 0.157331 | 56.229 |
| w9 | 26 | -0.021373 | -15.664 |
| w10 | 4 | 0.029425 | 0.41 |
| w11 | 11 | 0.033828 | 6.11 |
| w12 | 22 | 0.073285 | 15.932 |
| w13 | 7 | 0.105506 | 4.826 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.085339 | -12.488 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.02821 | -4.13 |
| w18 | 1 | -0.036724 | -1.255 |
| w19 | 20 | 0.159461 | 19.185 |
| w20 | 18 | 0.032667 | -14.792 |
| w21 | 20 | 0.054333 | 14.775 |
| w22 | 2 | -0.062606 | -4.937 |
| w23 | 7 | -0.035126 | 0.578 |
| w24 | 12 | 0.055289 | 3.896 |
| w25 | 1 | None | -0.034 |
| w26 | 20 | 0.051566 | -4.584 |
| w27 | 8 | 0.058063 | -11.094 |
| w28 | 21 | 0.047929 | 2.411 |
| w29 | 2 | -0.023917 | 18.295 |
| w30 | 26 | 0.02577 | 6.689 |
| w31 | 20 | -0.047338 | -29.965 |
| w32 | 8 | 0.127501 | 11.308 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 12 | 0.069046 | 24.696 |
| w12 | 23 | -0.069041 | -9.011 |
| w13 | 13 | 0.025555 | -12.463 |
| w14 | 0 | None | 0.0 |
| w15 | 16 | -0.034644 | -13.881 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.075569 | 1.99 |
| w18 | 12 | -0.018675 | 0.92 |
| w19 | 33 | 0.018599 | -11.197 |
| w20 | 17 | 0.023387 | -3.734 |
| w21 | 27 | 0.04183 | 5.669 |
| w22 | 2 | -0.079421 | -7.025 |
| w23 | 18 | 0.042351 | 16.275 |
| w24 | 8 | 0.08206 | 1.626 |
| w25 | 5 | -0.051257 | -1.589 |
| w26 | 37 | 0.014056 | 4.44 |
| w27 | 11 | 0.004055 | -24.503 |
| w28 | 22 | -0.043839 | -14.339 |
| w29 | 5 | -0.066813 | -16.257 |
| w30 | 23 | 0.026812 | -6.709 |
| w31 | 30 | 0.107812 | 19.112 |
| w32 | 16 | -0.050675 | -29.65 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 19 | 0.068351 | -4.161 |
| w14 | 5 | 0.114414 | 8.985 |
| w15 | 13 | 0.045159 | 7.014 |
| w16 | 2 | -0.134104 | -4.235 |
| w17 | 6 | 0.020216 | 1.28 |
| w18 | 10 | 0.046184 | 6.067 |
| w19 | 24 | 0.042455 | 2.245 |
| w20 | 24 | 0.051321 | 6.669 |
| w21 | 16 | 0.060913 | 10.947 |
| w22 | 10 | -0.026742 | -3.389 |
| w23 | 31 | 0.081854 | 34.595 |
| w24 | 19 | 0.007385 | -2.634 |
| w25 | 8 | -0.17954 | -19.975 |
| w26 | 41 | 0.071197 | 15.683 |
| w27 | 5 | -0.015919 | -5.904 |
| w28 | 24 | 0.034415 | 4.298 |
| w29 | 6 | -0.100368 | -7.167 |
| w30 | 40 | 0.06495 | 22.658 |
| w31 | 20 | -0.050053 | -34.232 |
| w32 | 14 | 0.017326 | 4.273 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | -0.0172 | -1.703 |
| w16 | 0 | 0.010803 | 0.0 |
| w17 | 21 | 0.007651 | 2.685 |
| w18 | 8 | -0.080934 | -10.287 |
| w19 | 25 | 0.023461 | 12.414 |
| w20 | 23 | -0.021765 | -13.68 |
| w21 | 24 | 0.021605 | -35.985 |
| w22 | 15 | -0.201497 | -9.99 |
| w23 | 28 | 0.00889 | -0.941 |
| w24 | 11 | 0.057545 | -24.989 |
| w25 | 9 | -0.150336 | -12.067 |
| w26 | 23 | 0.065413 | 22.069 |
| w27 | 5 | -0.03116 | -4.503 |
| w28 | 23 | -0.080365 | -7.969 |
| w29 | 10 | 0.038178 | 12.526 |
| w30 | 34 | 0.088209 | 9.653 |
| w31 | 21 | -0.034574 | -9.711 |
| w32 | 18 | -0.133817 | -13.134 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.013383 | 0.656 |
| w16 | 2 | 0.010493 | 0.853 |
| w17 | 13 | 0.010317 | 2.289 |
| w18 | 11 | 0.006585 | 5.148 |
| w19 | 19 | 0.05726 | 8.314 |
| w20 | 12 | -0.10886 | -5.93 |
| w21 | 20 | -0.009202 | -16.297 |
| w22 | 4 | 0.035402 | 1.025 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.026465 | -5.01 |
| w26 | 2 | -0.058957 | -3.859 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.077252 | -10.831 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | 0.026206 | 8.774 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.071567 | -3.035 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.040355 | -7.062 |
| w18 | 9 | -0.008853 | -0.047 |
| w19 | 33 | -0.03167 | -4.649 |
| w20 | 25 | -0.000206 | -20.163 |
| w21 | 17 | 0.011806 | -3.305 |
| w22 | 10 | -0.002364 | -5.604 |
| w23 | 22 | -0.008796 | 14.55 |
| w24 | 20 | -0.027858 | 7.783 |
| w25 | 6 | -0.072599 | -3.545 |
| w26 | 30 | -0.028694 | -11.615 |
| w27 | 12 | -0.011883 | -20.861 |
| w28 | 22 | 0.080957 | 9.949 |
| w29 | 11 | 0.058571 | -5.928 |
| w30 | 30 | 0.020693 | 1.422 |
| w31 | 31 | 0.053753 | 3.731 |
| w32 | 26 | -0.125513 | -26.096 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 29 | 0.028992 | 7.244 |
| w22 | 9 | -0.088814 | -5.829 |
| w23 | 32 | 0.034097 | 19.13 |
| w24 | 13 | 0.047069 | 14.731 |
| w25 | 10 | -0.103724 | -1.174 |
| w26 | 23 | 0.048837 | 13.328 |
| w27 | 4 | -0.03425 | 2.332 |
| w28 | 21 | 0.115007 | 20.018 |
| w29 | 1 | -0.050223 | -7.296 |
| w30 | 19 | 0.081513 | 7.503 |
| w31 | 27 | -0.200804 | -26.885 |
| w32 | 15 | -0.098849 | -32.826 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | -0.081605 | -14.131 |
| w23 | 33 | 0.017862 | 11.81 |
| w24 | 26 | -0.056171 | -7.689 |
| w25 | 2 | -0.034355 | -7.025 |
| w26 | 16 | -0.070449 | -4.601 |
| w27 | 5 | -0.011914 | -5.265 |
| w28 | 35 | 0.135807 | 18.573 |
| w29 | 9 | -0.025396 | 1.3 |
| w30 | 20 | 0.016369 | -3.927 |
| w31 | 12 | -0.06098 | 1.733 |
| w32 | 5 | 0.059847 | -9.682 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 11 | -0.007901 | 6.402 |
| w26 | 27 | 0.099997 | 34.702 |
| w27 | 0 | None | 0.0 |
| w28 | 23 | -0.016753 | -32.041 |
| w29 | 3 | -0.128001 | -14.394 |
| w30 | 14 | 0.03714 | -11.551 |
| w31 | 20 | -0.101039 | -21.837 |
| w32 | 17 | -0.016309 | -4.537 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 9 | -0.081826 | -16.613 |
| w6 | 10 | 0.059641 | 14.484 |
| w7 | 17 | 0.161752 | 40.726 |
| w8 | 20 | -0.094582 | -12.305 |
| w9 | 24 | 0.025538 | -11.813 |
| w10 | 8 | 0.008723 | 0.645 |
| w11 | 7 | 0.101053 | 29.899 |
| w12 | 33 | -0.14931 | -25.424 |
| w13 | 12 | 0.022289 | 28.09 |
| w14 | 2 | 0.001309 | -0.751 |
| w15 | 10 | -0.011039 | 8.126 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.007709 | 4.7 |
| w18 | 1 | None | -0.01 |
| w19 | 9 | 0.062831 | 3.937 |
| w20 | 19 | 0.052661 | -4.571 |
| w21 | 29 | 0.102706 | 35.044 |
| w22 | 7 | -0.053296 | -12.162 |
| w23 | 25 | 0.012585 | 7.649 |
| w24 | 8 | 0.022041 | -0.334 |
| w25 | 19 | -0.074498 | -20.452 |
| w26 | 18 | 0.123287 | 2.954 |
| w27 | 7 | -0.046023 | -14.954 |
| w28 | 17 | 0.145354 | 11.005 |
| w29 | 10 | 0.047158 | 5.823 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.022622 | -9.802 |
| w32 | 2 | 0.024309 | 2.93 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | 0.020528 | -4.536 |
| w7 | 30 | 0.163384 | 36.799 |
| w8 | 35 | 0.153095 | 65.478 |
| w9 | 23 | 0.110051 | 11.18 |
| w10 | 9 | 0.001119 | 2.928 |
| w11 | 6 | 0.046161 | 6.01 |
| w12 | 33 | -0.113569 | -11.444 |
| w13 | 11 | 0.068432 | 19.321 |
| w14 | 2 | -0.137924 | 0.585 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.010828 | 0.697 |
| w18 | 10 | -0.051359 | -13.681 |
| w19 | 11 | -0.083684 | -12.589 |
| w20 | 22 | 0.195429 | 33.146 |
| w21 | 15 | -0.05023 | -6.444 |
| w22 | 4 | 0.221039 | 10.076 |
| w23 | 10 | -0.125675 | -4.925 |
| w24 | 7 | 0.006798 | 4.909 |
| w25 | 20 | 0.12057 | 35.815 |
| w26 | 6 | -0.160337 | -1.826 |
| w27 | 6 | 0.018421 | -7.555 |
| w28 | 4 | -0.147562 | -12.769 |
| w29 | 11 | 0.045497 | 6.412 |
| w30 | 6 | 0.024872 | 1.157 |
| w31 | 18 | 0.05264 | 9.911 |
| w32 | 9 | -0.044551 | 8.021 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.051304 | 8.792 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | 0.003075 | 12.823 |
| w20 | 18 | -0.085489 | -23.905 |
| w21 | 30 | -0.040963 | -7.946 |
| w22 | 8 | 0.016629 | -5.728 |
| w23 | 32 | 0.065807 | 7.248 |
| w24 | 8 | 0.027915 | -0.822 |
| w25 | 21 | -0.049653 | -10.659 |
| w26 | 26 | 0.023154 | -2.168 |
| w27 | 8 | 0.055642 | -3.03 |
| w28 | 14 | 0.134973 | 16.854 |
| w29 | 11 | 0.025582 | -3.171 |
| w30 | 24 | 0.014077 | -1.365 |
| w31 | 31 | 0.046789 | -2.778 |
| w32 | 2 | 0.071754 | 41.045 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.113477 | -16.524 |
| w19 | 14 | -0.064452 | -12.436 |
| w20 | 21 | -0.078001 | -10.235 |
| w21 | 25 | -0.034148 | -7.468 |
| w22 | 12 | -0.011431 | -13.68 |
| w23 | 21 | 0.098716 | 18.495 |
| w24 | 3 | 0.054184 | -1.296 |
| w25 | 6 | -0.052149 | -5.218 |
| w26 | 17 | -0.099275 | -5.956 |
| w27 | 0 | None | 0.0 |
| w28 | 24 | 0.098748 | 6.32 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | 0.167827 | 2.135 |
| w31 | 43 | 0.122767 | 34.161 |
| w32 | 11 | 0.053094 | 12.298 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | 0.076987 | 4.736 |
| w21 | 9 | 0.145226 | 23.598 |
| w22 | 2 | -0.005493 | -3.811 |
| w23 | 5 | -0.068717 | -5.612 |
| w24 | 5 | 0.065451 | -12.586 |
| w25 | 5 | -0.039141 | -1.325 |
| w26 | 26 | 0.030526 | 7.287 |
| w27 | 5 | 0.013078 | -3.816 |
| w28 | 24 | -0.000536 | -1.993 |
| w29 | 6 | -0.174644 | -20.84 |
| w30 | 25 | 0.031799 | 2.511 |
| w31 | 24 | -0.027546 | -15.573 |
| w32 | 5 | 0.017734 | 0.286 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.070636 | 4.637 |
| w23 | 24 | 0.011924 | 5.069 |
| w24 | 13 | 0.000782 | -11.753 |
| w25 | 16 | -0.103024 | -3.552 |
| w26 | 26 | -0.034145 | -5.366 |
| w27 | 8 | 0.070881 | 1.233 |
| w28 | 19 | 0.052253 | 3.885 |
| w29 | 7 | 0.04311 | 7.602 |
| w30 | 19 | 0.05217 | 14.311 |
| w31 | 19 | 1.2e-05 | 7.72 |
| w32 | 5 | -0.008016 | -1.978 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 24 | -0.058119 | -21.3 |
| w29 | 11 | -0.079254 | -4.162 |
| w30 | 38 | 0.041184 | 39.767 |
| w31 | 21 | -0.033679 | -19.652 |
| w32 | 6 | -0.113236 | -5.074 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 18 | -0.082007 | -0.008 |
| w18 | 25 | 0.014504 | 2.273 |
| w19 | 27 | -0.007594 | -12.657 |
| w20 | 17 | -0.075433 | -14.842 |
| w21 | 26 | 0.169098 | 29.64 |
| w22 | 1 | 0.052714 | 3.126 |
| w23 | 21 | 0.075128 | 14.905 |
| w24 | 17 | 0.003483 | 31.255 |
| w25 | 3 | 0.002966 | 2.622 |
| w26 | 36 | -0.117166 | -14.057 |
| w27 | 6 | -0.076503 | -2.524 |
| w28 | 16 | 0.021023 | 10.389 |
| w29 | 8 | -0.047888 | 2.19 |
| w30 | 19 | 0.043926 | 67.019 |
| w31 | 11 | -0.096181 | -6.43 |
| w32 | 19 | 0.040747 | 31.684 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.105787 | -16.007 |
| w19 | 20 | 0.06889 | 12.364 |
| w20 | 20 | 0.08211 | 12.427 |
| w21 | 24 | -0.025586 | -6.812 |
| w22 | 6 | 0.007416 | -2.76 |
| w23 | 25 | 0.053819 | 6.349 |
| w24 | 11 | 0.013128 | -2.067 |
| w25 | 1 | None | -0.065 |
| w26 | 26 | -0.018992 | 3.236 |
| w27 | 2 | -0.027981 | -7.099 |
| w28 | 20 | 0.046275 | 10.756 |
| w29 | 7 | -0.10232 | -5.863 |
| w30 | 31 | -0.066525 | -21.753 |
| w31 | 35 | 0.128029 | 27.122 |
| w32 | 17 | 0.027038 | 8.918 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 26 | 0.049447 | -1.796 |
| w29 | 10 | 0.07105 | 0.264 |
| w30 | 23 | 0.190295 | 47.051 |
| w31 | 10 | 0.047624 | 14.364 |
| w32 | 19 | -0.08356 | -8.968 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | 0.041993 | -5.489 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.02929 | 6.36 |
| w18 | 16 | -0.046775 | -0.828 |
| w19 | 20 | 0.028728 | 10.235 |
| w20 | 27 | 0.080708 | 2.479 |
| w21 | 16 | -0.066296 | -5.87 |
| w22 | 10 | -0.109413 | -17.145 |
| w23 | 5 | 0.026908 | 17.63 |
| w24 | 6 | -0.005672 | -4.165 |
| w25 | 2 | -0.012028 | -1.888 |
| w26 | 27 | 0.036901 | 12.674 |
| w27 | 7 | -0.070792 | -5.599 |
| w28 | 28 | -0.0279 | -4.048 |
| w29 | 5 | -0.166258 | -16.008 |
| w30 | 21 | 0.045627 | 17.543 |
| w31 | 28 | -0.060714 | -15.739 |
| w32 | 33 | -0.044693 | -25.03 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 9 | 0.031475 | -5.745 |
| w26 | 13 | 0.009434 | -6.881 |
| w27 | 6 | 0.016501 | -0.399 |
| w28 | 26 | 0.016137 | 1.702 |
| w29 | 3 | 0.010876 | -1.283 |
| w30 | 29 | 0.092643 | -2.43 |
| w31 | 14 | -0.074422 | -6.596 |
| w32 | 19 | 0.030774 | -16.226 |

