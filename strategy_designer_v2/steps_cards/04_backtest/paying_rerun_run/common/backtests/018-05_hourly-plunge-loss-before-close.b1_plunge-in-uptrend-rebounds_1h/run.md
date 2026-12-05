# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 48 | 0.01512 | 7.976 |
| w2 | 61 | 0.015716 | 27.891 |
| w3 | 88 | 0.012479 | 71.385 |
| w4 | 43 | -0.04703 | -11.215 |
| w5 | 68 | 0.029161 | 62.754 |
| w6 | 70 | 0.029289 | 25.987 |
| w7 | 26 | 0.017421 | -9.63 |
| w8 | 34 | 0.009774 | -15.31 |
| w9 | 23 | -0.02395 | -37.229 |
| w10 | 66 | -0.013716 | 19.939 |
| w11 | 77 | -0.010869 | 39.186 |
| w12 | 26 | 0.017687 | -12.092 |
| w13 | 61 | -0.007609 | 0.995 |
| w14 | 77 | 0.015904 | 20.277 |
| w15 | 86 | -0.005164 | 73.783 |
| w16 | 88 | 0.018545 | 21.005 |
| w17 | 30 | 0.0173 | 15.833 |
| w18 | 44 | -0.013503 | -5.672 |
| w19 | 42 | -0.007508 | -14.491 |
| w20 | 30 | 0.015298 | -17.004 |
| w21 | 40 | -0.02274 | -27.423 |
| w22 | 77 | 0.003865 | 62.154 |
| w23 | 34 | 0.009624 | -5.52 |
| w24 | 89 | 0.038612 | 45.478 |
| w25 | 48 | 0.005028 | 7.278 |
| w26 | 42 | -0.01776 | -30.741 |
| w27 | 90 | 0.023417 | 40.64 |
| w28 | 41 | 0.028661 | 7.944 |
| w29 | 81 | 0.035207 | 14.104 |
| w30 | 31 | -0.028251 | -19.74 |
| w31 | 55 | -0.017041 | -13.352 |
| w32 | 51 | 0.002587 | -4.169 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.015744 | 0.0 |
| w2 | 24 | 0.035573 | 0.634 |
| w3 | 0 | 0.059958 | 0.0 |
| w4 | 28 | 0.033018 | 34.159 |
| w5 | 74 | 0.066231 | 82.118 |
| w6 | 80 | 0.026222 | 144.389 |
| w7 | 13 | 0.030289 | 2.566 |
| w8 | 31 | -0.000128 | -7.191 |
| w9 | 14 | -0.009774 | 8.418 |
| w10 | 61 | -0.012459 | 2.422 |
| w11 | 46 | -0.021161 | 22.003 |
| w12 | 20 | 0.035938 | -18.786 |
| w13 | 64 | -0.002361 | 18.867 |
| w14 | 74 | 0.021711 | 22.568 |
| w15 | 68 | -0.001387 | 25.338 |
| w16 | 83 | 0.014534 | 45.219 |
| w17 | 44 | 0.025298 | 1.824 |
| w18 | 50 | -0.019008 | -21.507 |
| w19 | 30 | -0.00892 | -9.359 |
| w20 | 35 | 0.016179 | -10.563 |
| w21 | 45 | -0.028919 | -1.718 |
| w22 | 73 | 0.007276 | 21.133 |
| w23 | 43 | -0.001652 | -16.319 |
| w24 | 72 | 0.035946 | 9.02 |
| w25 | 52 | 0.050315 | 7.567 |
| w26 | 32 | -0.063596 | -8.235 |
| w27 | 86 | -0.01109 | 39.017 |
| w28 | 43 | 0.029202 | -6.673 |
| w29 | 85 | 0.017566 | 65.056 |
| w30 | 27 | -0.001813 | -6.821 |
| w31 | 36 | -2.1e-05 | -0.811 |
| w32 | 39 | 0.035878 | -23.73 |

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 55 | 0.043374 | 79.68 |
| w7 | 27 | 0.034867 | 7.321 |
| w8 | 15 | -0.001682 | -1.588 |
| w9 | 34 | -0.01277 | -12.157 |
| w10 | 37 | -9.9e-05 | -16.202 |
| w11 | 35 | 0.006007 | 2.095 |
| w12 | 35 | 0.003816 | -17.163 |
| w13 | 58 | -0.017243 | 16.339 |
| w14 | 70 | 0.032024 | 21.298 |
| w15 | 73 | 0.005303 | 51.978 |
| w16 | 58 | 0.02613 | 76.159 |
| w17 | 47 | 0.019057 | 51.272 |
| w18 | 38 | -0.001473 | -4.023 |
| w19 | 48 | 0.014474 | -15.459 |
| w21 | 35 | 0.046382 | 39.217 |
| w22 | 58 | 0.047894 | 20.645 |
| w23 | 37 | 0.02367 | 8.993 |
| w24 | 55 | 0.025506 | -9.136 |
| w25 | 25 | 0.035269 | 20.419 |
| w26 | 35 | -0.01117 | 23.169 |
| w27 | 64 | 0.026136 | 231.922 |
| w28 | 41 | 0.014102 | -9.804 |
| w29 | 69 | 0.026524 | 37.124 |
| w30 | 20 | -0.006489 | -30.789 |
| w31 | 42 | -0.002985 | -30.091 |
| w32 | 33 | -0.00486 | -16.351 |

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 23 | -0.030051 | -2.255 |
| w8 | 35 | 0.029954 | -2.711 |
| w9 | 11 | -0.034017 | -41.845 |
| w10 | 66 | 0.019138 | 33.399 |
| w11 | 52 | -0.026352 | 1.326 |
| w12 | 31 | -0.034967 | -5.294 |
| w13 | 57 | 0.003793 | 24.852 |
| w14 | 66 | 0.000161 | -3.983 |
| w15 | 60 | -0.029082 | 7.814 |
| w16 | 83 | 0.011809 | 40.913 |
| w17 | 57 | 0.027594 | -0.055 |
| w18 | 38 | -0.026055 | -23.057 |
| w19 | 36 | -0.002317 | -4.02 |
| w20 | 33 | -0.002425 | 0.261 |
| w21 | 41 | -0.029019 | -13.991 |
| w22 | 57 | 0.00725 | 19.285 |
| w23 | 32 | 0.024344 | 38.595 |
| w24 | 61 | 0.037422 | 10.335 |
| w25 | 68 | 0.010735 | 9.386 |
| w26 | 22 | -0.026534 | -29.476 |
| w27 | 61 | -0.017051 | 17.693 |
| w28 | 32 | 0.000266 | -12.388 |
| w29 | 107 | 0.046212 | 56.462 |
| w30 | 59 | 0.01167 | 16.003 |
| w31 | 18 | 0.010574 | -13.604 |
| w32 | 55 | -0.00272 | -27.672 |

- ETHUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 32 | -0.055087 | -14.783 |
| w3 | 30 | 0.027626 | -0.021 |
| w4 | 62 | -0.007285 | 78.599 |
| w5 | 56 | 0.016765 | 23.396 |
| w6 | 55 | 0.025433 | 64.758 |
| w7 | 21 | 0.000348 | 2.9 |
| w8 | 36 | 0.026472 | 1.298 |
| w9 | 18 | -0.01058 | -13.141 |
| w10 | 67 | -0.018178 | 3.914 |
| w11 | 55 | 0.011489 | 39.531 |
| w12 | 47 | -0.051008 | -25.924 |
| w13 | 58 | -0.006659 | 10.036 |
| w14 | 95 | 0.037301 | 72.636 |
| w15 | 72 | -0.021003 | 0.032 |
| w16 | 77 | 0.016769 | 63.455 |
| w17 | 43 | -0.001584 | 1.748 |
| w18 | 56 | -0.007616 | 3.766 |
| w19 | 48 | -0.004751 | 9.419 |
| w20 | 37 | -0.017306 | 6.813 |
| w21 | 28 | -0.015547 | -19.996 |
| w22 | 82 | 0.001251 | 30.851 |
| w23 | 40 | 0.014194 | -11.143 |
| w24 | 59 | 0.035705 | 42.611 |
| w25 | 60 | 0.021062 | 18.009 |
| w26 | 31 | 0.000299 | -8.065 |
| w27 | 75 | -0.006236 | 0.746 |
| w28 | 1 | 0.037531 | 6.382 |
| w29 | 66 | 0.021493 | 20.438 |
| w30 | 35 | 0.006215 | -16.539 |
| w31 | 66 | -0.020948 | -2.14 |
| w32 | 51 | 0.003496 | 14.557 |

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

- TRXUSD: 16 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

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

