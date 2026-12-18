# Backtest of 133-04_sustained-short-carry-precedes-rise_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-04_sustained-short-carry-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 18 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | -0.053746 | -1.055 |
| w16 | 15 | 0.000323 | 7.288 |
| w17 | 9 | -0.024091 | -2.558 |
| w18 | 12 | -0.068403 | -2.283 |
| w19 | 20 | 0.109997 | 10.91 |
| w20 | 31 | 0.062997 | 2.244 |
| w21 | 25 | -0.047101 | -4.054 |
| w22 | 11 | 0.01566 | -0.143 |
| w23 | 12 | 0.038354 | 3.374 |
| w24 | 10 | 0.018304 | 0.042 |
| w25 | 13 | -0.056139 | -7.286 |
| w26 | 7 | 0.175261 | 7.033 |
| w27 | 9 | -0.069413 | -17.165 |
| w28 | 6 | 0.034169 | -1.138 |
| w29 | 15 | 0.101872 | 0.271 |
| w30 | 23 | 0.08414 | 5.079 |
| w31 | 29 | 0.025747 | -3.011 |
| w32 | 45 | 0.211258 | 31.712 |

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

- ALGOUSD: 17 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 19 | -0.003331 | 2.903 |
| w17 | 9 | -0.062742 | -10.791 |
| w18 | 12 | -0.214521 | -20.389 |
| w19 | 4 | -0.119803 | -2.851 |
| w20 | 33 | 0.039012 | 0.385 |
| w21 | 24 | 0.053606 | -2.0 |
| w22 | 7 | -0.068861 | -6.655 |
| w23 | 13 | 0.057726 | 1.319 |
| w24 | 15 | -0.007755 | 9.628 |
| w25 | 12 | -0.075907 | -6.177 |
| w26 | 15 | 0.158328 | 4.698 |
| w27 | 25 | -0.183198 | -19.446 |
| w28 | 22 | -0.047752 | -10.69 |
| w29 | 18 | 0.071584 | 19.599 |
| w30 | 29 | 0.073681 | -5.875 |
| w31 | 15 | 0.009297 | -4.655 |
| w32 | 23 | 0.083139 | 11.28 |

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- XMRUSD: 18 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | 0.03098 | 7.096 |
| w16 | 20 | -0.011893 | -3.896 |
| w17 | 12 | -0.002249 | -6.587 |
| w18 | 8 | 0.116839 | 5.118 |
| w19 | 19 | -0.048745 | -4.588 |
| w20 | 40 | -0.01197 | -4.172 |
| w21 | 26 | 0.014946 | 2.405 |
| w22 | 14 | 0.13016 | 11.112 |
| w23 | 23 | 0.087322 | 8.538 |
| w24 | 23 | -0.018769 | -10.133 |
| w25 | 21 | -0.055607 | -17.588 |
| w26 | 22 | 0.103361 | 18.377 |
| w27 | 21 | 0.001799 | 2.248 |
| w28 | 21 | 0.110739 | 12.66 |
| w29 | 17 | -0.111533 | -9.49 |
| w30 | 16 | -0.00234 | 3.94 |
| w31 | 14 | -0.067934 | -6.444 |
| w32 | 16 | -0.027777 | -4.892 |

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

- LDOUSD: 10 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.148316 | 8.13 |
| w24 | 8 | -0.078895 | -5.928 |
| w25 | 12 | -0.015667 | -1.559 |
| w26 | 6 | 0.144499 | 5.451 |
| w27 | 5 | -0.07072 | -11.504 |
| w28 | 10 | -0.002264 | -5.466 |
| w29 | 11 | 0.155801 | 9.185 |
| w30 | 27 | 0.144691 | 3.768 |
| w31 | 32 | -0.003266 | -5.069 |
| w32 | 27 | 0.018982 | -4.945 |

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
| w17 | 12 | -0.025285 | -5.312 |
| w18 | 12 | -0.07268 | -8.085 |
| w19 | 16 | 0.007569 | 1.383 |
| w20 | 28 | -0.132059 | -33.064 |
| w21 | 24 | 0.019214 | -8.163 |
| w22 | 14 | -0.046081 | -4.021 |
| w23 | 10 | 0.016746 | 2.494 |
| w24 | 10 | -0.058326 | -5.666 |
| w25 | 11 | -0.069155 | -2.736 |
| w26 | 5 | 0.116717 | 3.988 |
| w27 | 15 | -0.120443 | -9.735 |
| w28 | 13 | -0.014369 | -4.442 |
| w29 | 21 | 0.125379 | 9.016 |
| w30 | 23 | 0.257968 | 46.256 |
| w31 | 16 | 0.104861 | 13.397 |
| w32 | 29 | 0.058876 | 11.111 |

