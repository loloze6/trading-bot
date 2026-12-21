# Backtest of 133-01_high-funding-precedes-decline_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-01_high-funding-precedes-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 18 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | 0.23401 | 30.442 |
| w16 | 31 | -0.054877 | -43.515 |
| w17 | 12 | -0.004077 | 2.992 |
| w18 | 30 | -0.080526 | -23.602 |
| w19 | 20 | 0.056208 | 8.562 |
| w20 | 44 | -0.008882 | 24.676 |
| w21 | 45 | 0.122167 | -4.375 |
| w22 | 31 | -0.021367 | -4.578 |
| w23 | 32 | 0.190905 | 49.936 |
| w24 | 39 | 0.003343 | -21.282 |
| w25 | 24 | -0.058717 | -28.109 |
| w26 | 2 | 0.018155 | 3.941 |
| w27 | 35 | -0.044557 | -40.297 |
| w28 | 11 | -0.050986 | -0.236 |
| w29 | 48 | 0.113269 | -22.352 |
| w30 | 29 | 0.017496 | 6.377 |
| w31 | 28 | 0.086328 | 18.518 |
| w32 | 50 | 0.059951 | 14.562 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w2 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w3 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w4 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w5 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w6 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w7 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w8 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w9 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w10 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w11 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w12 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w13 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LTCUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- ALGOUSD: 17 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 39 | -0.029984 | -49.339 |
| w17 | 14 | 0.060173 | -6.14 |
| w18 | 35 | -0.04223 | -26.55 |
| w19 | 6 | 0.104769 | 7.364 |
| w20 | 27 | 0.015896 | 21.581 |
| w21 | 41 | 0.024009 | 8.107 |
| w22 | 17 | 0.068686 | -0.133 |
| w23 | 23 | 0.010796 | 8.048 |
| w24 | 44 | 0.022302 | -58.276 |
| w25 | 19 | -0.08798 | -16.039 |
| w26 | 20 | 0.023109 | 3.171 |
| w27 | 33 | -0.029266 | -43.923 |
| w28 | 19 | -0.10149 | -8.668 |
| w29 | 45 | 0.090285 | -11.854 |
| w30 | 27 | 0.100744 | 41.493 |
| w31 | 29 | 0.10671 | 12.915 |
| w32 | 45 | -0.019769 | 13.925 |

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- XMRUSD: 18 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.040418 | -7.601 |
| w16 | 42 | -0.002169 | -40.008 |
| w17 | 14 | -0.014408 | -6.189 |
| w18 | 9 | 0.17676 | 17.448 |
| w19 | 19 | 0.012412 | -2.333 |
| w20 | 47 | -0.024265 | 10.117 |
| w21 | 56 | 0.180719 | 10.552 |
| w22 | 50 | 0.147796 | 16.35 |
| w23 | 45 | 0.080452 | 6.201 |
| w24 | 52 | 0.025523 | -12.801 |
| w25 | 29 | -0.005084 | 1.818 |
| w26 | 14 | 0.009558 | -10.917 |
| w27 | 33 | -0.000893 | -21.089 |
| w28 | 7 | 0.025481 | -4.426 |
| w29 | 28 | -0.056297 | -17.648 |
| w30 | 19 | 0.086213 | -17.807 |
| w31 | 24 | 0.031225 | -5.9 |
| w32 | 49 | 0.136224 | -37.009 |

- w6 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w7 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w8 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w9 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w10 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w11 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w12 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w13 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- LDOUSD: 10 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 17 | 0.198583 | 11.139 |
| w24 | 46 | -0.121756 | -50.441 |
| w25 | 21 | 0.056292 | 20.394 |
| w26 | 1 | 0.068239 | 1.371 |
| w27 | 26 | -0.021333 | -33.686 |
| w28 | 12 | -0.032499 | -1.965 |
| w29 | 29 | 0.096149 | -20.351 |
| w30 | 26 | 0.202882 | 41.168 |
| w31 | 34 | -0.045681 | 10.289 |
| w32 | 48 | -0.051586 | -18.969 |

