# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA, ATOM, ALGO, TRX, DOT as ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.030998 | -2.212 |
| w11 | 5 | 0.017412 | 0.112 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.012569 | 4.563 |
| w14 | 2 | -0.009635 | -0.26 |
| w15 | 6 | -0.037831 | -0.644 |
| w16 | 0 | 0.021699 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.046026 | 4.88 |
| w19 | 4 | -0.02208 | 0.653 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.011358 | -2.992 |
| w24 | 1 | 0.018528 | 2.022 |
| w25 | 2 | 0.025013 | -2.772 |
| w26 | 1 | 0.106321 | 14.179 |
| w27 | 2 | -0.005172 | -0.361 |
| w28 | 3 | 0.074054 | 2.351 |
| w29 | 0 | 0.003661 | 0.0 |
| w30 | 2 | -0.000663 | 1.6 |
| w31 | 2 | -0.034368 | -2.647 |
| w32 | 0 | 0.026592 | 0.0 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.011559 | 0.446 |
| w13 | 7 | 0.013439 | 5.73 |
| w14 | 4 | -0.001845 | 1.213 |
| w15 | 2 | -0.018011 | 1.102 |
| w16 | 2 | -0.023283 | 0.659 |
| w17 | 5 | 0.030764 | -2.397 |
| w18 | 1 | 0.050101 | 3.012 |
| w19 | 3 | 0.01244 | -0.232 |
| w20 | 4 | -0.018997 | 7.533 |
| w21 | 2 | -0.014785 | 0.322 |
| w22 | 2 | 0.014394 | 0.996 |
| w23 | 4 | -0.010223 | -3.601 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03332 | -2.134 |
| w26 | 5 | 0.068446 | 11.638 |
| w27 | 2 | 0.020491 | -0.48 |
| w28 | 7 | 0.063716 | -2.261 |
| w29 | 4 | -0.022875 | -2.178 |
| w30 | 4 | 0.003984 | 1.957 |
| w31 | 2 | -0.037451 | -2.216 |
| w32 | 6 | -0.029828 | -0.153 |

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.004851 | -0.878 |
| w15 | 6 | -0.016277 | -0.896 |
| w16 | 3 | 0.002058 | 0.391 |
| w17 | 3 | 0.027944 | -1.341 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.008995 | 0.89 |
| w20 | 1 | 0.036373 | 3.883 |
| w21 | 2 | -0.018062 | -1.123 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.006532 | -0.963 |
| w24 | 1 | None | -0.027 |
| w25 | 2 | 0.030388 | -1.706 |
| w26 | 1 | 0.094047 | 12.433 |
| w27 | 0 | 0.008112 | 0.0 |
| w28 | 3 | 0.087775 | -4.105 |
| w29 | 2 | -0.012448 | -0.736 |
| w30 | 6 | -0.022112 | 0.9 |
| w31 | 4 | -0.028925 | -2.805 |
| w32 | 1 | 0.021808 | 0.042 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.00851 | -1.497 |
| w17 | 0 | 0.018318 | 0.0 |
| w18 | 1 | 0.049042 | 3.714 |
| w19 | 1 | 0.030369 | 5.349 |
| w20 | 4 | 0.035374 | 11.909 |
| w21 | 3 | 0.011727 | 1.286 |
| w22 | 0 | 0.00135 | 0.0 |
| w23 | 4 | 0.016053 | -0.203 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.017617 | -3.057 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.005995 | 0.0 |
| w28 | 4 | 0.03428 | -5.477 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.000805 | -0.007 |
| w31 | 4 | -0.011204 | -0.082 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | -0.008174 | 0.723 |
| w17 | 1 | 0.034458 | 1.583 |
| w18 | 1 | 0.06345 | 4.669 |
| w19 | 1 | 0.04466 | 2.829 |
| w20 | 3 | 0.025189 | 7.928 |
| w21 | 4 | 0.010208 | 0.057 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.00014 | -0.485 |
| w24 | 2 | 0.002472 | 3.086 |
| w25 | 2 | 0.03063 | -2.319 |
| w26 | 2 | -0.00059 | 0.048 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.088177 | 1.419 |
| w29 | 2 | 0.004023 | -1.565 |
| w30 | 0 | -0.003773 | 0.0 |
| w31 | 2 | -0.035762 | -1.354 |
| w32 | 8 | -0.021219 | 0.305 |

