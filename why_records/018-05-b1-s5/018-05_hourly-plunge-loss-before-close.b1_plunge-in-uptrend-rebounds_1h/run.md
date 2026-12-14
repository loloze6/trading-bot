# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL, GRT, TAO, DOGE, PEPE as FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 29 | 0.012737 | 18.375 |
| w18 | 30 | -0.025645 | -10.181 |
| w19 | 23 | 0.005478 | -13.024 |
| w20 | 36 | -0.030234 | -8.696 |
| w21 | 8 | -0.027179 | -24.087 |
| w22 | 71 | -0.005314 | 15.799 |
| w23 | 25 | 0.02252 | -4.149 |
| w24 | 71 | 0.001291 | 90.321 |
| w25 | 39 | 0.048671 | 22.327 |
| w26 | 33 | -0.017474 | -10.769 |
| w27 | 62 | -0.004917 | 16.009 |
| w28 | 13 | 0.049515 | -8.039 |
| w29 | 53 | 0.008955 | 4.097 |
| w30 | 28 | 0.028098 | -25.487 |
| w31 | 44 | 0.00334 | -14.133 |
| w32 | 37 | 0.011641 | -11.252 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 39 | 0.036302 | 25.919 |
| w18 | 44 | 6.8e-05 | -3.554 |
| w19 | 22 | 0.004658 | -9.06 |
| w20 | 35 | -0.012834 | -13.163 |
| w21 | 10 | 0.004661 | -7.33 |
| w22 | 64 | 0.027037 | 13.587 |
| w23 | 32 | 0.022386 | -14.079 |
| w24 | 63 | 0.055673 | 115.989 |
| w25 | 42 | 0.031716 | 41.052 |
| w26 | 27 | -0.007887 | -1.094 |
| w27 | 72 | -0.000413 | 27.207 |
| w28 | 13 | 0.038016 | -5.173 |
| w29 | 63 | 0.017005 | 1.118 |
| w30 | 17 | -0.007876 | -14.979 |
| w31 | 27 | 0.007292 | -9.967 |
| w32 | 24 | 0.000872 | -20.096 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 20 | 0.060196 | -5.728 |
| w29 | 44 | 0.028739 | -5.877 |
| w30 | 45 | 0.02577 | 6.255 |
| w31 | 49 | -0.014358 | -18.155 |
| w32 | 20 | 0.0083 | -5.145 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 47 | -0.012395 | -9.077 |
| w15 | 39 | 0.012117 | 36.079 |
| w16 | 51 | 0.03264 | 335.313 |
| w17 | 40 | 0.052482 | 14.502 |
| w18 | 27 | -0.005021 | -2.549 |
| w19 | 35 | 0.003751 | -6.943 |
| w20 | 33 | 0.013581 | -14.882 |
| w21 | 26 | 0.039919 | 21.798 |
| w22 | 55 | 0.02687 | 4.189 |
| w23 | 37 | 0.013653 | 5.634 |
| w24 | 49 | 0.041196 | 39.608 |
| w25 | 47 | 0.036508 | 74.076 |
| w26 | 35 | -0.013076 | -9.797 |
| w27 | 73 | 0.007945 | 58.048 |
| w28 | 18 | 0.053567 | -4.056 |
| w29 | 59 | 0.027671 | 11.317 |
| w30 | 28 | -0.017518 | -24.835 |
| w31 | 48 | -0.013286 | -10.677 |
| w32 | 23 | 0.001577 | -22.124 |

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 36 | 0.05112 | 9.691 |
| w25 | 32 | 0.080302 | 209.38 |
| w26 | 43 | -0.00493 | 0.435 |
| w27 | 61 | 0.006594 | 38.896 |
| w28 | 31 | 0.023629 | -3.739 |
| w29 | 57 | 0.023866 | 27.352 |
| w30 | 19 | -0.006794 | -14.753 |
| w31 | 61 | 0.011197 | -3.384 |
| w32 | 38 | 0.013379 | -25.875 |