- w22 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LDOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.006639 | 0.66 |
| w18 | 21 | -0.025849 | -9.802 |
| w19 | 14 | -0.018548 | 5.564 |
| w20 | 31 | -0.069056 | 4.611 |
| w21 | 29 | 0.020132 | 20.227 |
| w22 | 32 | -0.037688 | -21.821 |
| w23 | 22 | -0.050271 | 9.61 |
| w24 | 43 | -0.117233 | -57.496 |
| w25 | 20 | -0.068646 | -17.428 |
| w26 | 8 | 0.026905 | 0.805 |
| w27 | 37 | -0.013033 | -38.466 |
| w28 | 21 | -0.047733 | -2.259 |
| w29 | 32 | 0.105566 | 0.633 |
| w30 | 38 | 0.20785 | 17.639 |
| w31 | 33 | 0.107618 | 26.641 |
| w32 | 48 | -0.071518 | -7.343 |

- DOGEUSD: 16 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 18 | -0.018009 | -3.826 |
| w18 | 28 | 0.039271 | -3.868 |
| w19 | 13 | -0.029934 | -3.911 |
| w20 | 33 | -0.061451 | 15.728 |
| w21 | 43 | 0.020972 | -19.699 |
| w22 | 37 | -0.136399 | -7.781 |
| w23 | 36 | -0.023853 | 2.218 |
| w24 | 53 | -0.018813 | -45.889 |
| w25 | 22 | -0.154745 | -52.199 |
| w26 | 3 | 0.080981 | 3.947 |
| w27 | 43 | -0.084299 | -60.346 |
| w28 | 17 | -0.063139 | -1.626 |
| w29 | 54 | 0.043313 | -17.01 |
| w30 | 46 | 0.101354 | 11.86 |
| w31 | 35 | -0.137141 | -11.985 |
| w32 | 50 | 0.036015 | 13.207 |

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_DOGEUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w16 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_DOGEUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 39 | -0.094814 | -20.878 |
| w23 | 30 | 0.191098 | 31.291 |
| w24 | 53 | -0.104284 | -71.723 |
| w25 | 24 | -0.149917 | -45.696 |
| w26 | 4 | 0.014756 | 0.322 |
| w27 | 45 | -0.171984 | -34.385 |
| w28 | 31 | -0.041324 | 4.904 |
| w29 | 36 | 0.139164 | 13.602 |
| w30 | 26 | 0.067603 | 2.708 |
| w31 | 38 | 0.037627 | 1.892 |
| w32 | 47 | -0.017194 | -59.779 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 45 | 0.095609 | 14.23 |
| w22 | 32 | -0.082607 | -22.48 |
| w23 | 35 | 0.134362 | 30.864 |
| w24 | 51 | -0.197719 | -75.06 |
| w25 | 22 | -0.065286 | -13.985 |
| w26 | 6 | 0.165713 | 3.363 |
| w27 | 51 | -0.022144 | -31.229 |
| w28 | 16 | -0.075715 | -4.932 |
| w29 | 43 | 0.049862 | -9.652 |
| w30 | 23 | 0.012761 | 3.98 |
| w31 | 47 | 0.034783 | 16.381 |
| w32 | 46 | -0.091189 | -2.69 |

- ADAUSD: 18 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 27 | 0.01078 | -20.066 |
| w16 | 36 | -0.118516 | -65.125 |
| w17 | 16 | -0.04373 | -27.4 |
| w18 | 27 | 0.038218 | 20.455 |
| w19 | 15 | -0.012534 | 7.992 |
| w20 | 43 | -0.064681 | 16.394 |
| w21 | 40 | 0.124105 | 36.485 |
| w22 | 33 | 0.037144 | -21.385 |
| w23 | 21 | 0.006116 | 22.774 |
| w24 | 48 | 0.038412 | -68.413 |
| w25 | 18 | -0.074344 | -2.906 |
| w26 | 10 | -0.063926 | -3.933 |
| w27 | 42 | -0.010391 | -53.304 |
| w28 | 14 | 0.061211 | 3.519 |
| w29 | 50 | -0.032525 | -14.623 |
| w30 | 31 | 0.090325 | 21.966 |
| w31 | 30 | 0.023118 | 10.308 |
| w32 | 45 | -0.122811 | 3.663 |

