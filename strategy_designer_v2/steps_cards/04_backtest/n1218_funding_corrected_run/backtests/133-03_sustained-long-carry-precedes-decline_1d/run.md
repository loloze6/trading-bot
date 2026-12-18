# Backtest of 133-03_sustained-long-carry-precedes-decline_1d

- Plan: `../../../../03_test_plan/n1218_funding_corrected_run/plans/133-03_sustained-long-carry-precedes-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 19 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | -0.059012 | -3.684 |
| w15 | 13 | 0.079141 | 8.278 |
| w16 | 16 | 0.039885 | 0.664 |
| w17 | 7 | -0.003909 | -0.761 |
| w18 | 11 | -0.098154 | -4.199 |
| w19 | 23 | 0.135903 | 7.32 |
| w20 | 28 | 0.048694 | -5.175 |
| w21 | 24 | -0.009977 | -0.844 |
| w22 | 7 | 0.028313 | -1.612 |
| w23 | 11 | 0.047861 | 2.216 |
| w24 | 10 | 0.038817 | 1.205 |
| w25 | 13 | -0.035651 | -5.159 |
| w26 | 6 | 0.262182 | 0.399 |
| w27 | 13 | -0.077257 | -12.047 |
| w28 | 10 | -0.035281 | -3.26 |
| w29 | 13 | 0.09821 | 1.63 |
| w30 | 22 | 0.072274 | 4.394 |
| w31 | 29 | 0.134359 | -2.313 |
| w32 | 53 | 0.249053 | 19.184 |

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

- ALGOUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 22 | 0.061344 | 1.568 |
| w17 | 8 | -0.056761 | -4.72 |
| w18 | 11 | -0.158368 | -15.818 |
| w19 | 6 | -0.050655 | -5.119 |
| w20 | 27 | 0.067611 | -0.672 |
| w21 | 23 | -0.014102 | -6.693 |
| w22 | 6 | 0.028068 | 1.038 |
| w23 | 12 | 0.076579 | -2.781 |
| w24 | 16 | -0.076081 | -9.291 |
| w25 | 12 | -0.044274 | -1.463 |
| w26 | 12 | 0.180619 | -0.049 |
| w27 | 27 | -0.148846 | -21.944 |
| w28 | 22 | -0.00138 | -7.695 |
| w29 | 24 | 0.091445 | 14.228 |
| w30 | 26 | 0.056462 | -10.562 |
| w31 | 19 | 0.018979 | -7.085 |
| w32 | 19 | 0.077428 | 6.064 |

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- w15 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_ALGOUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- XMRUSD: 18 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.087469 | 23.045 |
| w16 | 19 | -0.013049 | -15.85 |
| w17 | 12 | 0.03111 | -4.541 |
| w18 | 8 | 0.114076 | 4.544 |
| w19 | 21 | 0.063991 | 3.655 |
| w20 | 42 | 0.103939 | -1.185 |
| w21 | 28 | 0.007482 | -1.73 |
| w22 | 20 | 0.157703 | 20.632 |
| w23 | 23 | 0.044402 | 4.12 |
| w24 | 20 | 0.086501 | 11.44 |
| w25 | 20 | -0.008586 | 0.788 |
| w26 | 20 | 0.048509 | 9.822 |
| w27 | 20 | -0.065644 | -14.641 |
| w28 | 22 | 0.13825 | 18.282 |
| w29 | 18 | -0.069878 | -3.499 |
| w30 | 17 | -0.011267 | -0.232 |
| w31 | 11 | -0.052479 | -6.166 |
| w32 | 14 | -0.041983 | -8.873 |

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

- w14 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: krakenfutures_XMRUSD_funding_1h.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance
```

- LDOUSD: 11 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | 0.20568 | 36.518 |
| w23 | 15 | 0.160839 | 8.841 |
| w24 | 9 | -0.077319 | -10.644 |
| w25 | 14 | -0.013371 | -1.626 |
| w26 | 2 | 0.210416 | -0.84 |
| w27 | 6 | -0.085975 | -10.863 |
| w28 | 10 | -0.049636 | -2.997 |
| w29 | 15 | 0.140278 | 10.429 |
| w30 | 27 | 0.150106 | 1.605 |
| w31 | 31 | 0.059637 | -0.325 |
| w32 | 24 | -0.016652 | 6.04 |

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
| w17 | 13 | 0.026198 | 0.373 |
| w18 | 8 | -0.05696 | -1.788 |
| w19 | 16 | 0.059209 | -0.467 |
| w20 | 27 | 0.025054 | -7.983 |
| w21 | 22 | 0.003092 | -7.574 |
| w22 | 14 | 0.058167 | -0.601 |
| w23 | 9 | 0.035409 | 2.049 |
| w24 | 13 | -0.104297 | -14.69 |
| w25 | 10 | -0.021337 | 2.019 |
| w26 | 2 | 0.167945 | -3.169 |
| w27 | 13 | -0.07036 | -14.233 |
| w28 | 13 | 0.020282 | -5.735 |
| w29 | 19 | 0.142348 | 10.865 |
| w30 | 22 | 0.160768 | 45.773 |
| w31 | 10 | 0.04351 | -18.485 |
| w32 | 34 | 0.08023 | -0.053 |

