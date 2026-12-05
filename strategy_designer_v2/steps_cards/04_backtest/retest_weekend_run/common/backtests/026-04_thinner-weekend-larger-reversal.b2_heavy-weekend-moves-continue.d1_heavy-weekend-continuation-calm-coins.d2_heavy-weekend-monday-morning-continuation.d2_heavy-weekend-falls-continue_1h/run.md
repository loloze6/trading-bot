# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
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

- ETHUSD: 31 of 32 windows run.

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

- w1 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 768 warm-up bars -- required_bars=1441, stable_bars=1441 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- ADAUSD: 21 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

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

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_ADAUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_ADAUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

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

- TRXUSD: 16 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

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

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_TRXUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_TRXUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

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

- AVAXUSD: 11 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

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

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_AVAXUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_AVAXUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- NEARUSD: 9 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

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

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_NEARUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_NEARUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- SUIUSD: 7 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.017263 | -2.721 |
| w26 | 3 | 0.041568 | 10.6 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.042758 | -2.837 |
| w29 | 2 | -0.010193 | -1.483 |
| w30 | 2 | 0.000262 | 0.726 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SUIUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SUIUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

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

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 4 | -0.011926 | 1.466 |
| w17 | 4 | 0.005082 | -2.96 |
| w18 | 5 | -0.004722 | 1.767 |
| w19 | 3 | 0.024568 | 3.336 |
| w20 | 3 | 0.035326 | 12.234 |
| w21 | 12 | -0.010038 | -2.198 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.058918 | -1.815 |
| w24 | 1 | 0.009998 | 2.498 |
| w25 | 2 | 0.036141 | -0.585 |
| w26 | 1 | 0.057042 | 9.811 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.073601 | -1.643 |
| w29 | 2 | -0.00413 | 0.56 |
| w30 | 2 | 0.018634 | 0.156 |
| w31 | 5 | 0.002364 | -1.878 |
| w32 | 1 | 0.00626 | 0.111 |

- AAVEUSD: 14 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.052202 | 6.368 |
| w19 | 3 | 0.024531 | 4.18 |
| w20 | 1 | 0.055596 | 8.719 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.021479 | -2.449 |
| w24 | 2 | 0.008896 | 2.152 |
| w25 | 2 | 0.036075 | -0.905 |
| w26 | 1 | 0.098154 | 13.139 |
| w27 | 2 | -0.006352 | -0.505 |
| w28 | 3 | 0.068559 | -2.367 |
| w29 | 2 | -0.004213 | -0.465 |
| w30 | 2 | -0.002238 | 1.733 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_AAVEUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_AAVEUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- INJUSD: 12 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.025987 | 7.413 |
| w20 | 9 | 0.029717 | 6.14 |
| w21 | 2 | None | -0.079 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.025965 | -2.158 |
| w24 | 2 | 0.006729 | 0.413 |
| w25 | 2 | 0.031464 | -1.066 |
| w26 | 1 | 0.046081 | 5.676 |
| w27 | 2 | 0.014261 | -0.274 |
| w28 | 6 | 0.044166 | -8.035 |
| w29 | 0 | 0.006065 | 0.0 |
| w30 | 2 | -0.019899 | -0.562 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_INJUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_INJUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.036194 | -0.313 |
| w22 | 5 | 0.014145 | 0.048 |
| w23 | 2 | -5.1e-05 | -0.01 |
| w24 | 0 | -0.035894 | 0.0 |
| w25 | 2 | 0.031503 | 0.816 |
| w26 | 3 | 0.058379 | 13.217 |
| w27 | 2 | 0.014626 | -0.957 |
| w28 | 3 | 0.063156 | -2.824 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.001678 | 2.405 |
| w31 | 4 | -0.037643 | -2.825 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 4 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 5 | 0.020438 | 2.917 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.013886 | 2.433 |
| w30 | 2 | -0.021351 | -0.312 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_ONDOUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_ONDOUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.052354 | 3.584 |
| w19 | 1 | 0.018606 | 4.161 |
| w20 | 3 | 0.002512 | 3.104 |
| w21 | 6 | -0.009315 | -1.611 |
| w22 | 1 | 0.000952 | 0.13 |
| w23 | 2 | 0.021054 | 0.292 |
| w24 | 4 | 0.017199 | 3.249 |
| w25 | 4 | 0.010016 | -1.14 |
| w26 | 1 | 0.090202 | 11.494 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.033478 | -3.435 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.006343 | -0.446 |
| w31 | 2 | -0.014636 | -3.134 |
| w32 | 5 | -0.00479 | -0.378 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.031517 | -1.955 |
| w18 | 4 | 0.056875 | 3.246 |
| w19 | 1 | 0.025889 | 2.357 |
| w20 | 3 | 0.049496 | 4.074 |
| w21 | 8 | -0.01552 | -0.678 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.006208 | -0.106 |
| w24 | 4 | 0.021864 | -5.202 |
| w25 | 2 | 0.025637 | -3.549 |
| w26 | 1 | 0.090884 | 13.25 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.059073 | -3.138 |
| w29 | 2 | -0.013162 | -0.981 |
| w30 | 2 | 0.015887 | -0.067 |
| w31 | 11 | -0.014539 | -3.171 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 3 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 6 | -0.007748 | -2.344 |
| w29 | 4 | 0.000678 | 0.671 |
| w30 | 2 | 0.007564 | -1.149 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_TAOUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_TAOUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- DOGEUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.014549 | 0.701 |
| w16 | 0 | 0.002415 | 0.0 |
| w17 | 2 | 0.01909 | 3.119 |
| w18 | 2 | 0.040974 | 4.415 |
| w19 | 2 | -0.019393 | 0.194 |
| w20 | 3 | 0.051611 | 9.343 |
| w21 | 2 | 0.007023 | 0.902 |
| w22 | 2 | -0.013296 | -0.044 |
| w23 | 1 | 0.003041 | 0.432 |
| w24 | 2 | 0.014899 | 1.852 |
| w25 | 2 | 0.022254 | -0.054 |
| w26 | 3 | 0.092987 | 8.2 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.09242 | -1.295 |
| w29 | 4 | 0.011698 | 0.984 |
| w30 | 0 | None | 0.0 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DOGEUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DOGEUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.022998 | -0.667 |
| w26 | 1 | 0.055592 | 13.721 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.130189 | 1.928 |
| w29 | 1 | None | -0.046 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.032724 | -2.249 |
| w32 | 2 | -0.00227 | -0.142 |

