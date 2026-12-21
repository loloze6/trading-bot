# Backtest of 133-05.g1_funding-below-own-norm-rises_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05.g1_funding-below-own-norm-rises_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 18 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | 0.093892 | 34.604 |
| w16 | 30 | -0.03756 | 6.795 |
| w17 | 25 | -0.093856 | -13.033 |
| w18 | 25 | -0.016125 | -3.463 |
| w19 | 38 | -0.029727 | -27.536 |
| w20 | 42 | -0.015884 | -23.417 |
| w21 | 39 | 0.07305 | 12.271 |
| w22 | 31 | 0.068785 | 17.275 |
| w23 | 43 | 0.01413 | -10.811 |
| w24 | 17 | 0.010576 | 15.764 |
| w25 | 14 | -0.086639 | -0.569 |
| w26 | 42 | 0.124242 | -10.749 |
| w27 | 17 | -0.012797 | 8.123 |
| w28 | 50 | -0.074293 | -11.068 |
| w29 | 44 | 0.016559 | 34.433 |
| w30 | 47 | 0.125594 | -2.565 |
| w31 | 39 | -0.159838 | -33.42 |
| w32 | 51 | -0.066166 | -16.157 |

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

- ALGOUSD: 17 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 120 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 23 | 0.029917 | 30.017 |
| w17 | 20 | 0.039593 | 6.055 |
| w18 | 25 | 0.000902 | -4.337 |
| w19 | 27 | 0.065467 | -33.238 |
| w20 | 39 | 0.025197 | -20.303 |
| w21 | 34 | 0.005688 | -11.427 |
| w22 | 12 | -0.057508 | -10.228 |
| w23 | 22 | -0.02013 | -29.793 |
| w24 | 27 | -0.049039 | 10.857 |
| w25 | 16 | -0.052299 | -10.529 |
| w26 | 26 | 0.180707 | 11.967 |
| w27 | 37 | -0.012033 | 31.515 |
| w28 | 47 | 0.008966 | -27.113 |
| w29 | 31 | 0.051355 | 45.355 |
| w30 | 44 | 0.166663 | -6.013 |
| w31 | 47 | 0.076756 | -6.994 |
| w32 | 38 | -0.014284 | -11.907 |

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- XMRUSD: 18 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 120 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 30 | 0.086499 | 19.532 |
| w16 | 25 | -0.003596 | 26.593 |
| w17 | 21 | 0.007147 | -13.347 |
| w18 | 30 | 0.077538 | 6.846 |
| w19 | 36 | -0.005881 | -19.012 |
| w20 | 42 | 0.012908 | -20.231 |
| w21 | 29 | 0.141633 | 19.622 |
| w22 | 32 | 0.072711 | 23.764 |
| w23 | 37 | 0.044194 | 4.31 |
| w24 | 11 | -0.077847 | 0.201 |
| w25 | 26 | 0.074545 | -11.357 |
| w26 | 38 | 0.013676 | 30.976 |
| w27 | 22 | 0.007782 | 7.972 |
| w28 | 40 | 0.035915 | 27.877 |
| w29 | 24 | -0.058025 | -15.722 |
| w30 | 45 | 0.078511 | 25.927 |
| w31 | 45 | 0.139457 | -6.887 |
| w32 | 30 | -0.005828 | 12.508 |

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

- LDOUSD: 10 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 120 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 27 | 0.098289 | 16.309 |
| w24 | 20 | -0.102759 | -4.699 |
| w25 | 16 | 0.067609 | 4.143 |
| w26 | 41 | 0.053059 | -16.887 |
| w27 | 22 | -0.075743 | 22.367 |
| w28 | 45 | 0.014457 | -18.783 |
| w29 | 30 | 0.032591 | 31.442 |
| w30 | 51 | 0.336296 | -4.036 |
| w31 | 45 | -0.077226 | -28.187 |
| w32 | 50 | -0.033199 | 8.217 |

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
| w17 | 25 | 0.047104 | -4.261 |
| w18 | 18 | -0.093484 | -22.591 |
| w19 | 30 | 0.029388 | -19.896 |
| w20 | 29 | -0.047997 | 0.674 |
| w21 | 30 | -0.030959 | -26.444 |
| w22 | 28 | -0.02295 | 1.247 |
| w23 | 32 | -0.016954 | -24.607 |
| w24 | 21 | -0.012925 | 54.579 |
| w25 | 14 | -0.128125 | -12.731 |
| w26 | 39 | 0.177345 | -6.063 |
| w27 | 28 | 0.01017 | 49.114 |
| w28 | 47 | 0.092074 | -13.486 |
| w29 | 36 | 0.114906 | 26.044 |
| w30 | 23 | 0.301634 | 71.793 |
| w31 | 39 | 0.040618 | -11.693 |
| w32 | 38 | -0.069337 | -13.777 |

- DOGEUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 23 | 0.018256 | 50.48 |
| w17 | 30 | -0.024947 | 1.436 |
| w18 | 21 | -0.067699 | -19.678 |
| w19 | 33 | 0.057005 | -6.705 |
| w20 | 33 | -0.066957 | -27.477 |
| w21 | 39 | 0.109332 | 24.004 |
| w22 | 31 | -0.042956 | 6.186 |
| w23 | 35 | -0.119262 | -19.615 |
| w24 | 19 | -0.088483 | -2.65 |
| w25 | 15 | -0.13581 | -1.786 |
| w26 | 38 | 0.027756 | -12.719 |
| w27 | 22 | -0.11581 | 7.707 |
| w28 | 50 | 0.091528 | -6.918 |
| w29 | 42 | 0.063158 | 50.958 |
| w30 | 36 | 0.170138 | -13.011 |
| w31 | 43 | -0.021754 | -22.051 |
| w32 | 36 | -0.045284 | -0.883 |

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_DOGEUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_DOGEUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 20 | -0.053869 | 1.854 |
| w23 | 38 | 0.139536 | -15.436 |
| w24 | 22 | -0.07559 | 3.451 |
| w25 | 12 | -0.09739 | -0.22 |
| w26 | 41 | 0.058957 | 1.957 |
| w27 | 27 | -0.042812 | -4.13 |
| w28 | 52 | 0.08209 | -3.628 |
| w29 | 43 | 0.026934 | 17.496 |
| w30 | 40 | -0.028767 | -16.586 |
| w31 | 41 | 0.042015 | -16.429 |
| w32 | 41 | 0.024685 | 33.02 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 35 | -0.107829 | -35.862 |
| w21 | 38 | -0.001364 | -22.766 |
| w22 | 24 | 0.00217 | 8.923 |
| w23 | 44 | 0.033037 | -29.268 |
| w24 | 16 | -0.0944 | -7.858 |
| w25 | 19 | -0.052097 | -7.643 |
| w26 | 33 | 0.033757 | 1.756 |
| w27 | 27 | -0.054721 | 11.421 |
| w28 | 50 | 0.108466 | -16.651 |
| w29 | 33 | -0.024865 | 26.944 |
| w30 | 55 | 0.095079 | -18.625 |
| w31 | 39 | 0.110976 | -25.825 |
| w32 | 55 | -0.052969 | -16.614 |

- ADAUSD: 18 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 120 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 23 | 0.00806 | 12.856 |
| w16 | 33 | -0.07293 | 43.13 |
| w17 | 31 | 0.08143 | 24.718 |
| w18 | 20 | -0.055848 | -28.128 |
| w19 | 42 | -0.07597 | -16.319 |
| w20 | 41 | -0.062493 | -20.52 |
| w21 | 26 | 0.049643 | -11.911 |
| w22 | 26 | -0.020469 | 31.077 |
| w23 | 45 | -0.012143 | -33.823 |
| w24 | 24 | -0.044472 | 19.265 |
| w25 | 15 | -0.043412 | -7.807 |
| w26 | 43 | 0.017958 | -9.744 |
| w27 | 24 | -0.102257 | 32.028 |
| w28 | 44 | -0.020994 | -15.894 |
| w29 | 32 | 0.014416 | 6.577 |
| w30 | 45 | 0.060125 | -48.179 |
| w31 | 58 | 0.053288 | -11.025 |
| w32 | 42 | -0.189134 | -60.038 |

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
| w15 | 22 | -0.113539 | -15.743 |
| w16 | 23 | -0.021678 | 16.705 |
| w17 | 27 | -0.10192 | -8.219 |
| w18 | 36 | 0.076183 | 4.661 |
| w19 | 31 | 0.030986 | -16.436 |
| w20 | 33 | -0.070792 | -11.385 |
| w21 | 34 | -0.0304 | -7.964 |
| w22 | 24 | -0.078794 | 0.657 |
| w23 | 31 | 0.153374 | 22.413 |
| w24 | 33 | -0.013159 | 26.805 |
| w25 | 40 | 0.112103 | 32.556 |
| w26 | 32 | -0.033345 | 21.342 |
| w27 | 28 | -0.01379 | 34.274 |
| w28 | 37 | 0.053687 | -2.082 |
| w29 | 31 | 0.070057 | 24.302 |
| w30 | 31 | 0.119499 | -0.714 |
| w31 | 38 | 0.035677 | -7.621 |
| w32 | 27 | -0.108624 | -5.879 |

