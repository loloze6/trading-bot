# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 121 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.007388 | 16.078 |
| w9 | 16 | 0.066866 | 4.953 |
| w10 | 9 | -0.078847 | -5.857 |
| w11 | 10 | -0.014628 | -11.134 |
| w12 | 16 | 0.044113 | -13.83 |
| w13 | 27 | 0.03954 | 2.163 |
| w14 | 20 | -0.086527 | -2.623 |
| w15 | 18 | 0.067007 | -4.688 |
| w16 | 22 | 0.073492 | 64.778 |
| w17 | 21 | -0.00132 | -8.003 |
| w18 | 24 | 0.010259 | -17.967 |
| w19 | 19 | -0.037338 | 8.569 |
| w20 | 14 | -0.007922 | -0.024 |
| w21 | 15 | -0.004044 | -7.407 |
| w22 | 18 | 0.023653 | 8.503 |
| w23 | 13 | -0.04822 | -3.781 |
| w24 | 23 | -0.054751 | -15.478 |
| w25 | 16 | 0.00198 | -2.373 |
| w26 | 18 | -0.002565 | 1.592 |
| w27 | 15 | -0.000795 | 25.329 |
| w28 | 13 | 0.058441 | 7.556 |
| w29 | 16 | 0.047088 | 96.882 |
| w30 | 18 | 0.01144 | -3.968 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_XLMUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_XLMUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- SOLUSD: 12 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | 0.012204 | -12.33 |
| w20 | 12 | 0.054816 | 16.872 |
| w21 | 15 | -0.001192 | -24.634 |
| w22 | 9 | -0.011603 | 4.272 |
| w23 | 11 | -0.01304 | -5.693 |
| w24 | 19 | -0.016113 | 64.138 |
| w25 | 21 | -0.014896 | 14.133 |
| w26 | 19 | 0.055168 | -24.432 |
| w27 | 18 | 0.022236 | 1.254 |
| w28 | 16 | -0.008034 | -8.251 |
| w29 | 22 | 0.031922 | -8.351 |
| w30 | 15 | 0.013493 | 0.608 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SOLUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SOLUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- DASHUSD: 25 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 14 | -0.02529 | -0.604 |
| w7 | 10 | 0.008826 | 1.621 |
| w8 | 14 | -0.000525 | -10.533 |
| w9 | 16 | -0.056357 | 1.018 |
| w10 | 16 | 0.013998 | 22.599 |
| w11 | 14 | 0.030423 | 21.63 |
| w12 | 8 | -0.021594 | -8.859 |
| w13 | 23 | 0.050513 | 57.819 |
| w14 | 20 | -0.030605 | 4.363 |
| w15 | 11 | -0.049777 | -26.987 |
| w16 | 20 | 0.033581 | 20.162 |
| w17 | 17 | 0.028544 | -11.913 |
| w18 | 19 | 0.049341 | 7.992 |
| w19 | 18 | -0.004701 | 12.742 |
| w20 | 15 | -0.047867 | 8.86 |
| w21 | 27 | 0.031947 | 3.162 |
| w22 | 11 | -0.031465 | -2.561 |
| w23 | 14 | 0.069154 | 13.27 |
| w24 | 16 | -0.006033 | -9.097 |
| w25 | 14 | -0.024887 | -9.672 |
| w26 | 15 | -0.01834 | 8.411 |
| w27 | 20 | 0.034225 | -8.052 |
| w28 | 16 | 0.032134 | 6.626 |
| w29 | 25 | 0.055951 | -14.938 |
| w30 | 16 | 0.10531 | 31.193 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DASHUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_DASHUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- UNIUSD: 14 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.01943 | 3.674 |
| w18 | 17 | -0.013915 | 7.724 |
| w19 | 15 | -0.027141 | 6.725 |
| w20 | 10 | 0.013215 | 11.788 |
| w21 | 11 | -0.067446 | -5.253 |
| w22 | 11 | -0.007137 | 9.068 |
| w23 | 8 | 0.027794 | 2.901 |
| w24 | 14 | -0.052781 | 3.714 |
| w25 | 16 | 0.028658 | -0.301 |
| w26 | 14 | 0.003634 | 13.142 |
| w27 | 17 | -0.012572 | 8.529 |
| w28 | 12 | -0.024967 | 2.132 |
| w29 | 20 | -0.011106 | -0.698 |
| w30 | 7 | -0.013437 | -14.664 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_UNIUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_UNIUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- LINKUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 18 | -0.006719 | 6.296 |
| w15 | 10 | -0.00613 | 7.632 |
| w16 | 17 | 0.051874 | 29.448 |
| w17 | 12 | 0.01933 | 5.419 |
| w18 | 16 | -0.003856 | -0.739 |
| w19 | 16 | 0.029844 | -2.644 |
| w20 | 18 | 0.02757 | 12.846 |
| w21 | 5 | -0.024639 | 1.613 |
| w22 | 22 | 0.046734 | 20.718 |
| w23 | 17 | -0.019568 | -1.372 |
| w24 | 21 | 0.029501 | 8.109 |
| w25 | 12 | -0.031116 | 0.794 |
| w26 | 12 | -0.01062 | -0.923 |
| w27 | 21 | 0.059661 | 16.053 |
| w28 | 16 | -0.010103 | -5.769 |
| w29 | 23 | 0.068654 | 23.241 |
| w30 | 11 | -0.000766 | -7.03 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_LINKUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_LINKUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- FETUSD: 9 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.051532 | 39.271 |
| w23 | 18 | 0.026734 | 6.132 |
| w24 | 19 | -0.004016 | 17.808 |
| w25 | 12 | -0.020536 | 6.092 |
| w26 | 7 | 0.023512 | -10.402 |
| w27 | 14 | -0.008203 | 10.693 |
| w28 | 24 | 0.013275 | 1.194 |
| w29 | 21 | 0.015165 | -2.161 |
| w30 | 12 | 0.082636 | 34.049 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_FETUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_FETUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- SHIBUSD: 11 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | -0.096928 | 12.862 |
| w21 | 8 | 0.128906 | 11.279 |
| w22 | 4 | -0.019145 | 0.128 |
| w23 | 13 | 0.026047 | -3.8 |
| w24 | 12 | -0.00826 | 24.548 |
| w25 | 22 | 0.006104 | 190.046 |
| w26 | 11 | -0.058752 | -15.054 |
| w27 | 15 | -0.020063 | -5.861 |
| w28 | 26 | -0.079577 | -19.814 |
| w29 | 19 | 0.075676 | 17.83 |
| w30 | 10 | -0.013699 | -20.324 |

- w31 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SHIBUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

- w32 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 88, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {DATA_TOOL}")
data.coverage.DataNotFetched: kraken_SHIBUSD_4h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/extend_kraken_daily.py (daily) or trading-bot/tools/ingest_kraken_archive.py (archive)
```