- DOGEUSD: 16 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | -0.021631 | -6.518 |
| w18 | 14 | 0.035719 | -0.809 |
| w19 | 22 | -0.034882 | -10.435 |
| w20 | 27 | -0.017151 | -10.066 |
| w21 | 19 | -0.033205 | 4.423 |
| w22 | 11 | -0.010245 | -1.153 |
| w23 | 16 | 0.045846 | 1.309 |
| w24 | 16 | -0.049845 | -14.684 |
| w25 | 12 | -0.105908 | -7.859 |
| w26 | 9 | 0.156526 | 6.266 |
| w27 | 14 | -0.183701 | -30.272 |
| w28 | 13 | 0.000978 | -3.533 |
| w29 | 13 | 0.013724 | 0.671 |
| w30 | 11 | 0.086701 | 1.518 |
| w31 | 19 | -0.042416 | -9.704 |
| w32 | 39 | 0.121179 | 35.595 |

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
| w22 | 16 | -0.014776 | 5.896 |
| w23 | 25 | 0.18896 | 19.133 |
| w24 | 23 | -0.074626 | -23.241 |
| w25 | 12 | -0.12519 | -13.226 |
| w26 | 14 | 0.139363 | 4.85 |
| w27 | 10 | -0.090822 | -5.368 |
| w28 | 29 | 0.045617 | -5.872 |
| w29 | 40 | 0.082148 | 10.352 |
| w30 | 27 | -0.020319 | -4.788 |
| w31 | 20 | -0.011374 | 1.958 |
| w32 | 48 | -0.014398 | -17.135 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | 0.040045 | 4.324 |
| w22 | 16 | -0.060389 | -18.885 |
| w23 | 26 | 0.103845 | 7.672 |
| w24 | 16 | -0.062788 | -21.014 |
| w25 | 13 | -0.065699 | -5.355 |
| w26 | 17 | 0.051441 | 1.46 |
| w27 | 24 | -0.055507 | -16.044 |
| w28 | 21 | 0.040469 | -8.478 |
| w29 | 29 | 0.115152 | 8.488 |
| w30 | 24 | -0.071326 | -13.878 |
| w31 | 27 | 0.016601 | 1.973 |
| w32 | 44 | -0.019116 | -3.033 |

- ADAUSD: 18 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | -0.098232 | -12.443 |
| w16 | 14 | -0.12021 | -6.132 |
| w17 | 10 | -0.120565 | -22.462 |
| w18 | 8 | -0.001312 | -7.301 |
| w19 | 23 | 0.062899 | 1.374 |
| w20 | 35 | -0.004168 | 7.191 |
| w21 | 34 | 0.081452 | 18.565 |
| w22 | 12 | -0.051514 | -0.89 |
| w23 | 21 | 0.095566 | 9.117 |
| w24 | 23 | -0.061897 | -4.04 |
| w25 | 11 | 0.00517 | -0.32 |
| w26 | 7 | 0.14653 | 4.875 |
| w27 | 17 | -0.108423 | -20.189 |
| w28 | 22 | 0.010283 | 0.527 |
| w29 | 22 | 0.099104 | 13.254 |
| w30 | 24 | 0.00877 | -6.992 |
| w31 | 33 | -0.011547 | -5.156 |
| w32 | 33 | 0.036601 | 15.349 |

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

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | -0.129984 | -20.91 |
| w16 | 23 | 0.009034 | 24.498 |
| w17 | 16 | -0.034697 | -5.774 |
| w18 | 10 | -0.081484 | -11.336 |
| w19 | 19 | -0.025934 | -4.48 |
| w20 | 21 | -0.050264 | 0.305 |
| w21 | 15 | 0.038189 | 4.532 |
| w22 | 25 | 0.064129 | 5.346 |
| w23 | 28 | 0.045306 | -1.801 |
| w24 | 31 | -0.003104 | -15.158 |
| w25 | 30 | 0.184163 | 23.62 |
| w26 | 32 | -0.127476 | -15.635 |
| w27 | 45 | -0.012154 | -56.33 |
| w28 | 25 | 0.055494 | 6.475 |
| w29 | 34 | 0.029826 | -2.068 |
| w30 | 32 | 0.058182 | 9.139 |
| w31 | 31 | -0.129159 | -26.156 |
| w32 | 41 | -0.098793 | -15.356 |

