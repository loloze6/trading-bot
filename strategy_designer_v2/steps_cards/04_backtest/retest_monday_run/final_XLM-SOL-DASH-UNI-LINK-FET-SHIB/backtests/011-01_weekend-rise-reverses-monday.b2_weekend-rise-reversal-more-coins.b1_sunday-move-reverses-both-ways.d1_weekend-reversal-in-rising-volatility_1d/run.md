# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 8 | -0.115697 | -6.267 |
| w9 | 9 | 0.099705 | 10.881 |
| w10 | 9 | 0.123908 | 3.1 |
| w11 | 8 | 0.013158 | 4.527 |
| w12 | 3 | -0.049304 | -4.201 |
| w13 | 18 | 0.177947 | 18.12 |
| w14 | 5 | 0.023948 | 5.333 |
| w15 | 12 | 0.172672 | 62.001 |
| w16 | 8 | -0.06239 | -1.928 |
| w17 | 9 | 0.200053 | 4.486 |
| w18 | 6 | -0.14225 | 6.966 |
| w19 | 8 | -0.176516 | -8.515 |
| w20 | 4 | -0.025073 | -8.499 |
| w21 | 8 | 0.100244 | 15.782 |
| w22 | 13 | 0.098259 | -6.74 |
| w23 | 7 | 0.01731 | -10.458 |
| w24 | 10 | -0.152518 | -4.015 |
| w25 | 12 | 0.246223 | 8.543 |
| w26 | 12 | 0.078847 | 9.086 |
| w27 | 9 | 0.106796 | -32.718 |
| w28 | 4 | 0.216088 | 12.364 |
| w29 | 6 | 0.085645 | 1.582 |
| w30 | 6 | -0.089847 | 2.259 |
| w31 | 10 | 0.022136 | -3.907 |
| w32 | 7 | 0.061029 | 10.672 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | 0.083508 | 11.176 |
| w20 | 7 | 0.067511 | -1.953 |
| w21 | 8 | 0.001595 | -19.386 |
| w22 | 7 | 0.14932 | 4.521 |
| w23 | 7 | 0.055297 | 5.726 |
| w24 | 12 | 0.070531 | 0.397 |
| w25 | 9 | 0.109092 | 20.263 |
| w26 | 13 | 0.115687 | 7.801 |
| w27 | 5 | -0.127949 | -3.403 |
| w28 | 10 | 0.134661 | 5.831 |
| w29 | 12 | 0.164849 | 12.726 |
| w30 | 5 | -0.151861 | -3.76 |
| w31 | 7 | 0.106994 | 2.395 |
| w32 | 10 | -0.104121 | -2.967 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 8 | 0.179138 | 10.955 |
| w7 | 7 | 0.066136 | -2.853 |
| w8 | 6 | 0.309692 | 10.357 |
| w9 | 11 | 0.036961 | 8.095 |
| w10 | 8 | 0.022493 | -12.011 |
| w11 | 8 | 0.016327 | 0.364 |
| w12 | 12 | 0.108705 | -0.941 |
| w13 | 16 | 0.043425 | -18.835 |
| w14 | 5 | 0.082344 | 3.218 |
| w15 | 14 | 0.028993 | 19.501 |
| w16 | 10 | 0.150874 | 12.359 |
| w17 | 14 | 0.173048 | 13.78 |
| w18 | 10 | 0.039414 | 9.341 |
| w19 | 11 | 0.067191 | 3.098 |
| w20 | 4 | 0.058801 | -1.718 |
| w21 | 12 | 0.036963 | 7.323 |
| w22 | 14 | -0.03512 | -7.991 |
| w23 | 6 | 0.05376 | 6.148 |
| w24 | 13 | -0.042038 | 2.367 |
| w25 | 13 | 0.21564 | 10.037 |
| w26 | 8 | 0.140528 | 12.604 |
| w27 | 13 | -0.108747 | -19.253 |
| w28 | 3 | -0.086544 | -2.821 |
| w29 | 9 | -0.15679 | -1.473 |
| w30 | 10 | -0.112727 | -2.324 |
| w31 | 7 | 0.043649 | 0.839 |
| w32 | 5 | 0.007305 | 8.303 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.319911 | 21.303 |
| w18 | 12 | 0.044573 | -6.695 |
| w19 | 6 | -0.108245 | -2.779 |
| w20 | 9 | -0.007721 | -10.321 |
| w21 | 7 | -0.077126 | -16.321 |
| w22 | 11 | 0.059191 | 20.181 |
| w23 | 9 | 0.114641 | 5.643 |
| w24 | 10 | -0.126663 | 1.825 |
| w25 | 3 | -0.091383 | -3.966 |
| w26 | 11 | 0.087955 | 8.629 |
| w27 | 18 | 0.112335 | 1.124 |
| w28 | 12 | -0.039302 | -10.054 |
| w29 | 9 | 0.011404 | 3.975 |
| w30 | 7 | -0.042513 | 1.406 |
| w31 | 12 | 0.068703 | 0.831 |
| w32 | 12 | 0.013947 | -6.549 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | 0.060593 | -8.048 |
| w15 | 11 | -0.024934 | 6.627 |
| w16 | 8 | -0.027135 | -6.001 |
| w17 | 8 | 0.270329 | 22.889 |
| w18 | 11 | 0.048019 | 14.882 |
| w19 | 3 | -0.109952 | -1.015 |
| w20 | 9 | -0.094312 | -4.081 |
| w21 | 14 | 0.148872 | 2.466 |
| w22 | 8 | 0.070482 | 8.993 |
| w23 | 10 | 0.164624 | 9.134 |
| w24 | 11 | -0.000772 | 2.302 |
| w25 | 17 | 0.023134 | 4.936 |
| w26 | 13 | 0.087345 | 3.566 |
| w27 | 9 | 0.174748 | 17.061 |
| w28 | 4 | 0.136067 | 8.928 |
| w29 | 10 | -0.056753 | 7.032 |
| w30 | 10 | -0.153176 | -1.942 |
| w31 | 7 | 0.084409 | -1.04 |
| w32 | 14 | 0.047336 | 5.812 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.040771 | -2.622 |
| w23 | 7 | 0.063392 | 4.404 |
| w24 | 14 | -0.017836 | 11.341 |
| w25 | 6 | 0.041543 | 1.508 |
| w26 | 6 | 0.197846 | 14.529 |
| w27 | 10 | 0.165385 | 6.166 |
| w28 | 13 | 0.080203 | 1.836 |
| w29 | 1 | -0.031094 | 2.312 |
| w30 | 9 | 0.021868 | 16.772 |
| w31 | 8 | 0.054104 | -2.092 |
| w32 | 9 | 0.016166 | -2.01 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.096258 | 3.451 |
| w21 | 9 | 0.047936 | -4.222 |
| w22 | 8 | 0.092197 | 9.018 |
| w23 | 12 | -0.069929 | -1.162 |
| w24 | 15 | 0.020001 | -7.882 |
| w25 | 3 | 0.12605 | 5.09 |
| w26 | 5 | 0.010534 | 0.697 |
| w27 | 9 | -0.075359 | -3.095 |
| w28 | 10 | 0.115172 | 0.884 |
| w29 | 10 | -0.028207 | 4.491 |
| w30 | 7 | -0.087063 | 0.895 |
| w31 | 16 | -0.028511 | -4.342 |
| w32 | 16 | 0.138745 | 13.896 |

