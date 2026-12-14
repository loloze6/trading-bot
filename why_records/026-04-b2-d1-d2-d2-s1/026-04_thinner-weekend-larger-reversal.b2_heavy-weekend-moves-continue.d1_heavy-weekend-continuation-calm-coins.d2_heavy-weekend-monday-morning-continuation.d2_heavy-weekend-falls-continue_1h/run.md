# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.025452 | -1.547 |
| w2 | 2 | 0.002754 | 0.054 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | 0.024254 | 0.0 |
| w5 | 2 | -0.023459 | -3.117 |
| w6 | 3 | -0.009025 | -4.46 |
| w7 | 0 | -0.01408 | 0.0 |
| w8 | 2 | 0.020831 | -0.458 |
| w9 | 2 | -0.035047 | 0.004 |
| w10 | 2 | -0.029281 | -1.592 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.010568 | 4.139 |
| w14 | 2 | -0.019501 | -1.085 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.018782 | -1.591 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.033751 | 1.817 |
| w19 | 0 | 0.031659 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.007416 | -0.138 |
| w26 | 1 | 0.113222 | 12.106 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.04643 | -5.027 |
| w29 | 2 | 0.003865 | -0.724 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.033523 | -1.991 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 4 | 0.004748 | 1.013 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.013669 | -0.209 |
| w6 | 1 | 0.019515 | 2.578 |
| w7 | 2 | -0.008631 | -0.841 |
| w8 | 4 | 0.031824 | -1.813 |
| w9 | 0 | -0.027296 | 0.0 |
| w10 | 2 | -0.023581 | -0.413 |
| w11 | 2 | 0.034562 | 1.444 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.008094 | 7.173 |
| w14 | 6 | -0.011295 | 0.081 |
| w15 | 2 | -0.008079 | -0.226 |
| w16 | 2 | -0.021527 | 0.124 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.043864 | 3.733 |
| w19 | 1 | 0.037478 | 1.139 |
| w20 | 5 | 0.061466 | 8.931 |
| w21 | 0 | 0.009522 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.002558 | 0.213 |
| w24 | 2 | 0.009151 | 1.459 |
| w25 | 2 | 0.026028 | -0.422 |
| w26 | 0 | -0.028642 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.058229 | 1.041 |
| w29 | 0 | -0.026209 | 0.0 |
| w30 | 4 | -0.009077 | 0.584 |
| w31 | 2 | -0.032497 | -1.384 |
| w32 | 4 | -0.002905 | -0.515 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | -0.007685 | -1.281 |
| w7 | 4 | -0.027175 | -0.268 |
| w8 | 6 | 0.017667 | -1.067 |
| w9 | 2 | -0.017885 | -0.079 |
| w10 | 2 | -0.022228 | -0.869 |
| w11 | 2 | 0.005683 | 0.43 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.019921 | -2.008 |
| w14 | 4 | -0.014791 | 0.049 |
| w15 | 2 | -0.002541 | -0.311 |
| w16 | 0 | 0.025372 | 0.0 |
| w17 | 1 | 0.009361 | 1.821 |
| w18 | 4 | 0.022278 | 3.641 |
| w19 | 0 | 0.024339 | 0.0 |
| w21 | 2 | -0.001348 | 0.994 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.004076 | 0.174 |
| w24 | 3 | 0.023436 | -0.398 |
| w25 | 2 | 0.022463 | -1.396 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.016764 | 0.0 |
| w28 | 1 | 0.111222 | 5.165 |
| w29 | 2 | 0.003017 | 0.761 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.02569 | -2.652 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.007723 | 0.944 |
| w8 | 2 | 0.02037 | -0.816 |
| w9 | 2 | -0.003329 | -2.151 |
| w10 | 2 | -0.037149 | -3.161 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.007284 | -0.028 |
| w13 | 4 | 0.011676 | 5.318 |
| w14 | 8 | -0.023874 | -1.343 |
| w15 | 0 | -0.006553 | 0.0 |
| w16 | 2 | -0.013396 | 0.18 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.057615 | 2.969 |
| w19 | 3 | 0.005502 | 5.529 |
| w20 | 4 | -0.02395 | 4.719 |
| w21 | 2 | -0.024336 | -1.306 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.022284 | 0.253 |
| w24 | 2 | 0.004816 | 0.211 |
| w25 | 4 | 0.01761 | -1.071 |
| w26 | 3 | 0.045108 | -2.069 |
| w27 | 1 | 0.003569 | 0.89 |
| w28 | 5 | 0.06723 | 7.04 |
| w29 | 4 | 0.009381 | -2.233 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.048299 | -7.95 |
| w32 | 1 | 0.004622 | 21.448 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 6 | -0.006244 | -0.238 |
| w3 | 7 | -0.002947 | 5.194 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.008597 | -1.372 |
| w6 | 1 | 0.019145 | 7.633 |
| w7 | 2 | -0.020977 | -0.356 |
| w8 | 6 | 0.029406 | -1.623 |
| w9 | 4 | -0.009985 | -0.164 |
| w10 | 2 | -0.055131 | -2.311 |
| w11 | 2 | 0.007311 | 0.188 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.012439 | 1.861 |
| w14 | 2 | -0.027082 | -0.261 |
| w15 | 2 | -0.023809 | 2.403 |
| w16 | 3 | -0.003973 | 0.289 |
| w17 | 2 | -0.028229 | -3.301 |
| w18 | 0 | 0.032795 | 0.0 |
| w19 | 2 | 0.014253 | -0.039 |
| w20 | 3 | 0.035903 | 19.384 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03478 | -0.665 |
| w26 | 1 | 0.162258 | 20.902 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.04128 | 10.507 |
| w29 | 2 | -0.01345 | -1.357 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.02879 | -0.772 |
| w32 | 0 | None | 0.0 |

