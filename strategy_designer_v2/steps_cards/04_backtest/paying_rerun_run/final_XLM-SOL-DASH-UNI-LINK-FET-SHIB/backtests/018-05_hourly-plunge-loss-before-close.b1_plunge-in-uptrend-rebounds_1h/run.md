# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 121 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 43 | 0.056098 | -7.4 |
| w9 | 27 | -0.022396 | -0.727 |
| w10 | 46 | 0.000956 | -3.916 |
| w11 | 31 | 0.005508 | 3.4 |
| w12 | 39 | -0.012125 | -28.454 |
| w13 | 58 | -0.012605 | 20.15 |
| w14 | 96 | 0.016854 | 6.573 |
| w15 | 58 | 0.022009 | 65.131 |
| w16 | 53 | 0.030006 | 20.903 |
| w17 | 56 | 0.02378 | 13.73 |
| w18 | 37 | -0.008456 | -5.294 |
| w19 | 35 | -0.006703 | -9.622 |
| w20 | 36 | -0.009137 | -23.624 |
| w21 | 30 | 0.021999 | 3.618 |
| w22 | 57 | 0.001654 | -7.168 |
| w23 | 27 | 0.019006 | 29.795 |
| w24 | 53 | 0.026683 | 11.009 |
| w25 | 39 | 0.001323 | 8.511 |
| w26 | 22 | -0.030443 | 0.46 |
| w27 | 64 | 0.035661 | 300.951 |
| w28 | 20 | 0.040477 | -2.055 |
| w29 | 61 | 0.036748 | 4.008 |
| w30 | 9 | 0.002651 | -8.208 |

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
| w19 | 25 | 0.007839 | -11.744 |
| w20 | 29 | 0.025201 | -10.918 |
| w21 | 20 | -0.004868 | -55.131 |
| w22 | 52 | 0.001682 | 14.851 |
| w23 | 37 | 0.009589 | -9.299 |
| w24 | 70 | 0.04086 | 44.24 |
| w25 | 70 | 0.024531 | 21.13 |
| w26 | 39 | -0.011257 | -15.42 |
| w27 | 67 | 0.014393 | 52.768 |
| w28 | 29 | 0.040472 | -3.442 |
| w29 | 66 | 0.009725 | 24.134 |
| w30 | 32 | -0.009478 | -16.991 |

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
| w6 | 50 | 0.048828 | 49.828 |
| w7 | 16 | 0.011842 | -4.256 |
| w8 | 25 | 0.008105 | -6.845 |
| w9 | 17 | 0.004059 | 5.575 |
| w10 | 65 | 0.019376 | 8.949 |
| w11 | 54 | -0.025272 | -1.846 |
| w12 | 16 | 0.008722 | -15.421 |
| w13 | 45 | 0.012733 | 16.513 |
| w14 | 37 | 0.00273 | 8.284 |
| w15 | 47 | -0.01358 | 20.027 |
| w16 | 64 | 0.031831 | 40.435 |
| w17 | 45 | 0.048575 | 8.652 |
| w18 | 41 | -0.03281 | -21.949 |
| w19 | 39 | 0.002749 | -8.838 |
| w20 | 35 | -0.006998 | -18.528 |
| w21 | 41 | -0.021341 | -15.583 |
| w22 | 54 | 0.011742 | -9.535 |
| w23 | 7 | -0.000291 | -1.561 |
| w24 | 63 | 0.018224 | 0.164 |
| w25 | 46 | 0.042101 | 22.989 |
| w26 | 32 | 0.039631 | -7.379 |
| w27 | 57 | 0.007008 | 60.85 |
| w28 | 5 | 0.044243 | -4.802 |
| w29 | 47 | 0.02156 | -10.095 |
| w30 | 65 | 0.009548 | 14.672 |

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
| w17 | 42 | 0.023254 | 17.416 |
| w18 | 32 | 0.010218 | -6.165 |
| w19 | 29 | 0.006715 | -25.004 |
| w20 | 47 | 0.008075 | 3.005 |
| w21 | 34 | 0.033639 | -10.036 |
| w22 | 54 | 0.005158 | 16.442 |
| w23 | 46 | -0.004003 | -17.575 |
| w24 | 59 | 0.024143 | 36.805 |
| w25 | 46 | 0.019154 | 17.092 |
| w26 | 31 | -0.00657 | 22.196 |
| w27 | 79 | 0.007125 | 89.574 |
| w28 | 6 | 0.047596 | -3.188 |
| w29 | 79 | 0.030399 | 19.111 |
| w30 | 22 | 0.019166 | -17.384 |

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
| w14 | 87 | 0.038588 | 89.467 |
| w15 | 65 | 0.011535 | 7.213 |
| w16 | 76 | 0.028114 | 83.435 |
| w17 | 42 | 0.037941 | 11.694 |
| w18 | 42 | -0.025506 | -16.338 |
| w19 | 39 | 0.010142 | -21.577 |
| w20 | 31 | -0.032559 | -27.518 |
| w21 | 33 | -0.008701 | -19.135 |
| w22 | 69 | -0.006563 | 3.521 |
| w23 | 40 | 0.008462 | -3.618 |
| w24 | 77 | 0.030589 | 36.788 |
| w25 | 45 | 0.023167 | -2.831 |
| w26 | 44 | 0.009179 | -8.88 |
| w27 | 77 | -0.006426 | 21.813 |
| w28 | 23 | 0.025754 | -1.851 |
| w29 | 74 | 0.011636 | 36.322 |
| w30 | 10 | 0.014348 | 1.885 |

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
| w22 | 65 | 0.074164 | 30.234 |
| w23 | 10 | 0.02119 | -2.344 |
| w24 | 89 | 0.051062 | 141.898 |
| w25 | 42 | 0.045227 | 67.838 |
| w26 | 22 | -0.016755 | -4.025 |
| w27 | 56 | -0.007528 | -5.711 |
| w28 | 14 | 0.013696 | 3.723 |
| w29 | 64 | 0.02861 | -4.331 |
| w30 | 15 | 0.01989 | 0.094 |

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
| w20 | 48 | 0.014754 | -9.988 |
| w21 | 19 | 0.005397 | -13.905 |
| w22 | 51 | 0.019484 | 39.809 |
| w23 | 31 | -0.005751 | -3.563 |
| w24 | 51 | 0.04769 | 55.243 |
| w25 | 41 | 0.063507 | 163.907 |
| w26 | 28 | -0.022048 | -10.654 |
| w27 | 84 | 0.026547 | 11.652 |
| w28 | 14 | 0.016677 | -18.565 |
| w29 | 47 | 0.01917 | -4.138 |
| w30 | 18 | -0.013085 | -14.839 |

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

