# Backtest of 133-05_negative-funding-precedes-rise_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-05_negative-funding-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 19 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.198817 | 10.987 |
| w18 | 4 | 0.108904 | 4.656 |
| w19 | 27 | 0.092082 | 5.767 |
| w20 | 28 | 0.016328 | -11.319 |
| w21 | 18 | 0.056794 | 4.737 |
| w22 | 2 | 0.02261 | 1.356 |
| w23 | 3 | 0.012792 | 0.828 |
| w24 | 2 | -0.091323 | -0.691 |
| w25 | 0 | -0.014561 | 0.0 |
| w26 | 0 | -0.156777 | 0.0 |
| w27 | 2 | 0.010466 | 1.432 |
| w28 | 8 | -0.026658 | -1.712 |
| w29 | 3 | -0.086288 | 13.29 |
| w30 | 23 | 0.140129 | 1.372 |
| w31 | 51 | -0.112173 | -29.725 |
| w32 | 43 | -0.029188 | -6.767 |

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

- ALGOUSD: 18 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | 0.13498 | 0.0 |
| w17 | 2 | 0.237377 | 2.803 |
| w18 | 2 | 0.012367 | -0.489 |
| w19 | 4 | 0.005952 | -1.169 |
| w20 | 29 | -0.048572 | 3.212 |
| w21 | 15 | -0.030694 | -21.371 |
| w22 | 2 | 0.039244 | 2.912 |
| w23 | 10 | 0.058016 | 0.891 |
| w24 | 10 | -0.08746 | 13.739 |
| w25 | 1 | -0.081147 | -7.049 |
| w26 | 9 | 0.089968 | 19.619 |
| w27 | 15 | 0.038832 | 36.195 |
| w28 | 24 | -0.04752 | -25.234 |
| w29 | 20 | 0.091233 | 52.371 |
| w30 | 26 | 0.157255 | -6.344 |
| w31 | 60 | 0.129113 | -13.788 |
| w32 | 38 | -0.062649 | -15.614 |

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- XMRUSD: 19 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 1 | -0.040351 | -2.058 |
| w15 | 26 | 0.03585 | 15.59 |
| w16 | 1 | -0.070201 | -0.215 |
| w17 | 6 | 0.166846 | 35.577 |
| w18 | 2 | 0.030998 | 0.317 |
| w19 | 30 | 0.129418 | 7.76 |
| w20 | 43 | 0.038164 | -15.108 |
| w21 | 36 | 0.124665 | 23.31 |
| w22 | 19 | 0.191267 | 30.021 |
| w23 | 22 | 0.024186 | -16.9 |
| w24 | 11 | 0.003592 | 3.002 |
| w25 | 6 | 0.078759 | -4.426 |
| w26 | 20 | -0.082759 | -6.66 |
| w27 | 8 | 0.008754 | 10.012 |
| w28 | 11 | 0.060246 | 13.684 |
| w29 | 5 | 0.107565 | 6.597 |
| w30 | 7 | -0.032094 | -2.033 |
| w31 | 14 | 0.149022 | 0.967 |
| w32 | 9 | 0.002063 | 12.106 |

- w5 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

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

- LDOUSD: 11 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | 0.203891 | 34.713 |
| w23 | 13 | 0.052522 | 5.096 |
| w24 | 0 | 0.025368 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.070507 | 0.161 |
| w27 | 1 | -0.133976 | -0.882 |
| w28 | 5 | 0.008743 | -0.31 |
| w29 | 11 | 0.062368 | 23.547 |
| w30 | 23 | 0.175867 | 0.749 |
| w31 | 37 | -0.020278 | -20.263 |
| w32 | 48 | -0.023959 | 17.748 |

