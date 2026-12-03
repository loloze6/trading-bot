# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 121 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | 0.022301 | -0.46 |
| w9 | 2 | 0.003715 | 1.568 |
| w10 | 6 | -0.009122 | 3.144 |
| w11 | 2 | 0.003592 | 0.129 |
| w12 | 0 | 0.018686 | 0.0 |
| w13 | 2 | -0.025677 | -1.434 |
| w14 | 4 | -0.018391 | -1.03 |
| w15 | 4 | 0.010304 | -0.764 |
| w16 | 2 | -0.004277 | 0.06 |
| w17 | 2 | 0.018782 | -0.16 |
| w18 | 1 | 0.036196 | 6.088 |
| w19 | 1 | 0.00735 | 1.012 |
| w20 | 2 | -0.00321 | 0.07 |
| w21 | 2 | -0.008666 | -0.651 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.001116 | 3.164 |
| w24 | 1 | 0.014613 | 0.373 |
| w25 | 2 | 0.044054 | -1.283 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.091699 | 1.955 |
| w29 | 2 | -0.00081 | -0.57 |
| w30 | 0 | None | 0.0 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_XLMUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_XLMUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- SOLUSD: 12 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | 0.11527 | 7.639 |
| w20 | 2 | -0.017187 | 3.263 |
| w21 | 2 | 0.008346 | 1.198 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.006713 | 0.96 |
| w24 | 0 | -0.038269 | 0.0 |
| w25 | 0 | 0.030205 | 0.0 |
| w26 | 1 | 0.09975 | 10.156 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.017807 | 3.722 |
| w29 | 2 | -0.01316 | -1.549 |
| w30 | 0 | None | 0.0 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SOLUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SOLUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- DASHUSD: 25 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | 0.004193 | 0.616 |
| w7 | 2 | -0.012893 | 1.238 |
| w8 | 2 | -0.058548 | 0.17 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.00805 | -0.717 |
| w11 | 4 | 0.031158 | 0.322 |
| w12 | 2 | -0.002578 | -0.059 |
| w13 | 4 | 0.006434 | -0.181 |
| w14 | 4 | -0.015918 | 0.868 |
| w15 | 0 | None | 0.0 |
| w16 | 6 | 0.006396 | 1.018 |
| w17 | 5 | 0.002699 | 0.016 |
| w18 | 2 | 0.089703 | 2.857 |
| w19 | 3 | -0.00015 | 6.817 |
| w20 | 6 | 0.020352 | 11.446 |
| w21 | 2 | -0.000284 | -0.446 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.009575 | 3.425 |
| w24 | 2 | 0.002727 | 1.784 |
| w25 | 2 | 0.022482 | -1.175 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.032212 | -2.435 |
| w28 | 4 | 0.074331 | 3.47 |
| w29 | 4 | -0.002369 | -1.939 |
| w30 | 4 | -0.016946 | -1.239 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DASHUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DASHUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- UNIUSD: 14 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.016274 | -7.952 |
| w18 | 1 | 0.045385 | 3.382 |
| w19 | 4 | 0.04305 | 9.35 |
| w20 | 2 | -0.003885 | 4.694 |
| w21 | 3 | -0.006547 | 1.13 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.013795 | -2.859 |
| w24 | 4 | 0.007625 | 1.795 |
| w25 | 2 | 0.031884 | -0.797 |
| w26 | 1 | 0.101447 | 16.74 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.041999 | -4.197 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.000709 | 2.27 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_UNIUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_UNIUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- LINKUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.017593 | 0.003 |
| w15 | 0 | None | 0.0 |
| w16 | 3 | -0.03562 | 0.21 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.053955 | 5.744 |
| w19 | 1 | 0.039583 | 2.724 |
| w20 | 3 | 0.029105 | 12.417 |
| w21 | 2 | -0.033461 | 0.681 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.013211 | 0.92 |
| w24 | 2 | 0.014823 | 0.03 |
| w25 | 4 | 0.016826 | -0.934 |
| w26 | 1 | 0.115222 | 22.094 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.062949 | 5.81 |
| w29 | 2 | 0.002575 | -1.784 |
| w30 | 2 | 0.003329 | 2.354 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_LINKUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_LINKUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- FETUSD: 9 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.003375 | 2.587 |
| w24 | 0 | -0.026114 | 0.0 |
| w25 | 2 | 0.026691 | -0.187 |
| w26 | 2 | 0.048337 | 12.435 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.070375 | 2.504 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.043022 | 0.0 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_FETUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_FETUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- SHIBUSD: 11 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.041937 | 7.414 |
| w21 | 2 | -0.000172 | 0.102 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.00689 | 2.473 |
| w24 | 4 | 0.000867 | -0.388 |
| w25 | 2 | 0.0302 | -0.918 |
| w26 | 2 | -0.004071 | 0.14 |
| w27 | 0 | 0.034658 | 0.0 |
| w28 | 7 | 0.060829 | -9.445 |
| w29 | 4 | -0.005156 | -1.016 |
| w30 | 2 | -0.002206 | 2.842 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SHIBUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SHIBUSD_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

