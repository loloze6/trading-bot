# Backtest of 133-01.c1_agitated-market-yield-shift-40-days_1d

- Plan: `../../../../03_test_plan/n1218_yields_run/plans/133-01.c1_agitated-market-yield-shift-40-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 27 | 0.100778 | -67.537 |
| w6 | 26 | -0.15532 | -93.25 |
| w7 | 7 | 0.047847 | 13.787 |
| w8 | 2 | -0.088168 | 18.718 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.023923 | 7.984 |
| w11 | 3 | 0.072777 | 5.504 |
| w12 | 7 | 0.117137 | -5.405 |
| w13 | 2 | 0.049356 | 15.98 |
| w14 | 3 | -0.041172 | 0.237 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | 0.139961 | -12.437 |
| w17 | 10 | 0.100061 | 38.276 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | 0.10155 | 12.772 |
| w21 | 4 | -0.072341 | 3.223 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.003741 | 45.667 |
| w26 | 15 | -0.01052 | -4.785 |
| w27 | 10 | 0.012599 | 29.45 |
| w28 | 6 | 0.009681 | 20.044 |
| w29 | 4 | -0.039564 | 13.811 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.0286 | 11.95 |
| w32 | 7 | -0.024098 | 37.865 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w2 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w3 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w4 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.04075 | 0.414 |
| w16 | 4 | 0.086507 | 4.96 |
| w17 | 11 | 0.009254 | 82.036 |
| w18 | 6 | 0.103773 | -3.334 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.078674 | 3.924 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -1.171 |
| w25 | 16 | -0.032649 | -11.67 |
| w26 | 6 | -0.08718 | 14.361 |
| w27 | 4 | 0.03319 | -13.858 |
| w28 | 8 | 0.004869 | 8.039 |
| w29 | 2 | -0.014745 | -1.346 |
| w30 | 5 | 0.010337 | -15.291 |
| w31 | 3 | 0.246475 | -1.382 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.031263 | 2.238 |
| w11 | 2 | -0.093811 | -23.218 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.132971 | -20.875 |
| w14 | 2 | -0.0636 | 1.525 |
| w15 | 9 | -0.146444 | 0.861 |
| w16 | 10 | 0.072549 | -12.76 |
| w17 | 9 | 0.023469 | 47.473 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.079891 | -10.018 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.05628 | -6.443 |
| w26 | 13 | 0.033149 | -1.132 |
| w27 | 10 | -0.128956 | 17.369 |
| w28 | 7 | -0.065198 | 5.336 |
| w29 | 3 | -0.169099 | 12.354 |
| w30 | 13 | -0.142757 | 18.584 |
| w31 | 15 | -0.101757 | -0.935 |
| w32 | 7 | 0.115052 | -38.357 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.054188 | -0.291 |
| w23 | 2 | -0.170615 | 2.878 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.018782 | -14.864 |
| w26 | 7 | 0.03012 | -4.458 |
| w27 | 4 | 0.066028 | 17.65 |
| w28 | 7 | -0.027652 | -18.724 |
| w29 | 5 | -0.0527 | 15.794 |
| w30 | 3 | -0.115627 | -24.933 |
| w31 | 3 | 0.202343 | -5.581 |
| w32 | 4 | 0.12898 | 2.808 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.069345 | -6.985 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.010302 | 1.878 |
| w23 | 2 | -0.204024 | 4.075 |
| w24 | 3 | -0.031777 | 6.365 |
| w25 | 10 | -0.046731 | 15.67 |
| w26 | 14 | -0.003849 | 13.948 |
| w27 | 2 | 0.086205 | 2.196 |
| w28 | 4 | -0.108127 | 17.956 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.066264 | 19.789 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.044948 | -12.954 |
| w21 | 5 | 0.031359 | 0.973 |
| w22 | 12 | 0.009907 | -9.99 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.170019 | -66.339 |
| w26 | 12 | 0.009269 | 4.229 |
| w27 | 10 | -0.035904 | 21.023 |
| w28 | 12 | -0.043942 | 13.237 |
| w29 | 4 | 0.053257 | 5.725 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | 0.023664 | 5.019 |
| w15 | 4 | -0.091779 | 0.424 |
| w16 | 10 | 0.190217 | -19.617 |
| w17 | 12 | -0.004224 | 102.584 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | 0.082413 | -0.642 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.013344 | -12.078 |
| w26 | 8 | -0.040134 | 5.44 |
| w27 | 3 | -0.003491 | -10.42 |
| w28 | 9 | -0.036734 | 6.73 |
| w29 | 2 | 0.017669 | -2.585 |
| w30 | 3 | -0.102573 | -5.461 |
| w31 | 3 | 0.198588 | -6.29 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.008179 | 6.465 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.069878 | -1.28 |
| w23 | 2 | -0.132474 | 5.372 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.019968 | -0.005 |
| w26 | 9 | -0.091469 | 12.684 |
| w27 | 2 | 0.060974 | 1.242 |
| w28 | 7 | -0.046914 | 12.244 |
| w29 | 2 | -0.083944 | -2.563 |
| w30 | 6 | -0.202104 | 5.104 |
| w31 | 4 | 0.135721 | -3.984 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 19 | 0.025636 | 13.342 |
| w26 | 8 | -0.044882 | 6.739 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.032379 | -16.382 |
| w29 | 3 | -0.006179 | -3.243 |
| w30 | 2 | -0.030614 | -11.229 |
| w31 | 3 | 0.080255 | -6.69 |
| w32 | 2 | 0.089343 | -0.226 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.069814 | -3.017 |
| w21 | 3 | -0.034081 | 7.829 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.104523 | -7.153 |
| w26 | 12 | 0.121563 | 9.543 |
| w27 | 8 | -0.01883 | -2.287 |
| w28 | 10 | 0.044192 | 1.445 |
| w29 | 4 | -0.029557 | -1.61 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.169241 | 2.943 |
| w21 | 5 | 0.039909 | 3.421 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.16415 | 15.832 |
| w26 | 9 | -0.00782 | -4.127 |
| w27 | 19 | 0.096835 | -35.729 |
| w28 | 7 | 0.008298 | 12.837 |
| w29 | 4 | -0.031693 | 44.232 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.003278 | -3.836 |
| w32 | 2 | -0.010713 | 22.569 |

- LTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 13 | 0.008945 | -21.194 |
| w6 | 11 | 0.049107 | -14.464 |
| w7 | 7 | 0.083235 | 13.106 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.122623 | 48.271 |
| w11 | 12 | -0.137021 | -5.506 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.027613 | 9.338 |
| w14 | 3 | -0.080859 | -1.444 |
| w15 | 15 | -0.01062 | 17.202 |
| w16 | 12 | 0.069589 | -10.266 |
| w17 | 11 | 0.0701 | 39.659 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | -0.049343 | -7.046 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.07359 | -5.859 |
| w24 | 4 | 0.100671 | -0.853 |
| w25 | 7 | 0.116549 | 14.564 |
| w26 | 10 | 0.01219 | 7.83 |
| w27 | 7 | -0.065052 | -0.529 |
| w28 | 6 | -0.166284 | 5.627 |
| w29 | 2 | 0.042595 | 0.43 |
| w30 | 5 | -0.001672 | -6.547 |
| w31 | 2 | 0.085111 | -9.821 |
| w32 | 0 | None | 0.0 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w2 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w3 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- w4 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```


