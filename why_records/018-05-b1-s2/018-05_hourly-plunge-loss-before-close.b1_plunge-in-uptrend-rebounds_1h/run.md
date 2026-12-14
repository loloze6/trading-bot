# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA, ATOM, ALGO, TRX, DOT as ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 69 | 0.013325 | 22.165 |
| w11 | 36 | -0.038844 | 5.761 |
| w12 | 32 | 0.012545 | -26.744 |
| w13 | 56 | -0.015292 | 32.834 |
| w14 | 104 | 0.053133 | 67.259 |
| w15 | 65 | 0.016609 | 21.721 |
| w16 | 75 | 0.058626 | 84.171 |
| w17 | 61 | 0.034906 | 113.969 |
| w18 | 17 | 0.012102 | -13.389 |
| w19 | 41 | 0.018578 | -17.823 |
| w20 | 26 | 0.008018 | -18.236 |
| w21 | 9 | -0.043871 | -3.568 |
| w22 | 70 | 0.018466 | 56.835 |
| w23 | 20 | 0.035971 | -4.325 |
| w24 | 55 | 0.057907 | 69.368 |
| w25 | 45 | 0.026544 | -7.696 |
| w26 | 20 | -0.001938 | -10.994 |
| w27 | 71 | -0.003993 | 43.78 |
| w28 | 23 | 0.045879 | -6.452 |
| w29 | 76 | 0.037578 | 23.695 |
| w30 | 19 | 0.016475 | -11.694 |
| w31 | 22 | -0.009933 | -11.245 |
| w32 | 45 | 0.006601 | -27.027 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 57 | 0.013189 | -6.282 |
| w13 | 45 | 0.012884 | -13.907 |
| w14 | 85 | 0.069924 | 70.268 |
| w15 | 57 | -0.001348 | -15.438 |
| w16 | 80 | 0.018748 | 41.15 |
| w17 | 50 | 0.023149 | 25.01 |
| w18 | 65 | 0.00045 | 29.655 |
| w19 | 41 | -0.019247 | -20.639 |
| w20 | 42 | -0.002791 | 13.049 |
| w21 | 58 | 0.009562 | 10.291 |
| w22 | 48 | 0.023241 | 8.351 |
| w23 | 20 | 0.012762 | -5.158 |
| w24 | 67 | 0.036267 | 35.234 |
| w25 | 33 | 0.031377 | 13.816 |
| w26 | 20 | -0.012339 | 2.191 |
| w27 | 51 | -0.009056 | 37.597 |
| w28 | 25 | -0.005843 | -7.954 |
| w29 | 60 | 0.013808 | -1.917 |
| w30 | 16 | -0.007422 | -10.316 |
| w31 | 36 | 0.020629 | -15.316 |
| w32 | 28 | 0.009375 | -8.836 |

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 70 | 0.053596 | 63.555 |
| w15 | 31 | -0.02739 | -12.93 |
| w16 | 79 | 0.054198 | 47.133 |
| w17 | 37 | 0.012196 | 14.298 |
| w18 | 38 | 0.027994 | 34.186 |
| w19 | 15 | 0.000407 | -15.998 |
| w20 | 23 | 0.010439 | -11.647 |
| w21 | 32 | -0.000342 | -14.788 |
| w22 | 54 | -0.013398 | 3.768 |
| w23 | 20 | 0.008168 | -19.479 |
| w24 | 70 | 0.033867 | 81.15 |
| w25 | 45 | 0.02261 | 7.673 |
| w26 | 27 | -0.007642 | -4.347 |
| w27 | 62 | 0.01781 | 139.665 |
| w28 | 18 | 0.048573 | 1.442 |
| w29 | 55 | 0.034326 | 10.337 |
| w30 | 3 | -0.017563 | -2.743 |
| w31 | 53 | -0.00212 | -24.0 |
| w32 | 35 | 0.025302 | -46.46 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 55 | -0.02132 | 8.592 |
| w16 | 65 | 0.002144 | 53.26 |
| w17 | 40 | 0.040486 | 30.307 |
| w18 | 66 | -0.010723 | 11.347 |
| w19 | 30 | 0.02492 | -13.326 |
| w20 | 58 | 0.075873 | -18.486 |
| w21 | 50 | 0.008482 | -11.165 |
| w22 | 75 | 0.003845 | 22.532 |
| w23 | 59 | -0.040235 | -19.218 |
| w24 | 75 | -0.013515 | 37.143 |
| w25 | 58 | 0.011778 | -14.159 |
| w26 | 78 | -0.04375 | -1.895 |
| w27 | 94 | -0.008612 | 67.226 |
| w28 | 53 | 0.019886 | 11.611 |
| w29 | 81 | -0.006096 | 15.552 |
| w30 | 31 | 0.005376 | -15.526 |
| w31 | 88 | -0.02992 | 18.225 |
| w32 | 55 | -0.081254 | -18.94 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 77 | 0.054888 | 68.458 |
| w17 | 39 | 0.027891 | -4.717 |
| w18 | 41 | 0.006408 | 8.214 |
| w19 | 35 | -0.012098 | -16.273 |
| w20 | 27 | -0.00025 | -12.587 |
| w21 | 20 | -0.002412 | -6.725 |
| w22 | 71 | -0.002201 | 22.939 |
| w23 | 24 | 0.029791 | -2.125 |
| w24 | 48 | 0.03087 | 66.172 |
| w25 | 52 | 0.043947 | 31.638 |
| w26 | 26 | 0.004818 | -3.197 |
| w27 | 57 | -0.012524 | 40.848 |
| w28 | 9 | 0.03737 | -3.895 |
| w29 | 59 | 0.01523 | -3.013 |
| w30 | 44 | -0.000726 | -23.736 |
| w31 | 48 | 0.009321 | -15.086 |
| w32 | 16 | 0.007138 | -20.849 |