- w11 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ADAUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w12 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ADAUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w13 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ADAUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ADAUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 28 | -0.051079 | -48.536 |
| w17 | 16 | 0.013258 | -0.099 |
| w18 | 20 | 0.0836 | 9.521 |
| w19 | 12 | -0.038982 | 0.0 |
| w20 | 30 | -0.050017 | 2.591 |
| w21 | 53 | 0.120041 | 18.573 |
| w22 | 42 | -0.012971 | -10.249 |
| w23 | 53 | 0.162841 | 6.116 |
| w24 | 43 | 0.054211 | -29.434 |
| w25 | 24 | 0.076078 | 14.432 |
| w26 | 31 | -0.043355 | -32.353 |
| w27 | 49 | -0.035913 | -77.998 |
| w28 | 17 | -0.066931 | -3.807 |
| w29 | 48 | 0.125707 | -26.823 |
| w30 | 44 | -0.018938 | 12.03 |
| w31 | 48 | 0.047357 | -20.855 |
| w32 | 47 | -0.069396 | -15.31 |

- ATOMUSD: 18 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.012022 | -3.511 |
| w16 | 39 | -0.092787 | -48.037 |
| w17 | 17 | -0.028824 | -15.375 |
| w18 | 28 | 0.114688 | 11.54 |
| w19 | 18 | 0.054204 | 12.013 |
| w20 | 43 | -0.046183 | -7.638 |
| w21 | 42 | 0.115978 | 8.606 |
| w22 | 34 | -0.002985 | -26.946 |
| w23 | 35 | 0.164129 | 63.055 |
| w24 | 35 | -0.038481 | -45.235 |
| w25 | 22 | 0.019126 | -3.728 |
| w26 | 12 | 0.115653 | 15.218 |
| w27 | 39 | -0.007488 | -22.24 |
| w28 | 29 | 0.063319 | 15.073 |
| w29 | 40 | 0.227695 | 6.762 |
| w30 | 34 | -0.028151 | 37.064 |
| w31 | 43 | -0.102461 | -13.365 |
| w32 | 54 | -0.014521 | -10.993 |

- w13 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ATOMUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ATOMUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- ZECUSD: 18 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | 0.10887 | 2.795 |
| w16 | 32 | -0.142833 | -56.126 |
| w17 | 10 | 0.020128 | 0.486 |
| w18 | 24 | -0.014668 | -24.612 |
| w19 | 4 | 0.070563 | 1.699 |
| w20 | 36 | -0.076955 | 10.504 |
| w21 | 33 | 0.179816 | 18.671 |
| w22 | 29 | 0.06892 | -0.801 |
| w23 | 16 | 0.084275 | 19.611 |
| w24 | 50 | 0.099695 | -4.497 |
| w25 | 23 | -0.00095 | -2.908 |
| w26 | 6 | 0.02876 | 2.214 |
| w27 | 33 | 0.045707 | -37.341 |
| w28 | 9 | -0.105011 | -15.736 |
| w29 | 18 | -0.046943 | -9.007 |
| w30 | 28 | -0.052136 | -25.207 |
| w31 | 35 | -0.041438 | 9.642 |
| w32 | 50 | -0.094293 | -43.895 |

- w5 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w6 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w7 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w8 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w9 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w10 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w11 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w12 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w13 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ZECUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```


## The regime (common/regime.md, A regime's measures)

23010 coin-days, 14580 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 365 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.1 % | 156 | 31.5 | 43.0 | 3745 | -0.235 % |
| choppy | 24.2 % | 219 | 22.0 | 25.5 | 3397 | -0.122 % |
| falling | 46.5 % | 177 | 61.0 | 60.4 | 7408 | -0.045 % |
| unknown | 0.2 % | 2 | 20.5 | 20.5 | 30 | -0.683 % |

**Agitation**: false changes 18 of 308 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 169 | 64.0 | 61.4 | 7632 | -0.079 % |
| agitated | 32.5 % | 138 | 45.5 | 54.2 | 3552 | -0.136 % |
| unknown | 22.4 % | 190 | 19.0 | 27.1 | 3396 | -0.167 % |

**Regime**: false changes 51 of 577 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.8 % | 75 | 18.0 | 23.8 | 1307 | 0.018 % |
| rising agitated | 15.0 % | 88 | 30.0 | 39.2 | 1526 | -0.255 % |
| choppy calm | 11.6 % | 123 | 19.0 | 21.7 | 1953 | -0.189 % |
| choppy agitated | 7.0 % | 84 | 19.0 | 19.2 | 641 | -0.060 % |
| falling calm | 25.8 % | 129 | 33.0 | 46.0 | 4372 | -0.058 % |
| falling agitated | 10.5 % | 77 | 31.0 | 31.3 | 1385 | -0.040 % |
| unknown | 22.4 % | 190 | 19.0 | 27.1 | 3396 | -0.167 % |