## The regime (common/regime.md, A regime's measures)

24966 coin-days, 10470 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 56 of 371 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.1 % | 159 | 36.0 | 47.2 | 4486 | -0.023 % |
| choppy | 21.9 % | 224 | 22.0 | 24.4 | 1950 | -0.015 % |
| falling | 48.0 % | 193 | 61.0 | 62.2 | 4034 | 0.095 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 40 of 382 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.8 % | 198 | 57.5 | 59.0 | 444 | -0.069 % |
| agitated | 33.7 % | 161 | 41.0 | 52.2 | 8256 | 0.034 % |
| unknown | 19.5 % | 228 | 19.0 | 21.4 | 1770 | 0.005 % |

**Regime**: false changes 74 of 672 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.5 % | 82 | 18.0 | 25.7 | 63 | -0.800 % |
| rising agitated | 16.2 % | 99 | 30.0 | 40.8 | 3975 | -0.010 % |
| choppy calm | 11.1 % | 129 | 19.0 | 21.5 | 69 | -0.170 % |
| choppy agitated | 6.4 % | 83 | 19.0 | 19.2 | 1542 | 0.022 % |
| falling calm | 27.3 % | 165 | 28.0 | 41.3 | 312 | 0.101 % |
| falling agitated | 11.1 % | 91 | 24.0 | 30.5 | 2739 | 0.104 % |
| unknown | 19.5 % | 228 | 19.0 | 21.4 | 1770 | 0.005 % |