- w21 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_LDOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.348476 | 24.508 |
| w18 | 0 | -0.064062 | 0.0 |
| w19 | 17 | 0.048529 | 2.279 |
| w20 | 22 | -0.047462 | 2.268 |
| w21 | 17 | -0.061624 | -33.471 |
| w22 | 4 | 0.127713 | 2.311 |
| w23 | 5 | 0.037953 | 4.643 |
| w24 | 4 | -0.034148 | 1.217 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.303855 | 1.49 |
| w27 | 10 | -0.016237 | 1.842 |
| w28 | 21 | 0.008843 | 0.757 |
| w29 | 18 | 0.151711 | 26.804 |
| w30 | 28 | 0.31823 | 52.809 |
| w31 | 52 | 0.109907 | -17.746 |
| w32 | 47 | -0.092739 | -20.095 |

- DOGEUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 5 | -0.087227 | -4.415 |
| w17 | 8 | 0.246948 | 16.039 |
| w18 | 5 | -0.018261 | -3.937 |
| w19 | 27 | 0.103441 | 27.631 |
| w20 | 23 | -0.013327 | -3.809 |
| w21 | 16 | 0.199025 | 11.281 |
| w22 | 2 | 0.008882 | 2.57 |
| w23 | 16 | -0.067313 | -9.272 |
| w24 | 6 | -0.050053 | 3.978 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.147317 | 5.5 |
| w27 | 3 | -0.059785 | 0.115 |
| w28 | 23 | 0.090892 | 5.391 |
| w29 | 4 | 0.014827 | 38.935 |
| w30 | 15 | 0.112483 | -7.52 |
| w31 | 31 | 0.164025 | -5.698 |
| w32 | 29 | -0.087619 | -17.194 |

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
| w22 | 12 | 0.098332 | 19.923 |
| w23 | 21 | 0.085711 | -6.531 |
| w24 | 17 | -0.073454 | -6.936 |
| w25 | 0 | -0.015112 | 0.0 |
| w26 | 11 | 0.086296 | 17.97 |
| w27 | 7 | -0.068651 | -5.257 |
| w28 | 34 | 0.050037 | 7.472 |
| w29 | 34 | -0.002454 | 18.876 |
| w30 | 23 | 0.021177 | -21.431 |
| w31 | 56 | -0.008024 | -24.018 |
| w32 | 32 | 0.012178 | 41.6 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 41 | -0.080183 | -41.611 |
| w21 | 47 | 0.003791 | -22.95 |
| w22 | 8 | 5.1e-05 | 7.548 |
| w23 | 17 | 0.024197 | -23.007 |
| w24 | 9 | -0.097939 | -10.29 |
| w25 | 0 | 0.042834 | 0.0 |
| w26 | 19 | -0.064084 | -18.163 |
| w27 | 22 | 0.016359 | 21.655 |
| w28 | 36 | 0.059514 | 3.118 |
| w29 | 18 | -0.019712 | 19.57 |
| w30 | 33 | 0.009621 | -25.404 |
| w31 | 44 | 0.102289 | -35.684 |
| w32 | 42 | 0.008165 | -9.024 |

- ADAUSD: 19 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | 0.124571 | 18.916 |
| w15 | 0 | 0.040586 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.219209 | 13.167 |
| w18 | 0 | -0.056875 | 0.0 |
| w19 | 26 | -0.028239 | -13.708 |
| w20 | 30 | 0.052705 | -9.159 |
| w21 | 24 | 0.052186 | -16.521 |
| w22 | 6 | 0.014969 | 21.052 |
| w23 | 23 | 0.055781 | 7.178 |
| w24 | 12 | -0.044878 | 27.19 |
| w25 | 0 | -0.029615 | 0.0 |
| w26 | 4 | 0.102133 | 17.929 |
| w27 | 5 | 0.016241 | 7.934 |
| w28 | 24 | 0.001152 | -19.64 |
| w29 | 21 | -0.023403 | 3.967 |
| w30 | 14 | 0.070043 | -14.228 |
| w31 | 59 | 0.01231 | -11.578 |
| w32 | 43 | -0.148163 | -59.869 |

