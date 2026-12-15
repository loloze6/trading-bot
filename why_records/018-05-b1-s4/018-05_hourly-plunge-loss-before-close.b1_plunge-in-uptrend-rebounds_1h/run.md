# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV, AAVE, INJ, LDO, ONDO as CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 57 | -0.023614 | 6.837 |
| w17 | 52 | 0.032407 | 9.851 |
| w18 | 74 | -0.005645 | -2.244 |
| w19 | 32 | 0.013227 | -28.788 |
| w20 | 34 | 0.005356 | 11.925 |
| w21 | 15 | 0.034018 | -27.987 |
| w22 | 57 | -0.003693 | 12.944 |
| w23 | 21 | -0.012526 | -21.072 |
| w24 | 66 | 0.036344 | 24.569 |
| w25 | 38 | 0.042439 | 26.804 |
| w26 | 28 | 0.019215 | -7.985 |
| w27 | 52 | 0.021632 | 128.974 |
| w28 | 32 | 0.025897 | 3.876 |
| w29 | 58 | 0.012139 | 7.599 |
| w30 | 2 | -0.001298 | -0.834 |
| w31 | 26 | 0.010926 | -7.968 |
| w32 | 51 | 6.4e-05 | 15.836 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 50 | 0.003084 | 5.211 |
| w18 | 35 | 0.004366 | -14.58 |
| w19 | 46 | 0.010228 | -24.494 |
| w20 | 37 | -0.006169 | -14.497 |
| w21 | 25 | 0.001068 | -18.698 |
| w22 | 64 | 0.031731 | 35.935 |
| w23 | 28 | -0.027245 | -12.173 |
| w24 | 72 | 0.016568 | 22.062 |
| w25 | 47 | 0.042155 | 20.456 |
| w26 | 53 | -0.016617 | -6.8 |
| w27 | 85 | 0.024607 | 64.083 |
| w28 | 11 | -0.007627 | -2.416 |
| w29 | 74 | 0.036483 | 5.863 |
| w30 | 27 | -0.017372 | -16.882 |
| w31 | 19 | -0.020283 | -21.87 |
| w32 | 43 | 0.006597 | -6.322 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.017691 | -10.228 |
| w20 | 24 | 0.015266 | 8.853 |
| w21 | 40 | 0.029217 | 0.415 |
| w22 | 62 | 0.017012 | 30.365 |
| w23 | 43 | 0.025046 | -19.473 |
| w24 | 80 | 0.052269 | 163.389 |
| w25 | 44 | 0.04918 | 2.383 |
| w26 | 36 | 0.030862 | -28.434 |
| w27 | 65 | 0.002607 | 20.553 |
| w28 | 11 | 0.039175 | -3.224 |
| w29 | 71 | 0.024867 | 24.877 |
| w30 | 9 | 0.013851 | -3.599 |
| w31 | 22 | -0.01192 | -9.352 |
| w32 | 54 | 0.000156 | 21.095 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.016989 | -20.05 |
| w22 | 73 | 0.01898 | 71.691 |
| w23 | 32 | -0.001772 | -8.177 |
| w24 | 53 | 0.036837 | 39.024 |
| w25 | 41 | 0.053185 | -7.468 |
| w26 | 32 | 0.00846 | 10.84 |
| w27 | 57 | -0.014206 | -4.689 |
| w28 | 27 | 0.01271 | 6.689 |
| w29 | 69 | 0.025697 | -15.083 |
| w30 | 9 | 0.017357 | -13.064 |
| w31 | 40 | 0.00187 | 3.011 |
| w32 | 42 | -0.007029 | -7.138 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 66 | 0.025589 | 30.792 |
| w28 | 23 | 0.009367 | 4.448 |
| w29 | 54 | 0.04789 | 5.654 |
| w30 | 25 | 0.002495 | -26.04 |
| w31 | 40 | 0.00554 | 3.417 |
| w32 | 59 | 0.024606 | 7.169 |