- ATOMUSD: 18 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 180 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | -0.050282 | -4.925 |
| w16 | 18 | -0.034451 | 1.366 |
| w17 | 10 | -0.116512 | -18.166 |
| w18 | 11 | -0.088397 | -6.802 |
| w19 | 28 | 0.044221 | 2.803 |
| w20 | 24 | -0.142502 | -19.59 |
| w21 | 20 | -0.001309 | -1.427 |
| w22 | 34 | -0.024883 | -16.551 |
| w23 | 30 | 0.164646 | 27.441 |
| w24 | 23 | -0.157652 | -37.237 |
| w25 | 11 | 0.088738 | 3.016 |
| w26 | 27 | 0.193532 | 4.182 |
| w27 | 26 | 0.061506 | 21.527 |
| w28 | 27 | 0.061138 | 6.884 |
| w29 | 27 | 0.16653 | 15.964 |
| w30 | 21 | 0.142454 | 27.58 |
| w31 | 13 | -0.080809 | -6.743 |
| w32 | 12 | 0.027639 | 1.768 |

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
| w15 | 12 | -0.039112 | -5.74 |
| w16 | 14 | -0.04312 | -5.183 |
| w17 | 10 | -0.040539 | -6.789 |
| w18 | 8 | 0.020653 | 4.71 |
| w19 | 13 | 0.148785 | 14.818 |
| w20 | 21 | 0.120773 | 5.676 |
| w21 | 22 | -0.060646 | -6.513 |
| w22 | 12 | 0.032404 | -0.146 |
| w23 | 10 | 0.087823 | -0.519 |
| w24 | 12 | 0.036352 | 1.244 |
| w25 | 12 | 0.014887 | -0.019 |
| w26 | 10 | 0.178672 | 6.013 |
| w27 | 10 | -0.045115 | -12.038 |
| w28 | 14 | -0.131495 | -14.108 |
| w29 | 8 | -0.068338 | -11.057 |
| w30 | 19 | 0.178711 | 26.958 |
| w31 | 32 | 0.137293 | 15.664 |
| w32 | 32 | -0.063748 | -32.665 |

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

23132 coin-days, 21908 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.3 % | 157 | 32.0 | 43.2 | 6338 | -0.033 % |
| choppy | 24.1 % | 219 | 22.0 | 25.5 | 5269 | -0.031 % |
| falling | 46.2 % | 177 | 61.0 | 60.4 | 10221 | 0.009 % |
| unknown | 0.4 % | 3 | 21.0 | 26.7 | 80 | -0.099 % |

**Agitation**: false changes 18 of 308 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 169 | 64.0 | 61.4 | 9727 | -0.011 % |
| agitated | 32.3 % | 138 | 45.5 | 54.2 | 7148 | -0.010 % |
| unknown | 22.8 % | 191 | 19.0 | 27.6 | 5033 | -0.023 % |

**Regime**: false changes 51 of 577 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.7 % | 75 | 18.0 | 23.8 | 1627 | -0.030 % |
| rising agitated | 14.9 % | 88 | 30.0 | 39.2 | 3254 | -0.030 % |
| choppy calm | 11.5 % | 123 | 19.0 | 21.7 | 2482 | -0.039 % |
| choppy agitated | 7.0 % | 84 | 19.0 | 19.2 | 1558 | -0.028 % |
| falling calm | 25.6 % | 129 | 33.0 | 46.0 | 5618 | 0.008 % |
| falling agitated | 10.4 % | 77 | 31.0 | 31.3 | 2336 | 0.030 % |
| unknown | 22.8 % | 191 | 19.0 | 27.6 | 5033 | -0.023 % |