- DOGEUSD: 17 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 25 | 0.06133 | -34.153 |
| w17 | 9 | -0.038127 | -2.831 |
| w18 | 12 | -0.012006 | -0.794 |
| w19 | 21 | -0.012239 | -4.602 |
| w20 | 25 | 0.067278 | -0.62 |
| w21 | 20 | -0.085989 | -7.328 |
| w22 | 11 | 0.021827 | 0.62 |
| w23 | 17 | 0.0686 | 3.356 |
| w24 | 18 | -0.03654 | -13.67 |
| w25 | 12 | -0.073427 | -11.803 |
| w26 | 9 | 0.159194 | 2.408 |
| w27 | 11 | -0.129439 | -27.998 |
| w28 | 16 | -0.007341 | -5.442 |
| w29 | 11 | 0.078402 | 9.37 |
| w30 | 17 | 0.048782 | -2.037 |
| w31 | 20 | 0.037201 | 4.732 |
| w32 | 38 | -0.001576 | 0.477 |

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
| w22 | 18 | 0.118127 | 14.669 |
| w23 | 28 | 0.201036 | 14.138 |
| w24 | 28 | -0.168759 | -32.387 |
| w25 | 15 | -0.093268 | -11.6 |
| w26 | 13 | 0.120377 | 2.826 |
| w27 | 16 | -0.072571 | -5.179 |
| w28 | 34 | 0.096018 | -3.792 |
| w29 | 43 | 0.131678 | 15.888 |
| w30 | 29 | -0.043797 | -8.457 |
| w31 | 21 | 0.030024 | -9.946 |
| w32 | 46 | 0.021607 | 21.435 |

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 32 | 0.000203 | -29.328 |
| w21 | 25 | 0.040666 | -17.629 |
| w22 | 11 | 0.210901 | 15.537 |
| w23 | 25 | 0.124456 | 2.106 |
| w24 | 17 | -0.216583 | -31.052 |
| w25 | 12 | -0.067603 | -5.787 |
| w26 | 15 | 0.040272 | -3.754 |
| w27 | 23 | 0.042122 | 16.297 |
| w28 | 22 | 0.127465 | -0.791 |
| w29 | 25 | 0.064531 | 8.267 |
| w30 | 27 | -0.114171 | -24.955 |
| w31 | 26 | -0.036448 | -19.308 |
| w32 | 45 | 0.07998 | 1.324 |

- ADAUSD: 19 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 97 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 19 | 0.242177 | 33.896 |
| w15 | 11 | -0.035903 | -3.106 |
| w16 | 15 | -0.084565 | -16.964 |
| w17 | 8 | -0.138127 | -11.73 |
| w18 | 8 | -0.023983 | -1.168 |
| w19 | 27 | 0.085451 | 0.038 |
| w20 | 34 | 0.128157 | 6.998 |
| w21 | 33 | 0.148018 | 2.032 |
| w22 | 16 | 0.157728 | 9.647 |
| w23 | 17 | 0.119495 | 7.632 |
| w24 | 26 | -0.112597 | -22.214 |
| w25 | 10 | 0.035149 | 4.233 |
| w26 | 6 | 0.211146 | 2.54 |
| w27 | 17 | -0.103067 | -22.933 |
| w28 | 25 | 0.013281 | 7.799 |
| w29 | 19 | 0.058617 | 3.051 |
| w30 | 21 | -0.039623 | -9.748 |
| w31 | 40 | 0.036987 | -11.496 |
| w32 | 38 | 0.082952 | -6.223 |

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
| w15 | 18 | -0.106132 | -11.535 |
| w16 | 23 | 0.052958 | 2.827 |
| w17 | 18 | 0.02268 | 3.691 |
| w18 | 9 | -0.102577 | -10.408 |
| w19 | 16 | 0.021063 | -3.813 |
| w20 | 19 | 0.036456 | -2.969 |
| w21 | 18 | 0.057343 | -7.967 |
| w22 | 29 | 0.116862 | 33.054 |
| w23 | 32 | 0.059586 | 13.031 |
| w24 | 34 | 0.01464 | 18.139 |
| w25 | 31 | 0.173099 | 16.843 |
| w26 | 32 | -0.027317 | 15.558 |
| w27 | 36 | -0.013069 | 22.141 |
| w28 | 25 | 0.135167 | 8.626 |
| w29 | 30 | 0.079883 | 5.855 |
| w30 | 34 | 0.122748 | -3.118 |
| w31 | 33 | -0.070018 | 3.093 |
| w32 | 35 | -0.01707 | 1.725 |