- w10 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ADAUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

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

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 5 | -0.196938 | -21.618 |
| w16 | 10 | 0.032707 | 0.169 |
| w17 | 13 | 0.158177 | 6.321 |
| w18 | 4 | -0.052157 | 2.809 |
| w19 | 23 | 0.061665 | -15.615 |
| w20 | 47 | -0.007656 | -9.458 |
| w21 | 49 | 0.067519 | -3.832 |
| w22 | 25 | -0.056388 | -3.488 |
| w23 | 49 | 0.19955 | 31.822 |
| w24 | 27 | 0.001874 | 40.291 |
| w25 | 18 | 0.043766 | 29.036 |
| w26 | 24 | 0.003465 | 8.189 |
| w27 | 21 | -0.016427 | 15.535 |
| w28 | 30 | 0.07282 | 8.861 |
| w29 | 22 | 0.054388 | 24.367 |
| w30 | 36 | 0.059108 | -4.821 |
| w31 | 34 | 0.051817 | 6.6 |
| w32 | 35 | -0.089038 | -15.667 |

- ATOMUSD: 19 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.021682 | 0.945 |
| w15 | 1 | 0.011782 | 0.236 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.250554 | 4.399 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.107871 | -23.913 |
| w20 | 43 | -0.09178 | -2.943 |
| w21 | 39 | 0.173925 | 8.824 |
| w22 | 24 | 0.107414 | -2.799 |
| w23 | 36 | 0.190522 | -23.64 |
| w24 | 28 | -0.029535 | 24.704 |
| w25 | 1 | -0.057007 | -1.111 |
| w26 | 27 | 0.112274 | -37.853 |
| w27 | 20 | 0.001845 | 42.39 |
| w28 | 44 | 0.078622 | -18.159 |
| w29 | 50 | 0.230985 | 44.513 |
| w30 | 44 | 0.066162 | -43.832 |
| w31 | 56 | -0.03776 | -9.245 |
| w32 | 63 | 0.020378 | -37.645 |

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

- ZECUSD: 19 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | 0.024494 | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.274472 | 1.694 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | -0.087639 | 29.628 |
| w20 | 20 | 0.072092 | 19.611 |
| w21 | 19 | 0.03741 | -15.244 |
| w22 | 4 | 0.068986 | 9.101 |
| w23 | 10 | 0.051401 | 16.804 |
| w24 | 7 | -0.013223 | 3.539 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.058044 | 21.051 |
| w27 | 6 | -0.024548 | 15.053 |
| w28 | 19 | -0.053371 | -10.275 |
| w29 | 10 | -0.043877 | -9.315 |
| w30 | 24 | -0.063906 | 83.129 |
| w31 | 40 | 0.038972 | 3.533 |
| w32 | 26 | -0.053141 | 5.251 |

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


## The regime (common/regime.md, A regime's measures)

24232 coin-days, 8250 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 381 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.4 % | 166 | 33.0 | 44.4 | 1342 | 0.052 % |
| choppy | 23.9 % | 228 | 22.0 | 25.4 | 1605 | 0.045 % |
| falling | 45.0 % | 182 | 61.0 | 59.8 | 5199 | 0.086 % |
| unknown | 0.7 % | 4 | 30.0 | 42.0 | 104 | -0.356 % |

**Agitation**: false changes 19 of 321 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.6 % | 173 | 64.0 | 61.1 | 4249 | 0.038 % |
| agitated | 31.9 % | 144 | 45.0 | 53.6 | 2007 | 0.106 % |
| unknown | 24.5 % | 203 | 19.0 | 29.2 | 1994 | 0.090 % |

**Regime**: false changes 53 of 597 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.0 % | 79 | 18.0 | 24.5 | 471 | 0.041 % |
| rising agitated | 14.8 % | 94 | 29.0 | 38.2 | 551 | -0.077 % |
| choppy calm | 11.1 % | 124 | 19.0 | 21.7 | 784 | -0.005 % |
| choppy agitated | 6.9 % | 88 | 19.0 | 19.1 | 458 | 0.057 % |
| falling calm | 24.6 % | 130 | 33.0 | 45.8 | 2994 | 0.049 % |
| falling agitated | 10.1 % | 78 | 31.0 | 31.4 | 998 | 0.230 % |
| unknown | 24.5 % | 203 | 19.0 | 29.2 | 1994 | 0.090 % |