- AVAXUSD: 11 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 31 | 0.013055 | -6.542 |
| w21 | 17 | -0.039711 | -24.952 |
| w22 | 67 | -0.01021 | 25.641 |
| w23 | 27 | 0.030118 | -2.956 |
| w24 | 76 | 0.03171 | 104.2 |
| w25 | 49 | 0.060751 | 12.074 |
| w26 | 28 | -0.013671 | -13.505 |
| w27 | 76 | 0.008116 | 35.861 |
| w28 | 20 | 0.034112 | 2.12 |
| w29 | 73 | 0.022727 | 22.805 |
| w30 | 27 | -0.000299 | -11.489 |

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
| w22 | 66 | 0.000564 | 15.379 |
| w23 | 19 | 0.011847 | -7.208 |
| w24 | 51 | 0.021011 | 129.35 |
| w25 | 53 | 0.041237 | 35.49 |
| w26 | 33 | 0.012547 | -21.986 |
| w27 | 69 | 0.017736 | 18.76 |
| w28 | 7 | 0.04236 | -1.988 |
| w29 | 64 | 0.00812 | -7.904 |
| w30 | 39 | -0.007474 | -15.838 |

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
| w24 | 37 | 0.04279 | 66.375 |
| w25 | 77 | 0.034556 | 26.021 |
| w26 | 28 | 0.027209 | -16.124 |
| w27 | 99 | 0.041011 | 116.502 |
| w28 | 17 | -0.000122 | -1.271 |
| w29 | 53 | 0.016024 | 6.658 |
| w30 | 17 | 0.004614 | -30.317 |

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
| w5 | 55 | 0.066522 | 18.279 |
| w6 | 61 | 0.030191 | 30.175 |
| w7 | 22 | 0.011724 | 3.249 |
| w8 | 41 | 0.00395 | -11.277 |
| w9 | 12 | -0.031836 | -13.761 |
| w10 | 47 | 0.018202 | 5.322 |
| w11 | 50 | 0.03688 | 1.657 |
| w12 | 17 | 0.006632 | -6.419 |
| w13 | 58 | 0.001332 | 24.007 |
| w14 | 103 | 0.024058 | 31.561 |
| w15 | 52 | -0.020025 | -9.194 |
| w16 | 74 | 0.023204 | 47.304 |
| w17 | 43 | 0.018288 | 3.935 |
| w18 | 44 | -0.004447 | 9.571 |
| w19 | 37 | 0.016537 | 25.269 |
| w20 | 32 | -0.019265 | -14.793 |
| w21 | 14 | -0.014437 | -7.418 |
| w22 | 36 | 0.022764 | 9.781 |
| w23 | 40 | 0.033395 | -22.7 |
| w24 | 66 | 0.004708 | -2.677 |
| w25 | 29 | 0.041016 | 31.346 |
| w26 | 47 | 0.006139 | -14.606 |
| w27 | 76 | 0.013379 | 63.011 |
| w28 | 32 | 0.019081 | -16.642 |
| w29 | 57 | 0.023022 | -11.713 |
| w30 | 83 | 0.019563 | 199.278 |
| w31 | 30 | -0.039408 | -1.989 |
| w32 | 60 | -0.01975 | -12.798 |

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 56 | 0.04844 | 80.342 |
| w6 | 61 | 0.050226 | 79.993 |
| w7 | 22 | -0.006055 | 1.738 |
| w8 | 27 | 0.007013 | -0.918 |
| w9 | 34 | 0.007213 | -12.088 |
| w10 | 61 | 0.00133 | 12.757 |
| w11 | 74 | -0.024467 | -10.86 |
| w12 | 19 | 0.011094 | -5.162 |
| w13 | 56 | -0.014371 | -1.028 |
| w14 | 92 | 0.01921 | 55.038 |
| w15 | 70 | 0.03797 | 11.958 |
| w16 | 76 | 0.047669 | 67.55 |
| w17 | 45 | 0.028741 | -11.507 |
| w18 | 30 | -0.074436 | -19.389 |
| w19 | 52 | 0.005228 | -27.974 |
| w20 | 36 | -0.012858 | -14.848 |
| w21 | 41 | -0.02267 | -17.826 |
| w22 | 58 | 0.016723 | 4.918 |
| w23 | 36 | 0.040848 | 1.841 |
| w24 | 82 | 0.030653 | 36.994 |
| w25 | 22 | 0.042916 | -14.208 |
| w26 | 55 | 0.033209 | 6.315 |
| w27 | 71 | 0.001384 | -30.406 |
| w28 | 62 | 0.009809 | 5.149 |
| w29 | 29 | 0.007684 | -19.285 |
| w30 | 70 | 0.000253 | 15.159 |
| w31 | 54 | -0.022022 | -18.291 |
| w32 | 59 | 0.01946 | 34.285 |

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

- AAVEUSD: 14 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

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

- ONDOUSD: 4 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 66 | 0.025589 | 30.792 |
| w28 | 23 | 0.009367 | 4.448 |
| w29 | 54 | 0.04789 | 5.654 |
| w30 | 25 | 0.002495 | -26.04 |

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

- TAOUSD: 3 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 20 | 0.060196 | -5.728 |
| w29 | 44 | 0.028739 | -5.877 |
| w30 | 45 | 0.02577 | 6.255 |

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
| w24 | 36 | 0.05112 | 9.691 |
| w25 | 32 | 0.080302 | 209.38 |
| w26 | 43 | -0.00493 | 0.435 |
| w27 | 61 | 0.006594 | 38.896 |
| w28 | 31 | 0.023629 | -3.739 |
| w29 | 57 | 0.023866 | 27.352 |
| w30 | 19 | -0.006794 | -14.753 |
| w31 | 61 | 0.011197 | -3.384 |
| w32 | 38 | 0.013379 | -25.875 |

