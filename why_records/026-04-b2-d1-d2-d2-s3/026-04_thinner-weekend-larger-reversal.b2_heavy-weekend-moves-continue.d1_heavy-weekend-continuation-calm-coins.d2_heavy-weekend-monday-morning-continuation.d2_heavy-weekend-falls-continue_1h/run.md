# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX, NEAR, SUI, ZEC, XMR as AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.037083 | 9.624 |
| w21 | 2 | -0.007547 | -0.353 |
| w22 | 0 | -0.026458 | 0.0 |
| w23 | 1 | 0.011223 | 0.978 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.022547 | -0.413 |
| w26 | 1 | 0.001452 | 2.175 |
| w27 | 2 | -0.012954 | -1.636 |
| w28 | 3 | 0.059743 | 0.602 |
| w29 | 2 | -0.003646 | -0.925 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.010941 | 0.26 |
| w32 | 3 | 0.012425 | 0.027 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.004456 | -0.079 |
| w24 | 0 | 0.000771 | 0.0 |
| w25 | 2 | 0.041911 | 0.206 |
| w26 | 1 | 0.066028 | 11.505 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.08968 | -0.012 |
| w29 | 2 | -0.009933 | -0.608 |
| w30 | 0 | -0.021505 | 0.0 |
| w31 | 2 | -0.046567 | -0.748 |
| w32 | 2 | 0.008001 | 0.522 |

- SUIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.017263 | -2.721 |
| w26 | 3 | 0.041568 | 10.6 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.042758 | -2.837 |
| w29 | 2 | -0.010193 | -1.483 |
| w30 | 2 | 0.000262 | 0.726 |
| w31 | 6 | -0.041452 | -3.811 |
| w32 | 2 | -0.002266 | 0.926 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 4 | 0.013361 | -0.114 |
| w6 | 5 | -0.002625 | 4.128 |
| w7 | 2 | -0.003965 | -0.405 |
| w8 | 2 | -0.003097 | -0.092 |
| w9 | 4 | -0.009046 | -0.844 |
| w10 | 3 | -0.0037 | 2.798 |
| w11 | 4 | 0.011298 | -1.326 |
| w12 | 2 | 2.4e-05 | 0.345 |
| w13 | 1 | 0.030758 | 1.862 |
| w14 | 2 | -0.02452 | 0.374 |
| w15 | 2 | -0.00385 | 0.329 |
| w16 | 3 | 0.022192 | 1.925 |
| w17 | 2 | 0.007025 | -0.194 |
| w18 | 2 | 0.058493 | 1.695 |
| w19 | 1 | 0.040695 | 0.389 |
| w20 | 2 | 0.045528 | 9.909 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.018349 | 0.22 |
| w23 | 5 | -0.006536 | 0.777 |
| w24 | 7 | 0.014225 | 0.176 |
| w25 | 5 | 0.050592 | 1.615 |
| w26 | 7 | 0.02101 | 1.842 |
| w27 | 2 | -5.5e-05 | -0.19 |
| w28 | 9 | 0.023182 | 10.359 |
| w29 | 2 | -0.005357 | -0.093 |
| w30 | 2 | -0.049597 | -0.228 |
| w31 | 4 | -0.050515 | 0.256 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | 0.032212 | 0.048 |
| w6 | 1 | 0.019171 | 0.046 |
| w7 | 2 | -0.024405 | -0.111 |
| w8 | 2 | 0.01846 | 0.338 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.03302 | -1.251 |
| w11 | 2 | -0.055358 | -0.331 |
| w12 | 0 | -0.000713 | 0.0 |
| w13 | 4 | -0.001575 | 0.453 |
| w14 | 4 | -0.011284 | 0.821 |
| w15 | 2 | -0.045014 | -0.664 |
| w16 | 0 | -0.0106 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.068685 | 2.595 |
| w19 | 1 | 0.02755 | 5.014 |
| w20 | 1 | 0.041881 | 7.995 |
| w21 | 4 | -0.014851 | -3.627 |
| w22 | 2 | -0.011393 | 0.126 |
| w23 | 2 | -0.002054 | -1.565 |
| w24 | 5 | -0.013705 | 0.11 |
| w25 | 4 | 0.004415 | 1.374 |
| w26 | 2 | -0.003202 | -0.397 |
| w27 | 2 | 0.001538 | -0.31 |
| w28 | 1 | 0.052539 | 4.089 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.061057 | -0.214 |
| w32 | 2 | 0.012711 | -0.851 |

