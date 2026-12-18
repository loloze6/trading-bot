# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 60 | 0.014958 | -7.185 |
| w22 | 57 | 0.006078 | -1.088 |
| w23 | 43 | 0.000381 | -10.327 |
| w24 | 65 | -0.007499 | -14.001 |
| w25 | 54 | 0.011784 | -8.276 |
| w26 | 63 | 0.009331 | -5.461 |
| w27 | 54 | 0.038324 | 20.894 |
| w28 | 53 | 0.044924 | 21.936 |
| w29 | 64 | 0.002665 | 6.226 |
| w30 | 58 | -0.020174 | -3.904 |
| w31 | 54 | 0.012595 | -8.312 |
| w32 | 57 | -0.001426 | -1.99 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 54 | 0.011682 | 7.592 |
| w21 | 56 | 0.016702 | -16.087 |
| w22 | 66 | -0.020991 | -4.48 |
| w23 | 54 | 0.03151 | -7.643 |
| w24 | 61 | -0.00228 | 11.315 |
| w25 | 59 | 0.02055 | -7.315 |
| w26 | 61 | -0.02777 | -9.051 |
| w27 | 61 | 0.001465 | 0.787 |
| w28 | 54 | 0.049706 | 22.254 |
| w29 | 57 | -0.0044 | -3.182 |
| w30 | 58 | 0.022278 | -0.57 |
| w31 | 56 | 0.021854 | 9.755 |
| w32 | 59 | -0.013382 | 2.845 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 52 | 0.01033 | -5.775 |
| w22 | 56 | 0.002439 | -9.855 |
| w23 | 56 | 0.003557 | -16.421 |
| w24 | 61 | 0.016518 | -21.697 |
| w25 | 57 | 0.023588 | 4.935 |
| w26 | 43 | 0.001885 | -12.689 |
| w27 | 52 | -0.000499 | -8.345 |
| w28 | 48 | 0.028561 | 22.531 |
| w29 | 60 | -0.019721 | -3.272 |
| w30 | 58 | -0.025885 | -5.27 |
| w31 | 65 | -0.008256 | -30.969 |
| w32 | 57 | 0.041951 | -8.456 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 57 | 0.001583 | -5.721 |
| w17 | 64 | -0.006448 | 22.303 |
| w18 | 61 | 0.008944 | 62.41 |
| w19 | 66 | 0.010894 | 14.926 |
| w20 | 64 | -0.032082 | -8.305 |
| w21 | 57 | 0.010291 | -4.677 |
| w22 | 61 | -0.036851 | 8.754 |
| w23 | 58 | 0.01343 | -12.986 |
| w24 | 65 | 0.006357 | -4.26 |
| w25 | 61 | 0.060959 | 12.137 |
| w26 | 54 | 0.011348 | 0.295 |
| w27 | 58 | 0.009706 | -19.539 |
| w28 | 55 | 0.03501 | 30.798 |
| w29 | 63 | 0.008936 | 0.218 |
| w30 | 55 | 0.012731 | 11.723 |
| w31 | 56 | 0.025249 | -19.541 |
| w32 | 58 | 0.016359 | 0.111 |

