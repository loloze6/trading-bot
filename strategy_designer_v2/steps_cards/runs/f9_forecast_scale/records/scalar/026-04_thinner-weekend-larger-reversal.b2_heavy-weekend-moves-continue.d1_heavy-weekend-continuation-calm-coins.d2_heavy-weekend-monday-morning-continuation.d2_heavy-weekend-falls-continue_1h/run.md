# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.025452 | -1.408 |
| w2 | 2 | 0.002754 | 0.054 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | 0.024254 | 0.0 |
| w5 | 2 | -0.023459 | -3.117 |
| w6 | 3 | -0.009847 | -4.734 |
| w7 | 0 | -0.01408 | 0.0 |
| w8 | 2 | 0.020831 | -0.458 |
| w9 | 2 | -0.035047 | 0.004 |
| w10 | 2 | -0.029281 | -1.448 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.010568 | 4.139 |
| w14 | 2 | -0.019501 | -0.987 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.018782 | -1.591 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.033751 | 1.653 |
| w19 | 0 | 0.031659 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.007416 | -0.126 |
| w26 | 1 | 0.113222 | 11.013 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.04643 | -4.574 |
| w29 | 2 | 0.003865 | -0.658 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.033523 | -1.991 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 4 | 0.004748 | 0.922 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.013669 | -0.19 |
| w6 | 1 | 0.019515 | 2.346 |
| w7 | 2 | -0.008499 | -0.805 |
| w8 | 4 | 0.032019 | -1.728 |
| w9 | 0 | -0.027296 | 0.0 |
| w10 | 2 | -0.023581 | -0.376 |
| w11 | 2 | 0.034562 | 1.314 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.008094 | 7.173 |
| w14 | 6 | -0.011131 | 0.121 |
| w15 | 2 | -0.008079 | -0.205 |
| w16 | 2 | -0.021527 | 0.114 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.043864 | 3.733 |
| w19 | 1 | 0.037478 | 1.036 |
| w20 | 5 | 0.061878 | 8.915 |
| w21 | 0 | 0.009522 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.002558 | 0.213 |
| w24 | 2 | 0.009151 | 1.328 |
| w25 | 2 | 0.026028 | -0.384 |
| w26 | 0 | -0.028642 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.058229 | 0.951 |
| w29 | 0 | -0.026209 | 0.0 |
| w30 | 4 | -0.009077 | 0.532 |
| w31 | 2 | -0.032497 | -1.384 |
| w32 | 4 | -0.002905 | -0.469 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | -0.007685 | -1.166 |
| w7 | 4 | -0.027175 | -0.244 |
| w8 | 6 | 0.018946 | -0.941 |
| w9 | 2 | -0.017885 | -0.072 |
| w10 | 2 | -0.022228 | -0.79 |
| w11 | 2 | 0.005683 | 0.391 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.019691 | -2.261 |
| w14 | 4 | -0.015243 | 0.043 |
| w15 | 2 | -0.002541 | -0.283 |
| w16 | 0 | 0.025372 | 0.0 |
| w17 | 1 | 0.009361 | 1.657 |
| w18 | 4 | 0.024252 | 3.595 |
| w19 | 0 | 0.024339 | 0.0 |
| w21 | 2 | -0.001348 | 0.904 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.004076 | 0.158 |
| w24 | 3 | 0.023436 | -0.356 |
| w25 | 2 | 0.022463 | -1.396 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.016764 | 0.0 |
| w28 | 1 | 0.111222 | 5.165 |
| w29 | 2 | 0.003017 | 0.693 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.02569 | -2.652 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.007723 | 0.859 |
| w8 | 2 | 0.02038 | -0.816 |
| w9 | 2 | -0.003329 | -1.957 |
| w10 | 2 | -0.037149 | -2.877 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.007284 | -0.026 |
| w13 | 4 | 0.011465 | 5.266 |
| w14 | 8 | -0.024215 | -1.263 |
| w15 | 0 | -0.006553 | 0.0 |
| w16 | 2 | -0.013396 | 0.164 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.057187 | 2.867 |
| w19 | 3 | 0.005502 | 5.026 |
| w20 | 4 | -0.02395 | 4.298 |
| w21 | 2 | -0.024336 | -1.188 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.022284 | 0.253 |
| w24 | 2 | 0.004816 | 0.192 |
| w25 | 4 | 0.01761 | -0.974 |
| w26 | 3 | 0.045108 | -1.883 |
| w27 | 1 | 0.003569 | 0.81 |
| w28 | 5 | 0.06723 | 7.04 |
| w29 | 4 | 0.009381 | -2.032 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.048299 | -7.95 |
| w32 | 1 | 0.004751 | 21.223 |

- ETHUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 6 | -0.006244 | -0.215 |
| w3 | 7 | -0.002837 | 4.808 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.00839 | -1.202 |
| w6 | 1 | 0.019138 | 7.633 |
| w7 | 2 | -0.020939 | -0.356 |
| w8 | 6 | 0.029974 | -1.593 |
| w9 | 4 | -0.009985 | -0.149 |
| w10 | 2 | -0.055131 | -2.103 |
| w11 | 2 | 0.007311 | 0.171 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.013454 | 1.664 |
| w14 | 2 | -0.027082 | -0.261 |
| w15 | 2 | -0.023809 | 2.187 |
| w16 | 3 | -0.003973 | 0.263 |
| w17 | 2 | -0.028229 | -3.004 |
| w18 | 0 | 0.032795 | 0.0 |
| w19 | 2 | 0.014253 | -0.036 |
| w20 | 3 | 0.037651 | 18.83 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03478 | -0.605 |
| w26 | 1 | 0.162258 | 20.902 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.04128 | 10.507 |
| w29 | 2 | -0.01345 | -1.357 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.02879 | -0.772 |
| w32 | 0 | None | 0.0 |

- w1 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 768 warm-up bars -- required_bars=1441, stable_bars=1441 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.030998 | -2.013 |
| w11 | 5 | 0.017412 | 0.102 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.011316 | 4.279 |
| w14 | 2 | -0.009635 | -0.236 |
| w15 | 6 | -0.037831 | -0.585 |
| w16 | 0 | 0.021699 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.046026 | 4.88 |
| w19 | 4 | -0.022526 | 0.601 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.011358 | -2.723 |
| w24 | 1 | 0.018528 | 1.839 |
| w25 | 2 | 0.025013 | -2.772 |
| w26 | 1 | 0.106321 | 14.179 |
| w27 | 2 | -0.005172 | -0.329 |
| w28 | 3 | 0.074499 | 2.79 |
| w29 | 0 | 0.003661 | 0.0 |
| w30 | 2 | -0.000663 | 1.456 |
| w31 | 2 | -0.034368 | -2.647 |
| w32 | 0 | 0.026592 | 0.0 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.011559 | 0.406 |
| w13 | 7 | 0.014572 | 5.783 |
| w14 | 4 | -0.001845 | 1.107 |
| w15 | 2 | -0.018011 | 1.004 |
| w16 | 2 | -0.023253 | 0.615 |
| w17 | 5 | 0.030764 | -2.182 |
| w18 | 1 | 0.050101 | 3.012 |
| w19 | 3 | 0.01244 | -0.211 |
| w20 | 4 | -0.018997 | 6.853 |
| w21 | 2 | -0.014785 | 0.293 |
| w22 | 2 | 0.014394 | 0.907 |
| w23 | 4 | -0.009328 | -3.575 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03332 | -2.134 |
| w26 | 5 | 0.068446 | 10.591 |
| w27 | 2 | 0.020491 | -0.437 |
| w28 | 7 | 0.063795 | -2.263 |
| w29 | 4 | -0.022875 | -2.178 |
| w30 | 4 | 0.00368 | 1.991 |
| w31 | 2 | -0.037451 | -2.216 |
| w32 | 6 | -0.029828 | -0.138 |

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.004851 | -0.799 |
| w15 | 6 | -0.016277 | -0.815 |
| w16 | 3 | 0.002058 | 0.356 |
| w17 | 3 | 0.027944 | -1.22 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.008995 | 0.812 |
| w20 | 1 | 0.036373 | 3.883 |
| w21 | 2 | -0.018062 | -1.021 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.006532 | -0.876 |
| w24 | 1 | None | -0.025 |
| w25 | 2 | 0.030388 | -1.706 |
| w26 | 1 | 0.094047 | 11.855 |
| w27 | 0 | 0.008112 | 0.0 |
| w28 | 3 | 0.089154 | -3.403 |
| w29 | 2 | -0.012448 | -0.67 |
| w30 | 6 | -0.021092 | 0.999 |
| w31 | 4 | -0.028536 | -2.799 |
| w32 | 1 | 0.021808 | 0.038 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.00851 | -1.362 |
| w17 | 0 | 0.018318 | 0.0 |
| w18 | 1 | 0.049046 | 3.714 |
| w19 | 1 | 0.030369 | 4.866 |
| w20 | 4 | 0.03571 | 11.816 |
| w21 | 3 | 0.011727 | 1.17 |
| w22 | 0 | 0.00135 | 0.0 |
| w23 | 4 | 0.016053 | -0.184 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.017617 | -2.818 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.005995 | 0.0 |
| w28 | 4 | 0.035975 | -5.38 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.000805 | -0.006 |
| w31 | 4 | -0.011104 | -0.043 |
| w32 | 0 | None | 0.0 |


# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE as DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | -0.008174 | 0.723 |
| w17 | 1 | 0.034458 | 1.44 |
| w18 | 1 | 0.06345 | 4.669 |
| w19 | 1 | 0.04466 | 2.573 |
| w20 | 3 | 0.026403 | 7.768 |
| w21 | 4 | 0.010208 | 0.052 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.000779 | -0.485 |
| w24 | 2 | 0.002472 | 2.807 |
| w25 | 2 | 0.03063 | -2.319 |
| w26 | 2 | -0.00059 | 0.043 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.088177 | 1.419 |
| w29 | 2 | 0.004023 | -1.565 |
| w30 | 0 | -0.003773 | 0.0 |
| w31 | 2 | -0.035762 | -1.354 |
| w32 | 8 | -0.021219 | 0.278 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.037083 | 9.624 |
| w21 | 2 | -0.007547 | -0.321 |
| w22 | 0 | -0.026458 | 0.0 |
| w23 | 1 | 0.011223 | 0.978 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.022547 | -0.413 |
| w26 | 1 | 0.001452 | 2.175 |
| w27 | 2 | -0.012954 | -1.489 |
| w28 | 3 | 0.059743 | 0.602 |
| w29 | 2 | -0.003646 | -0.841 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.007945 | 0.162 |
| w32 | 3 | 0.012425 | 0.025 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.00437 | -0.079 |
| w24 | 0 | 0.000771 | 0.0 |
| w25 | 2 | 0.041911 | 0.187 |
| w26 | 1 | 0.066028 | 10.466 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.08968 | -0.012 |
| w29 | 2 | -0.009933 | -0.554 |
| w30 | 0 | -0.021505 | 0.0 |
| w31 | 2 | -0.046567 | -0.746 |
| w32 | 2 | 0.008001 | 0.475 |

- SUIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.017263 | -2.477 |
| w26 | 3 | 0.041568 | 9.646 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.042758 | -2.581 |
| w29 | 2 | -0.010193 | -1.349 |
| w30 | 2 | 0.000262 | 0.661 |
| w31 | 6 | -0.041136 | -3.799 |
| w32 | 2 | -0.002266 | 0.842 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 4 | 0.013361 | -0.104 |
| w6 | 5 | -0.002582 | 3.823 |
| w7 | 2 | -0.003965 | -0.369 |
| w8 | 2 | -0.003097 | -0.092 |
| w9 | 4 | -0.009046 | -0.768 |
| w10 | 3 | -0.002918 | 2.826 |
| w11 | 4 | 0.011298 | -1.205 |
| w12 | 2 | 2.4e-05 | 0.314 |
| w13 | 1 | 0.030758 | 1.862 |
| w14 | 2 | -0.02452 | 0.374 |
| w15 | 2 | -0.00385 | 0.299 |
| w16 | 3 | 0.022192 | 1.751 |
| w17 | 2 | 0.007025 | -0.176 |
| w18 | 2 | 0.058493 | 1.542 |
| w19 | 1 | 0.040695 | 0.354 |
| w20 | 2 | 0.045624 | 9.834 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.018349 | 0.2 |
| w23 | 5 | -0.005762 | 0.664 |
| w24 | 7 | 0.014225 | 0.162 |
| w25 | 5 | 0.04937 | 1.337 |
| w26 | 7 | 0.02101 | 1.678 |
| w27 | 2 | -5.5e-05 | -0.173 |
| w28 | 9 | 0.02522 | 9.607 |
| w29 | 2 | -0.005357 | -0.084 |
| w30 | 2 | -0.049597 | -0.207 |
| w31 | 4 | -0.050515 | 0.24 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | 0.032212 | 0.044 |
| w6 | 0 | 0.019171 | 0.0 |
| w7 | 2 | -0.024405 | -0.101 |
| w8 | 2 | 0.01846 | 0.338 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.03302 | -1.138 |
| w11 | 2 | -0.055358 | -0.301 |
| w12 | 0 | -0.000713 | 0.0 |
| w13 | 4 | -0.001519 | 0.502 |
| w14 | 4 | -0.011284 | 0.747 |
| w15 | 2 | -0.045014 | -0.604 |
| w16 | 0 | -0.0106 | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.068685 | 2.361 |
| w19 | 1 | 0.02755 | 4.562 |
| w20 | 1 | 0.041924 | 7.995 |
| w21 | 4 | -0.014523 | -3.51 |
| w22 | 2 | -0.011393 | 0.114 |
| w23 | 2 | -0.002054 | -1.424 |
| w24 | 5 | -0.013705 | 0.1 |
| w25 | 4 | 0.004415 | 1.251 |
| w26 | 2 | -0.003202 | -0.361 |
| w27 | 2 | 0.001538 | -0.31 |
| w28 | 1 | 0.052539 | 3.72 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.061057 | -0.193 |
| w32 | 2 | 0.012711 | -0.851 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 4 | -0.011926 | 1.334 |
| w17 | 4 | 0.005082 | -2.695 |
| w18 | 5 | -0.004722 | 1.61 |
| w19 | 3 | 0.024568 | 3.036 |
| w20 | 3 | 0.035238 | 12.199 |
| w21 | 12 | -0.010038 | -2.001 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.058918 | -1.815 |
| w24 | 1 | 0.009998 | 2.273 |
| w25 | 2 | 0.036141 | -0.585 |
| w26 | 1 | 0.057042 | 8.925 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.073601 | -1.643 |
| w29 | 2 | -0.00413 | 0.51 |
| w30 | 2 | 0.018634 | 0.142 |
| w31 | 5 | 0.002393 | -1.878 |
| w32 | 1 | 0.00626 | 0.101 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.052373 | 6.315 |
| w19 | 3 | 0.024531 | 3.804 |
| w20 | 1 | 0.055596 | 8.719 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.020876 | -2.445 |
| w24 | 2 | 0.008896 | 2.152 |
| w25 | 2 | 0.036075 | -0.905 |
| w26 | 1 | 0.098154 | 13.139 |
| w27 | 2 | -0.006352 | -0.459 |
| w28 | 3 | 0.068735 | -1.849 |
| w29 | 2 | -0.004213 | -0.423 |
| w30 | 2 | -0.002238 | 1.576 |
| w31 | 7 | -0.01917 | -2.512 |
| w32 | 0 | None | 0.0 |


# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.025987 | 7.413 |
| w20 | 7 | 0.032211 | 6.239 |
| w21 | 2 | None | -0.079 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.026241 | -2.131 |
| w24 | 2 | 0.006729 | 0.375 |
| w25 | 2 | 0.031464 | -1.066 |
| w26 | 1 | 0.046081 | 5.163 |
| w27 | 2 | 0.014208 | -0.268 |
| w28 | 6 | 0.04455 | -7.979 |
| w29 | 0 | 0.006065 | 0.0 |
| w30 | 2 | -0.019899 | -0.512 |
| w31 | 6 | -0.038312 | -2.954 |
| w32 | 2 | -0.017873 | -0.502 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.036194 | -0.285 |
| w22 | 5 | 0.014145 | 0.044 |
| w23 | 2 | -5.1e-05 | -0.01 |
| w24 | 0 | -0.035894 | 0.0 |
| w25 | 2 | 0.031503 | 0.743 |
| w26 | 3 | 0.05884 | 13.211 |
| w27 | 2 | 0.014626 | -0.87 |
| w28 | 3 | 0.063156 | -2.548 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.001678 | 2.405 |
| w31 | 4 | -0.037672 | -2.812 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 5 | 0.020018 | 2.779 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.012842 | 2.214 |
| w30 | 2 | -0.021351 | -0.284 |
| w31 | 3 | 0.051131 | 3.132 |
| w32 | 3 | 0.020023 | -0.454 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.052354 | 3.584 |
| w19 | 1 | 0.018606 | 3.785 |
| w20 | 3 | 0.002188 | 3.007 |
| w21 | 6 | -0.008725 | -1.616 |
| w22 | 1 | 0.000952 | 0.118 |
| w23 | 2 | 0.02104 | 0.292 |
| w24 | 4 | 0.017199 | 2.954 |
| w25 | 4 | 0.010879 | -1.174 |
| w26 | 1 | 0.090202 | 11.494 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.034152 | -3.28 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.006343 | -0.406 |
| w31 | 2 | -0.014636 | -2.852 |
| w32 | 5 | -0.00479 | -0.344 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.031517 | -1.779 |
| w18 | 4 | 0.057448 | 3.231 |
| w19 | 1 | 0.025889 | 2.144 |
| w20 | 3 | 0.050871 | 4.134 |
| w21 | 8 | -0.01552 | -0.616 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.006208 | -0.106 |
| w24 | 4 | 0.021695 | -5.197 |
| w25 | 2 | 0.025637 | -3.23 |
| w26 | 1 | 0.090884 | 12.053 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.061807 | -2.886 |
| w29 | 2 | -0.013162 | -0.892 |
| w30 | 2 | 0.015887 | -0.061 |
| w31 | 11 | -0.016823 | -3.195 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 6 | -0.007542 | -2.096 |
| w29 | 4 | 0.000459 | 0.596 |
| w30 | 2 | 0.007564 | -1.046 |
| w31 | 2 | -0.034008 | -2.248 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.014549 | 0.701 |
| w16 | 0 | 0.002415 | 0.0 |
| w17 | 2 | 0.01909 | 2.835 |
| w18 | 2 | 0.040471 | 4.21 |
| w19 | 2 | -0.019393 | 0.176 |
| w20 | 3 | 0.051901 | 9.349 |
| w21 | 2 | 0.007023 | 0.821 |
| w22 | 2 | -0.013296 | -0.04 |
| w23 | 1 | 0.003041 | 0.432 |
| w24 | 2 | 0.014899 | 1.685 |
| w25 | 2 | 0.022254 | -0.049 |
| w26 | 3 | 0.092987 | 7.464 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.09242 | -1.295 |
| w29 | 4 | 0.010652 | 0.837 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.023932 | -0.72 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.022858 | -0.667 |
| w26 | 1 | 0.055592 | 13.414 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.128957 | 1.475 |
| w29 | 1 | None | -0.042 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.032036 | -2.111 |
| w32 | 2 | -0.00227 | -0.13 |