- ATOMUSD: 18 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.12032 | -0.319 |
| w16 | 31 | -0.079738 | 16.846 |
| w17 | 23 | -0.076138 | -1.306 |
| w18 | 22 | 0.027054 | 12.806 |
| w19 | 39 | 0.009404 | -25.167 |
| w20 | 39 | -0.106559 | -13.334 |
| w21 | 41 | 0.106347 | -0.715 |
| w22 | 30 | 0.045873 | -7.149 |
| w23 | 40 | 0.12452 | -27.383 |
| w24 | 24 | -0.010587 | 17.79 |
| w25 | 35 | -0.031634 | -7.19 |
| w26 | 44 | 0.129676 | -46.729 |
| w27 | 26 | 0.009061 | 31.567 |
| w28 | 49 | 0.08826 | -11.365 |
| w29 | 45 | 0.216821 | 38.358 |
| w30 | 28 | 0.146696 | -26.73 |
| w31 | 35 | 0.00059 | 4.312 |
| w32 | 38 | 0.059093 | -30.721 |

- w12 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ATOMUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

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
| w15 | 31 | 0.084682 | 2.977 |
| w16 | 32 | -0.07012 | 8.222 |
| w17 | 20 | -0.080773 | -19.535 |
| w18 | 21 | -0.031883 | -3.041 |
| w19 | 34 | 0.118509 | 49.778 |
| w20 | 22 | 0.07151 | 3.795 |
| w21 | 37 | -0.001819 | -27.132 |
| w22 | 22 | 0.108443 | 13.789 |
| w23 | 35 | 0.185819 | 4.247 |
| w24 | 15 | 0.02063 | 5.257 |
| w25 | 12 | -0.015422 | -8.402 |
| w26 | 17 | 0.181574 | 51.152 |
| w27 | 23 | 0.032166 | 21.03 |
| w28 | 31 | -0.104373 | -18.95 |
| w29 | 12 | 0.062791 | 8.226 |
| w30 | 28 | 0.224094 | 244.93 |
| w31 | 38 | 0.063304 | 5.572 |
| w32 | 26 | -0.148608 | -5.769 |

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

23375 coin-days, 15437 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 367 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.5 % | 158 | 32.5 | 43.7 | 4545 | -0.017 % |
| choppy | 23.9 % | 219 | 22.0 | 25.5 | 3604 | 0.053 % |
| falling | 45.9 % | 178 | 61.0 | 60.2 | 7184 | 0.045 % |
| unknown | 0.7 % | 4 | 30.0 | 42.0 | 104 | -0.411 % |

**Agitation**: false changes 18 of 309 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.4 % | 169 | 64.0 | 61.4 | 6638 | 0.001 % |
| agitated | 32.1 % | 139 | 45.0 | 54.0 | 5189 | 0.039 % |
| unknown | 23.5 % | 193 | 19.0 | 28.5 | 3610 | 0.051 % |

**Regime**: false changes 51 of 578 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.6 % | 75 | 18.0 | 23.8 | 1064 | -0.054 % |
| rising agitated | 14.9 % | 89 | 30.0 | 39.1 | 2500 | -0.056 % |
| choppy calm | 11.4 % | 123 | 19.0 | 21.7 | 1563 | 0.011 % |
| choppy agitated | 6.9 % | 84 | 19.0 | 19.2 | 1167 | 0.085 % |
| falling calm | 25.4 % | 129 | 33.0 | 46.0 | 4011 | 0.012 % |
| falling agitated | 10.3 % | 77 | 31.0 | 31.3 | 1522 | 0.161 % |
| unknown | 23.5 % | 193 | 19.0 | 28.5 | 3610 | 0.051 % |