- ATOMUSD: 18 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | -0.006937 | 5.247 |
| w16 | 22 | -0.061675 | -18.711 |
| w17 | 8 | -0.105667 | -9.672 |
| w18 | 9 | -0.033212 | -3.699 |
| w19 | 28 | 0.046978 | -2.09 |
| w20 | 18 | -0.037891 | -15.471 |
| w21 | 23 | -0.026116 | -8.796 |
| w22 | 36 | 0.081408 | 7.318 |
| w23 | 27 | 0.21081 | -3.858 |
| w24 | 20 | -0.081169 | 0.445 |
| w25 | 15 | 0.058695 | 4.228 |
| w26 | 26 | 0.185522 | -4.637 |
| w27 | 26 | 0.002219 | 9.735 |
| w28 | 25 | 0.162759 | 2.389 |
| w29 | 29 | 0.21511 | 24.638 |
| w30 | 21 | 0.13938 | -15.138 |
| w31 | 11 | -0.012315 | -7.223 |
| w32 | 13 | 0.071028 | -8.19 |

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
| w15 | 9 | 0.040491 | 1.701 |
| w16 | 14 | -0.003215 | -4.345 |
| w17 | 9 | -0.023379 | -1.1 |
| w18 | 11 | -0.033475 | -1.536 |
| w19 | 12 | 0.194076 | 19.374 |
| w20 | 19 | 0.137779 | 7.145 |
| w21 | 26 | -0.054037 | -5.704 |
| w22 | 13 | 0.092412 | 7.13 |
| w23 | 7 | 0.101273 | 2.086 |
| w24 | 9 | 0.103948 | 5.163 |
| w25 | 14 | 0.053892 | 5.321 |
| w26 | 9 | 0.233628 | 13.631 |
| w27 | 11 | -0.032114 | -16.692 |
| w28 | 10 | -0.061891 | -10.913 |
| w29 | 7 | 0.002819 | 0.419 |
| w30 | 18 | -0.052174 | 52.446 |
| w31 | 35 | 0.076998 | 3.953 |
| w32 | 33 | -0.107987 | 16.954 |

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

23741 coin-days, 22934 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 372 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.0 % | 161 | 33.0 | 44.3 | 6773 | -0.015 % |
| choppy | 23.7 % | 222 | 22.0 | 25.4 | 5466 | -0.022 % |
| falling | 45.6 % | 180 | 61.0 | 60.1 | 10529 | 0.023 % |
| unknown | 0.7 % | 4 | 30.0 | 42.0 | 166 | -0.174 % |

**Agitation**: false changes 18 of 314 changes (6 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.0 % | 170 | 64.0 | 61.4 | 10014 | 0.002 % |
| agitated | 32.2 % | 142 | 45.0 | 53.8 | 7376 | 0.005 % |
| unknown | 23.8 % | 197 | 19.0 | 28.7 | 5544 | -0.013 % |

**Regime**: false changes 51 of 586 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.6 % | 76 | 18.0 | 23.7 | 1665 | 0.002 % |
| rising agitated | 15.0 % | 91 | 30.0 | 39.1 | 3392 | -0.021 % |
| choppy calm | 11.3 % | 124 | 19.0 | 21.7 | 2587 | -0.040 % |
| choppy agitated | 6.9 % | 85 | 19.0 | 19.1 | 1591 | -0.017 % |
| falling calm | 25.1 % | 130 | 33.0 | 45.8 | 5762 | 0.021 % |
| falling agitated | 10.3 % | 78 | 31.0 | 31.4 | 2393 | 0.057 % |
| unknown | 23.8 % | 197 | 19.0 | 28.7 | 5544 | -0.013 % |
