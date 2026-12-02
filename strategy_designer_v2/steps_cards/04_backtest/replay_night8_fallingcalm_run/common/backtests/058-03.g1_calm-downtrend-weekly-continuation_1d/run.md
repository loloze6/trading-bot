# Backtest of 058-03.g1_calm-downtrend-weekly-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night8_fallingcalm_run/plans/058-03.g1_calm-downtrend-weekly-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 58 | 0.079092 | 5.73 |
| w9 | 52 | 0.060202 | 22.185 |
| w10 | 14 | 0.121566 | 16.863 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.260266 | -38.842 |
| w13 | 20 | -0.00301 | -19.865 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 61 | -0.061129 | 28.584 |
| w20 | 9 | 0.086757 | 29.544 |
| w21 | 38 | -0.050122 | -23.793 |
| w22 | 7 | 0.227835 | 41.448 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.045993 | -16.443 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.192262 | -17.152 |
| w31 | 13 | 0.07171 | 9.16 |
| w32 | 26 | 0.021643 | -4.272 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.199286 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.080036 | 8.379 |
| w8 | 60 | 0.015004 | -0.253 |
| w9 | 59 | 0.060537 | -2.874 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 52 | -0.001337 | 3.43 |
| w13 | 17 | 0.065092 | 36.291 |
| w14 | 18 | 0.102819 | 25.647 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.002068 | -11.418 |
| w19 | 68 | 0.040024 | 43.198 |
| w20 | 8 | 0.021661 | 20.861 |
| w21 | 35 | -0.05462 | 8.286 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 38 | -0.038814 | -14.362 |
| w25 | 15 | -0.067447 | -1.149 |
| w26 | 13 | 0.158763 | 34.412 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.014213 | 4.923 |
| w30 | 0 | None | 0.0 |
| w31 | 50 | -0.123525 | -16.589 |
| w32 | 69 | 0.165605 | 28.76 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | -0.022916 | 9.976 |
| w14 | 11 | 0.064461 | 6.253 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 57 | 0.01622 | 29.953 |
| w21 | 0 | 0.127289 | 0.0 |
| w22 | 0 | 0.265839 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.006424 | -5.745 |
| w26 | 6 | 0.177342 | 34.986 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.020563 | 18.097 |
| w30 | 20 | -0.060877 | -0.557 |
| w31 | 3 | 0.332405 | 46.845 |
| w32 | 48 | 0.194848 | -9.596 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | 0.116647 | 11.564 |
| w15 | 15 | 0.028675 | -1.557 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 41 | -0.022805 | -21.43 |
| w19 | 71 | 0.077898 | -13.702 |
| w20 | 6 | 0.058699 | 16.146 |
| w21 | 11 | -0.030573 | -1.021 |
| w22 | 12 | 0.192028 | 26.906 |
| w23 | 11 | 0.09863 | 96.22 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.011169 | -5.128 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.236023 | 109.451 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 54 | -0.036702 | -9.407 |
| w9 | 22 | -0.066569 | -7.207 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 54 | 0.001438 | 21.064 |
| w13 | 11 | -0.020222 | 11.173 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 50 | -0.002845 | 1.833 |
| w20 | 23 | 0.077965 | 59.581 |
| w21 | 1 | -0.240943 | -7.223 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 31 | 0.063022 | 2.813 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.224519 | 9.083 |
| w32 | 55 | 0.115267 | 55.542 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.087066 | -14.757 |
| w19 | 60 | 0.084573 | 36.404 |
| w20 | 7 | -0.168899 | 6.832 |
| w21 | 64 | -0.05847 | -10.86 |
| w22 | 24 | 0.115604 | 17.032 |
| w23 | 21 | -0.038437 | -9.215 |
| w24 | 29 | 0.06085 | 46.018 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.039022 | -13.424 |
| w27 | 14 | -0.056033 | -4.542 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.095731 | 30.538 |
| w30 | 24 | -0.058047 | -0.348 |
| w31 | 23 | -0.097264 | -13.403 |
| w32 | 78 | 0.249485 | 85.329 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | 0.100703 | 11.925 |
| w20 | 51 | -0.036643 | 4.131 |
| w21 | 33 | 0.003463 | -6.468 |
| w22 | 10 | 0.096583 | 11.688 |
| w23 | 58 | -0.09031 | -2.96 |
| w24 | 45 | -0.002559 | -8.078 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.007595 | -28.57 |
| w27 | 19 | 0.028638 | -11.319 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.019928 | 7.97 |
| w30 | 1 | 0.500668 | 4.034 |
| w31 | 51 | 0.092454 | -5.814 |
| w32 | 50 | -0.063509 | -3.985 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 42 | 0.060395 | 11.498 |
| w22 | 28 | -0.123721 | -19.145 |
| w23 | 63 | -0.042156 | 2.724 |
| w24 | 46 | -0.042705 | -23.025 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.082694 | -3.094 |
| w27 | 39 | -0.00996 | -33.447 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.166349 | 40.851 |
| w30 | 44 | -0.095446 | -9.509 |
| w31 | 52 | 0.055686 | -3.04 |
| w32 | 21 | 0.106575 | -7.199 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.109727 | 5.497 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 32 | -0.006165 | -3.699 |
| w31 | 33 | -0.053578 | 12.486 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 61 | -0.021894 | -30.15 |
| w24 | 36 | 0.035722 | -2.73 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | 0.038763 | -8.854 |
| w27 | 42 | 0.089492 | -16.12 |
| w28 | 0 | None | 0.0 |
| w29 | 44 | 0.083391 | 25.436 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.365925 | -2.932 |
| w32 | 62 | 0.144102 | 2.303 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 42 | -0.061426 | -37.487 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.091415 | 20.562 |
| w30 | 0 | None | 0.0 |
| w31 | 58 | -0.157762 | 1.253 |
| w32 | 68 | 0.040069 | 6.697 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.127588 | -34.58 |
| w31 | 39 | 0.004871 | -1.308 |
| w32 | 3 | 0.070429 | -8.236 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 31 | -0.01131 | 11.56 |
| w32 | 68 | 0.112811 | -27.576 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 48 | 0.006798 | -18.617 |
| w13 | 7 | 0.249507 | 63.034 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | 0.059316 | 3.46 |
| w19 | 7 | -0.056303 | 10.097 |
| w20 | 8 | -0.05193 | -2.614 |
| w21 | 64 | -0.148403 | -20.687 |
| w22 | 67 | -0.090668 | -6.091 |
| w23 | 51 | 0.056882 | 1.85 |
| w24 | 31 | -0.024039 | 20.807 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.140975 | -7.734 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 42 | -0.064743 | 3.846 |
| w13 | 9 | 0.070638 | 13.197 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.088381 | 15.025 |
| w19 | 26 | -0.000841 | -0.61 |
| w20 | 0 | None | 0.0 |
| w21 | 39 | -0.139936 | -31.58 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.30634 | 29.006 |
| w24 | 20 | -0.126515 | -1.019 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 42 | 0.015359 | 1.591 |
| w24 | 44 | 0.02317 | 4.203 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.028549 | -4.81 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.099119 | 10.289 |
| w30 | 17 | -0.012928 | -3.869 |
| w31 | 74 | -0.077903 | -6.68 |
| w32 | 54 | 0.095461 | -10.674 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.005647 | -14.653 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 24 | -0.089287 | -22.557 |
| w31 | 37 | -0.00745 | -17.061 |
| w32 | 50 | 0.070294 | 27.457 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.062609 | 10.258 |
| w27 | 21 | -0.069663 | -39.221 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.033252 | 7.095 |
| w30 | 0 | None | 0.0 |
| w31 | 55 | -0.04936 | 8.778 |
| w32 | 6 | 0.061467 | 26.121 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.108016 | 29.974 |
| w30 | 0 | None | 0.0 |
| w31 | 62 | -0.047023 | 1.713 |
| w32 | 44 | 0.176451 | 17.596 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 43 | -0.024888 | -16.391 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.00519 | -18.878 |
| w27 | 40 | -0.046639 | -42.233 |
| w28 | 0 | None | 0.0 |
| w29 | 61 | -0.141643 | -17.641 |
| w30 | 22 | 0.017471 | 2.136 |
| w31 | 8 | -0.078243 | 0.629 |
| w32 | 34 | -0.040107 | -29.359 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 30 | 0.036431 | 20.316 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.070736 | 5.476 |
| w27 | 37 | 0.061261 | -23.809 |
| w28 | 4 | -0.156187 | -7.897 |
| w29 | 33 | -0.047992 | -14.081 |
| w30 | 50 | -0.182888 | 1.293 |
| w31 | 55 | -0.134785 | -10.501 |
| w32 | 76 | 0.216444 | -4.341 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | 0.138547 | 102.751 |
| w22 | 6 | -0.047123 | -3.078 |
| w23 | 37 | -0.053218 | -8.311 |
| w24 | 27 | 0.104008 | 22.123 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.060781 | 31.154 |
| w30 | 21 | -0.121564 | -3.015 |
| w31 | 58 | -0.109022 | -10.103 |
| w32 | 63 | 0.145444 | 56.4 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | -0.026268 | 2.486 |
| w32 | 70 | 0.180007 | 43.522 |

