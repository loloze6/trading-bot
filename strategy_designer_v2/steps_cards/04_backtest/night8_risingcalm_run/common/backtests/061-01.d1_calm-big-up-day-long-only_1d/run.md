# Backtest of 061-01.d1_calm-big-up-day-long-only_1d

- Plan: `../../../../../03_test_plan/night8_risingcalm_run/plans/061-01.d1_calm-big-up-day-long-only_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 31 | -0.032877 | -3.542 |
| w2 | 12 | 0.139749 | 33.569 |
| w3 | 53 | 0.097666 | 101.82 |
| w4 | 9 | 0.130791 | -5.802 |
| w5 | 3 | 0.03701 | 19.188 |
| w6 | 11 | 0.028074 | 4.945 |
| w7 | 7 | -0.056862 | 8.761 |
| w8 | 38 | 0.068159 | 0.225 |
| w9 | 29 | -0.022853 | -41.847 |
| w10 | 26 | 0.032891 | 53.088 |
| w11 | 7 | 0.159779 | 49.13 |
| w12 | 24 | -0.073838 | -10.384 |
| w13 | 20 | -0.049587 | -2.104 |
| w14 | 27 | -0.038413 | 22.266 |
| w15 | 22 | -0.013277 | 94.096 |
| w16 | 7 | -0.068918 | -10.677 |
| w17 | 12 | 0.105655 | 20.233 |
| w18 | 30 | -0.111409 | -27.961 |
| w19 | 25 | 0.001752 | -16.104 |
| w20 | 17 | -0.026346 | -31.412 |
| w21 | 26 | 0.035733 | -26.054 |
| w22 | 31 | 0.065957 | 61.499 |
| w23 | 47 | -0.107187 | -27.978 |
| w24 | 17 | 0.022825 | 37.087 |
| w25 | 7 | 0.192384 | 40.973 |
| w26 | 14 | 0.035796 | -6.057 |
| w27 | 23 | 0.164152 | 50.75 |
| w28 | 23 | -0.026387 | -15.948 |
| w29 | 48 | -0.070794 | 6.72 |
| w30 | 22 | 0.063563 | -7.147 |
| w31 | 12 | 0.073836 | -21.616 |
| w32 | 28 | 0.163417 | 5.774 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.136995 | 0.0 |
| w2 | 0 | 0.092219 | 0.0 |
| w3 | 28 | -0.044575 | -13.232 |
| w4 | 9 | -0.013909 | 6.122 |
| w5 | 4 | -0.111531 | 26.439 |
| w6 | 15 | -0.028928 | 53.045 |
| w7 | 16 | -0.086592 | -12.465 |
| w8 | 33 | -0.056695 | -28.007 |
| w9 | 24 | -0.111872 | -37.197 |
| w10 | 12 | -0.004356 | 17.563 |
| w11 | 16 | 0.122995 | -5.351 |
| w12 | 36 | -0.032677 | -14.028 |
| w13 | 26 | -0.055619 | 32.183 |
| w14 | 31 | -0.19963 | 35.735 |
| w15 | 15 | 0.009791 | 26.028 |
| w16 | 8 | 0.044803 | 16.766 |
| w17 | 12 | 0.042726 | 26.531 |
| w18 | 29 | 0.075795 | -9.263 |
| w19 | 31 | -0.072347 | -24.243 |
| w20 | 21 | -0.069719 | -31.834 |
| w21 | 27 | 0.05325 | -2.698 |
| w22 | 32 | -0.042844 | 4.662 |
| w23 | 18 | 0.009321 | -14.896 |
| w24 | 47 | -0.05884 | -5.547 |
| w25 | 14 | 0.108487 | 9.776 |
| w26 | 18 | -0.066509 | -37.293 |
| w27 | 23 | 0.020217 | 17.305 |
| w28 | 2 | 0.003141 | -8.452 |
| w29 | 38 | 0.02302 | 18.134 |
| w30 | 22 | -0.144531 | -25.142 |
| w31 | 34 | 0.056103 | -41.271 |
| w32 | 44 | 0.082579 | -5.697 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 30 | -0.054247 | -15.634 |
| w13 | 12 | 0.080232 | 10.824 |
| w14 | 31 | -0.002995 | 56.421 |
| w15 | 18 | 0.139436 | 233.737 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.16166 | 52.397 |
| w18 | 39 | -0.014926 | -19.812 |
| w19 | 31 | 0.048733 | 6.297 |
| w21 | 0 | -0.029942 | 0.0 |
| w22 | 0 | -0.129542 | 0.0 |
| w23 | 10 | -0.038599 | 33.994 |
| w24 | 28 | 0.003138 | 38.485 |
| w25 | 18 | -0.010203 | 8.083 |
| w26 | 18 | -0.18165 | -17.718 |
| w27 | 12 | 0.03642 | 82.439 |
| w28 | 3 | -0.022065 | -15.189 |
| w29 | 36 | 0.1112 | 33.78 |
| w30 | 31 | 0.026285 | -13.81 |
| w31 | 25 | 0.149734 | -21.464 |
| w32 | 49 | 0.124912 | 12.105 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | -0.086355 | 11.408 |
| w14 | 37 | -0.164187 | 11.348 |
| w15 | 22 | 0.029933 | 7.912 |
| w16 | 4 | 0.039223 | 15.682 |
| w17 | 19 | 0.029322 | 24.865 |
| w18 | 41 | 0.086964 | -20.335 |
| w19 | 35 | 0.058752 | -11.479 |
| w20 | 8 | -0.051162 | 17.417 |
| w21 | 25 | -0.027745 | -27.485 |
| w22 | 42 | 0.025036 | 27.495 |
| w23 | 25 | -0.035071 | 38.013 |
| w24 | 25 | -0.031285 | 2.384 |
| w25 | 11 | -0.012451 | 70.233 |
| w26 | 17 | -0.052323 | -23.273 |
| w27 | 21 | -0.032466 | 7.751 |
| w28 | 22 | -0.20883 | -3.319 |
| w29 | 46 | -0.222242 | 10.523 |
| w30 | 30 | -0.033673 | -19.64 |
| w31 | 39 | -0.01975 | -26.767 |
| w32 | 23 | 0.214974 | -2.535 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 15 | -0.026336 | -1.615 |
| w8 | 35 | -0.037105 | -36.088 |
| w9 | 9 | -0.091963 | -37.233 |
| w10 | 22 | -0.128116 | 23.498 |
| w11 | 22 | 0.061115 | 41.529 |
| w12 | 32 | -0.031346 | -21.121 |
| w13 | 14 | -0.000506 | 86.95 |
| w14 | 28 | 0.059154 | 100.256 |
| w15 | 17 | 0.093736 | 51.558 |
| w16 | 9 | -0.014491 | 25.795 |
| w17 | 16 | 0.004704 | 32.009 |
| w18 | 28 | -0.076879 | -8.332 |
| w19 | 30 | 0.033391 | 4.257 |
| w20 | 6 | -0.173653 | -34.183 |
| w21 | 20 | 0.086427 | -28.911 |
| w22 | 42 | 0.063807 | 40.068 |
| w23 | 38 | -0.157073 | -20.135 |
| w24 | 29 | 0.008294 | 29.383 |
| w25 | 12 | 0.089905 | 77.96 |
| w26 | 11 | -0.018279 | -12.657 |
| w27 | 17 | 0.01379 | 6.14 |
| w28 | 7 | -0.084084 | -21.766 |
| w29 | 27 | 0.121627 | 75.435 |
| w30 | 21 | 0.018426 | -14.311 |
| w31 | 32 | 0.033805 | -21.359 |
| w32 | 36 | 0.04908 | 23.091 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 6 | -0.032161 | -2.372 |
| w17 | 26 | 0.093776 | 146.564 |
| w18 | 32 | -0.050671 | -39.751 |
| w19 | 22 | 0.089955 | -14.333 |
| w20 | 15 | -0.036749 | 4.3 |
| w21 | 24 | 0.041606 | -36.828 |
| w22 | 36 | 0.016069 | 60.949 |
| w23 | 33 | 0.009459 | -25.237 |
| w24 | 30 | 0.032742 | 83.805 |
| w25 | 10 | 0.056595 | 34.747 |
| w26 | 18 | -0.02435 | -27.933 |
| w27 | 33 | 0.078332 | 81.666 |
| w28 | 2 | 0.042395 | -5.069 |
| w29 | 37 | 0.117061 | 46.492 |
| w30 | 25 | 0.054805 | -29.457 |
| w31 | 27 | 0.06878 | -28.93 |
| w32 | 21 | 0.202984 | -0.405 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 23 | -0.051994 | 3.98 |
| w19 | 31 | -0.131155 | -33.314 |
| w20 | 31 | -0.018911 | -23.447 |
| w21 | 22 | 0.190127 | -9.129 |
| w22 | 35 | -0.009822 | 17.363 |
| w23 | 38 | -0.125458 | -53.963 |
| w24 | 25 | 0.058762 | 62.853 |
| w25 | 10 | 0.061953 | 37.919 |
| w26 | 16 | -0.017229 | -25.879 |
| w27 | 9 | 0.012678 | 28.996 |
| w28 | 1 | -0.031468 | -0.958 |
| w29 | 49 | 0.09589 | -8.73 |
| w30 | 22 | -0.015416 | -30.697 |
| w31 | 27 | 0.086806 | 6.315 |
| w32 | 22 | -0.016249 | -12.586 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | -0.011208 | 17.766 |
| w21 | 23 | 0.039945 | -10.669 |
| w22 | 27 | 0.114305 | 34.697 |
| w23 | 31 | -0.007807 | -48.022 |
| w24 | 30 | -0.040506 | 59.379 |
| w25 | 12 | 0.149711 | 35.221 |
| w26 | 28 | -0.035887 | -13.399 |
| w27 | 31 | -0.002098 | 21.8 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.050711 | 6.249 |
| w30 | 39 | 0.005094 | -42.354 |
| w31 | 28 | 0.207636 | -1.945 |
| w32 | 38 | 0.136237 | -9.011 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 35 | -0.090602 | -48.401 |
| w22 | 18 | 0.030022 | 23.508 |
| w23 | 35 | -0.01645 | 0.196 |
| w24 | 27 | 0.019655 | 62.202 |
| w25 | 23 | 0.131917 | 6.146 |
| w26 | 27 | -0.003215 | -6.292 |
| w27 | 22 | 0.012856 | 49.211 |
| w28 | 11 | -0.06466 | 6.432 |
| w29 | 46 | -0.088985 | 38.094 |
| w30 | 38 | -0.014253 | -27.429 |
| w31 | 42 | -0.136241 | 23.067 |
| w32 | 45 | 0.152341 | 1.108 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 33 | -0.145308 | 46.695 |
| w23 | 43 | -0.082981 | -41.092 |
| w24 | 34 | 0.013192 | 28.541 |
| w25 | 12 | 0.151893 | 43.146 |
| w26 | 8 | -0.000204 | -3.647 |
| w27 | 26 | 0.140716 | 30.495 |
| w28 | 9 | 0.004008 | -2.129 |
| w29 | 30 | 0.170447 | 15.871 |
| w30 | 19 | 0.019941 | -37.793 |
| w31 | 17 | -0.022667 | -29.623 |
| w32 | 38 | 0.100274 | -20.519 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 11 | -0.037366 | -23.813 |
| w27 | 27 | 0.17023 | 42.015 |
| w28 | 4 | -0.040811 | -12.39 |
| w29 | 37 | 0.056175 | 19.453 |
| w30 | 31 | 0.109948 | -23.358 |
| w31 | 33 | -0.005108 | -33.299 |
| w32 | 29 | 0.067216 | -16.155 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 21 | -0.026556 | 41.535 |
| w28 | 11 | 0.056738 | -17.272 |
| w29 | 33 | 0.105402 | 0.063 |
| w30 | 21 | 0.083978 | -2.989 |
| w31 | 22 | 0.011073 | -9.098 |
| w32 | 24 | 0.135678 | 127.824 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 23 | 0.044675 | -14.168 |
| w31 | 27 | 0.092819 | -20.752 |
| w32 | 37 | 0.189399 | 25.061 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 33 | -0.020511 | 33.925 |
| w11 | 25 | 0.020445 | -12.489 |
| w12 | 25 | 0.03437 | 6.791 |
| w13 | 0 | None | 0.0 |
| w14 | 27 | 0.038753 | 69.176 |
| w15 | 23 | 0.056951 | 7.46 |
| w16 | 13 | 0.095886 | 34.753 |
| w17 | 16 | -0.012936 | 19.827 |
| w18 | 17 | 0.055677 | -8.686 |
| w19 | 31 | 0.076508 | 4.642 |
| w20 | 14 | 0.098874 | 7.443 |
| w21 | 36 | -0.084101 | -51.658 |
| w22 | 32 | -0.128676 | -1.766 |
| w23 | 27 | -0.041768 | -45.634 |
| w24 | 41 | -0.09065 | 2.938 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.052321 | 0.285 |
| w27 | 13 | 0.108993 | 23.531 |
| w28 | 3 | -0.076009 | -12.796 |
| w29 | 29 | 0.157343 | 9.62 |
| w30 | 7 | -0.071081 | 57.354 |
| w31 | 5 | 0.197387 | 5.272 |
| w32 | 23 | -0.004325 | 92.318 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 16 | 0.170549 | 29.995 |
| w12 | 40 | -0.009095 | -21.861 |
| w13 | 19 | -0.049629 | 53.914 |
| w14 | 36 | -0.133775 | 30.97 |
| w15 | 23 | -0.093369 | 14.7 |
| w16 | 4 | -0.036124 | 39.392 |
| w17 | 16 | 0.07574 | 19.706 |
| w18 | 37 | -0.015057 | -30.884 |
| w19 | 16 | -0.014639 | -8.388 |
| w20 | 15 | 0.005025 | -4.58 |
| w21 | 39 | -0.072774 | -17.789 |
| w22 | 30 | -0.005484 | 17.89 |
| w23 | 49 | 0.063933 | -14.506 |
| w24 | 31 | -0.06516 | 9.374 |
| w25 | 2 | -0.017154 | -19.827 |
| w26 | 15 | -0.069395 | 5.438 |
| w27 | 23 | 0.168389 | 43.124 |
| w28 | 18 | -0.011363 | 20.184 |
| w29 | 20 | 0.107716 | -2.317 |
| w30 | 11 | -0.018903 | -3.206 |
| w31 | 19 | 0.016421 | 50.635 |
| w32 | 24 | -0.038331 | 42.465 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 24 | -0.052284 | 25.157 |
| w23 | 39 | -0.091065 | -35.198 |
| w24 | 34 | -0.064272 | 30.363 |
| w25 | 13 | -0.049964 | 44.513 |
| w26 | 8 | -0.051162 | -17.973 |
| w27 | 23 | -0.105207 | 22.799 |
| w28 | 1 | -0.05165 | -5.742 |
| w29 | 38 | 0.118717 | 10.451 |
| w30 | 29 | -0.060354 | -33.879 |
| w31 | 35 | 0.055307 | -36.336 |
| w32 | 30 | 0.247113 | 77.389 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 40 | -0.069567 | -31.605 |
| w24 | 28 | 0.141859 | 42.029 |
| w25 | 14 | 0.056703 | 47.181 |
| w26 | 18 | -0.00807 | 5.007 |
| w27 | 11 | 0.104632 | 29.401 |
| w28 | 2 | -0.128293 | 2.507 |
| w29 | 33 | 0.016904 | 37.312 |
| w30 | 19 | -0.050197 | -38.206 |
| w31 | 23 | 0.069035 | -33.104 |
| w32 | 19 | 0.025942 | 54.41 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 13 | 0.11478 | 6.325 |
| w26 | 18 | 0.038989 | -1.55 |
| w27 | 32 | 0.164449 | 34.272 |
| w28 | 11 | 0.077852 | 5.513 |
| w29 | 39 | 0.093523 | 11.915 |
| w30 | 19 | 0.017752 | -20.83 |
| w31 | 37 | 0.103581 | -19.162 |
| w32 | 20 | 0.021586 | 64.739 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 27 | 0.077609 | -1.893 |
| w28 | 11 | -0.043786 | -8.647 |
| w29 | 37 | 0.186465 | 25.617 |
| w30 | 34 | 0.006313 | -36.105 |
| w31 | 28 | 0.110698 | -20.286 |
| w32 | 33 | 0.121641 | 31.889 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 18 | 0.023549 | 26.781 |
| w23 | 36 | -0.136053 | -45.62 |
| w24 | 28 | -0.013167 | 56.85 |
| w25 | 7 | 0.038925 | 39.698 |
| w26 | 15 | -0.108196 | -30.171 |
| w27 | 31 | 0.152998 | 11.517 |
| w28 | 13 | 0.048367 | -9.662 |
| w29 | 38 | 0.037305 | -26.475 |
| w30 | 21 | -0.010863 | -23.322 |
| w31 | 19 | -0.01954 | -15.608 |
| w32 | 24 | 0.161724 | 6.105 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 45 | -0.028277 | -32.899 |
| w24 | 22 | 0.122757 | 93.355 |
| w25 | 10 | 0.149425 | 49.84 |
| w26 | 17 | -0.03117 | -18.743 |
| w27 | 27 | 0.088861 | 24.37 |
| w28 | 13 | -0.088087 | -9.986 |
| w29 | 33 | 0.061607 | -3.475 |
| w30 | 27 | 0.015854 | -37.512 |
| w31 | 31 | 0.034354 | -20.43 |
| w32 | 35 | 0.127848 | -4.539 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 19 | -0.079413 | -5.563 |
| w21 | 23 | 0.350629 | 107.645 |
| w22 | 30 | -0.074454 | 27.617 |
| w23 | 43 | -0.16844 | -35.745 |
| w24 | 29 | 0.004869 | 34.323 |
| w25 | 8 | 0.159886 | 88.127 |
| w26 | 4 | -0.10729 | -12.781 |
| w27 | 16 | 0.005848 | 54.111 |
| w28 | 2 | -0.01554 | -7.998 |
| w29 | 24 | 0.214617 | 39.526 |
| w30 | 32 | 0.034071 | -26.569 |
| w31 | 27 | 0.108789 | -13.143 |
| w32 | 45 | 0.174301 | -8.552 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 26 | 0.0496 | -31.739 |
| w31 | 24 | 0.062595 | 12.472 |
| w32 | 42 | 0.254461 | 18.68 |

