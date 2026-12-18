# Backtest of 133-02.c1_two-year-yield-fall-3-day_1d

- Plan: `../../../../03_test_plan/n1218_yields_run/plans/133-02.c1_two-year-yield-fall-3-day_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 51 | 0.100778 | 14.989 |
| w6 | 53 | -0.15532 | -67.943 |
| w7 | 47 | 0.047847 | 19.193 |
| w8 | 65 | 0.033283 | 11.127 |
| w9 | 63 | 0.008615 | 18.263 |
| w10 | 66 | 0.155389 | 67.086 |
| w11 | 51 | 0.138203 | 111.655 |
| w12 | 61 | 0.020408 | -0.671 |
| w13 | 40 | -0.068547 | -34.957 |
| w14 | 22 | -0.026455 | 3.932 |
| w15 | 35 | -0.035604 | -2.165 |
| w16 | 43 | 0.148859 | 10.309 |
| w17 | 51 | 0.111297 | 37.765 |
| w18 | 46 | -0.045669 | -15.715 |
| w19 | 33 | -0.051962 | -3.386 |
| w20 | 69 | 0.227324 | 117.983 |
| w21 | 57 | 0.021353 | 12.481 |
| w22 | 47 | 0.10372 | 22.864 |
| w23 | 56 | -0.144492 | -23.782 |
| w24 | 64 | -0.028823 | 9.548 |
| w25 | 62 | 0.003741 | -20.139 |
| w26 | 64 | 0.026784 | -4.018 |
| w27 | 50 | -0.010027 | -27.081 |
| w28 | 56 | -0.055896 | -13.138 |
| w29 | 69 | -0.032415 | -5.736 |
| w30 | 65 | 0.07548 | 11.415 |
| w31 | 51 | 0.056317 | 19.701 |
| w32 | 63 | 0.178685 | 39.8 |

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

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 28 | -0.023343 | -1.881 |
| w16 | 40 | 0.155536 | 19.392 |
| w17 | 53 | 0.001678 | -2.184 |
| w18 | 42 | 0.108513 | 3.995 |
| w19 | 25 | -0.029805 | 31.679 |
| w20 | 66 | 0.037665 | 10.909 |
| w21 | 54 | 0.023365 | 6.405 |
| w22 | 44 | 0.015506 | 1.719 |
| w23 | 53 | -0.060424 | 1.359 |
| w24 | 59 | -0.007222 | 6.422 |
| w25 | 60 | -0.032649 | -11.928 |
| w26 | 61 | 0.026385 | -35.149 |
| w27 | 48 | -0.03103 | -23.951 |
| w28 | 55 | 0.004869 | -6.765 |
| w29 | 61 | 0.002063 | -0.164 |
| w30 | 68 | -0.060467 | -19.35 |
| w31 | 51 | 0.103342 | 18.109 |
| w32 | 64 | 0.026846 | -0.15 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 50 | -0.008181 | 4.323 |
| w8 | 64 | -0.003263 | 9.806 |
| w9 | 62 | -0.035707 | -4.596 |
| w10 | 66 | 0.228779 | 74.579 |
| w11 | 51 | 0.234153 | 63.287 |
| w12 | 65 | 0.030017 | 2.617 |
| w13 | 39 | -0.07933 | 19.486 |
| w14 | 22 | -0.036455 | 1.945 |
| w15 | 28 | -0.158571 | -8.325 |
| w16 | 42 | 0.084398 | 4.007 |
| w17 | 52 | 0.042364 | 15.351 |
| w18 | 46 | 0.086679 | 2.917 |
| w19 | 33 | 0.100098 | -10.718 |
| w20 | 63 | 0.169756 | 70.27 |
| w21 | 54 | 0.028311 | 14.491 |
| w22 | 45 | 0.096658 | 23.473 |
| w23 | 53 | -0.068812 | -3.131 |
| w24 | 61 | -0.110974 | -21.519 |
| w25 | 61 | -0.08821 | -28.799 |
| w26 | 61 | 0.098162 | 46.782 |
| w27 | 50 | -0.130121 | -48.939 |
| w28 | 56 | -0.065198 | -14.749 |
| w29 | 62 | -0.105262 | -18.502 |
| w30 | 66 | -0.205375 | -26.121 |
| w31 | 50 | -0.109303 | -29.239 |
| w32 | 62 | 0.128672 | 5.155 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 52 | -0.048116 | -13.24 |
| w22 | 43 | 0.078781 | 38.967 |
| w23 | 52 | -0.155955 | -22.091 |
| w24 | 62 | 0.051349 | 30.486 |
| w25 | 56 | 0.015503 | 7.649 |
| w26 | 58 | 0.011087 | -8.002 |
| w27 | 46 | 0.006699 | -6.823 |
| w28 | 55 | -0.060114 | -21.678 |
| w29 | 63 | -0.091184 | -19.274 |
| w30 | 65 | -0.03473 | -13.929 |
| w31 | 49 | 0.082595 | 15.637 |
| w32 | 63 | 0.001715 | -35.189 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 62 | 0.124235 | 51.71 |
| w21 | 54 | 0.040581 | 20.591 |
| w22 | 44 | 0.032224 | 5.454 |
| w23 | 52 | -0.085209 | -13.644 |
| w24 | 62 | 0.000626 | 13.344 |
| w25 | 58 | -0.046731 | -23.289 |
| w26 | 61 | 0.028233 | -16.138 |
| w27 | 48 | 0.006284 | -9.389 |
| w28 | 55 | -0.052227 | -19.736 |
| w29 | 62 | -0.008643 | -5.312 |
| w30 | 65 | -0.042712 | -19.166 |
| w31 | 52 | 0.079718 | 14.334 |
| w32 | 64 | 0.048513 | 18.446 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 51 | 0.077305 | 17.94 |
| w18 | 43 | -0.039312 | 4.817 |
| w19 | 31 | -0.067734 | -16.976 |
| w20 | 66 | 0.041729 | 24.034 |
| w21 | 53 | 0.023619 | -25.503 |
| w22 | 45 | 0.152983 | 56.868 |
| w23 | 53 | -0.048827 | -0.198 |
| w24 | 62 | -0.033053 | 1.308 |
| w25 | 61 | -0.009811 | -38.477 |
| w26 | 61 | 0.009269 | -12.419 |
| w27 | 50 | -0.135483 | -54.876 |
| w28 | 55 | -0.077002 | -19.394 |
| w29 | 64 | -0.03956 | -13.258 |
| w30 | 65 | 0.035391 | -0.682 |
| w31 | 52 | 0.059345 | 16.345 |
| w32 | 60 | 0.118428 | 39.314 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 40 | -0.112006 | -4.16 |
| w14 | 22 | 0.063614 | 7.979 |
| w15 | 30 | -0.122688 | -9.858 |
| w16 | 41 | 0.188209 | 19.92 |
| w17 | 54 | -0.004788 | 2.76 |
| w18 | 46 | -0.020734 | 21.37 |
| w19 | 33 | -0.07102 | 3.212 |
| w20 | 65 | 0.134625 | 44.514 |
| w21 | 59 | -0.026818 | 2.59 |
| w22 | 47 | 0.106025 | 28.367 |
| w23 | 53 | -0.04911 | 1.44 |
| w24 | 63 | 0.003251 | 41.272 |
| w25 | 59 | -0.024764 | -10.828 |
| w26 | 61 | 0.023565 | -13.972 |
| w27 | 52 | -0.085619 | -42.572 |
| w28 | 54 | -0.036734 | 3.706 |
| w29 | 60 | 0.008065 | 5.387 |
| w30 | 65 | 0.037107 | -1.507 |
| w31 | 49 | 0.073564 | 18.012 |
| w32 | 63 | 0.06236 | 16.69 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 31 | -0.05425 | 23.679 |
| w20 | 63 | 0.144174 | 66.276 |
| w21 | 56 | -0.044247 | 1.118 |
| w22 | 43 | -0.050015 | -29.361 |
| w23 | 52 | -0.147116 | -15.165 |
| w24 | 62 | 0.078934 | 25.589 |
| w25 | 57 | -0.07683 | -24.141 |
| w26 | 61 | 0.016312 | -21.528 |
| w27 | 50 | -0.007881 | -18.49 |
| w28 | 55 | -0.046914 | -17.79 |
| w29 | 60 | -0.006457 | -5.554 |
| w30 | 64 | -0.125961 | -39.284 |
| w31 | 52 | 0.09574 | 19.272 |
| w32 | 62 | 0.026094 | -7.379 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 61 | 0.103823 | 62.871 |
| w25 | 58 | 0.025636 | -16.028 |
| w26 | 59 | 0.0064 | -14.303 |
| w27 | 48 | 0.043612 | 4.408 |
| w28 | 55 | -0.091298 | -25.447 |
| w29 | 63 | -0.027166 | -7.915 |
| w30 | 65 | -0.092254 | -21.105 |
| w31 | 48 | 0.107063 | 19.448 |
| w32 | 65 | -0.042191 | -44.89 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.086451 | 15.541 |
| w20 | 62 | 0.097105 | 24.091 |
| w21 | 53 | 0.029768 | 14.447 |
| w22 | 45 | 0.040345 | 4.416 |
| w23 | 53 | -0.151282 | -13.072 |
| w24 | 61 | -0.049868 | -2.486 |
| w25 | 60 | 0.004316 | -10.606 |
| w26 | 60 | 0.121563 | 6.36 |
| w27 | 52 | 0.006432 | -20.485 |
| w28 | 56 | 0.044192 | 6.588 |
| w29 | 64 | -0.083318 | -15.524 |
| w30 | 66 | -0.069522 | -15.824 |
| w31 | 50 | 0.097165 | 22.845 |
| w32 | 63 | 0.085129 | -3.97 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 64 | 0.198877 | 67.454 |
| w21 | 54 | 0.02937 | 9.831 |
| w22 | 45 | 0.035266 | 6.525 |
| w23 | 53 | -0.144237 | -27.954 |
| w24 | 62 | -0.133475 | -12.513 |
| w25 | 61 | 0.013491 | -6.858 |
| w26 | 61 | 0.095901 | 43.949 |
| w27 | 48 | 0.082357 | 15.39 |
| w28 | 55 | 0.008298 | -10.075 |
| w29 | 63 | 0.021989 | 11.489 |
| w30 | 66 | 0.024729 | -1.36 |
| w31 | 50 | 0.081759 | 17.708 |
| w32 | 58 | 0.090234 | -2.448 |

- LTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 49 | 0.008945 | -2.006 |
| w6 | 52 | -0.009235 | -58.287 |
| w7 | 48 | 0.061251 | 17.787 |
| w8 | 67 | 0.043586 | 26.357 |
| w9 | 61 | 0.000624 | 6.119 |
| w10 | 66 | 0.157955 | 70.723 |
| w11 | 51 | 0.136463 | 22.668 |
| w12 | 60 | -0.002614 | -3.402 |
| w13 | 40 | -0.059163 | 6.091 |
| w14 | 22 | -0.050125 | 1.031 |
| w15 | 33 | -0.06797 | -5.64 |
| w16 | 41 | 0.069589 | -4.093 |
| w17 | 52 | 0.080993 | 13.669 |
| w18 | 44 | 0.096468 | 49.939 |
| w19 | 29 | -0.010581 | 24.81 |
| w20 | 67 | 0.023093 | 18.678 |
| w21 | 55 | 0.039603 | -4.702 |
| w22 | 42 | 0.127227 | 38.746 |
| w23 | 52 | -0.046785 | -6.11 |
| w24 | 61 | -0.03757 | -5.568 |
| w25 | 61 | -0.011364 | -29.343 |
| w26 | 61 | 0.032659 | -17.736 |
| w27 | 53 | -0.071264 | -40.128 |
| w28 | 55 | -0.166284 | -24.92 |
| w29 | 62 | -0.068874 | -16.62 |
| w30 | 66 | -0.087736 | -17.559 |
| w31 | 51 | 0.065425 | 19.461 |
| w32 | 62 | 0.115969 | 28.972 |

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

25690 coin-days, 24379 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 388 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.7 % | 164 | 35.0 | 46.6 | 7040 | 0.029 % |
| choppy | 22.0 % | 233 | 22.0 | 24.3 | 5342 | -0.042 % |
| falling | 48.2 % | 202 | 61.0 | 61.4 | 11997 | 0.063 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 40 of 395 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 203 | 56.0 | 59.1 | 11458 | 0.060 % |
| agitated | 33.2 % | 165 | 41.0 | 51.7 | 8024 | -0.005 % |
| unknown | 20.1 % | 238 | 19.0 | 21.7 | 4897 | 0.018 % |

**Regime**: false changes 76 of 697 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.4 % | 85 | 18.0 | 25.4 | 1998 | 0.164 % |
| rising agitated | 15.8 % | 101 | 28.0 | 40.2 | 3726 | -0.017 % |
| choppy calm | 11.1 % | 132 | 19.0 | 21.6 | 2719 | -0.044 % |
| choppy agitated | 6.4 % | 87 | 19.0 | 18.9 | 1543 | -0.062 % |
| falling calm | 27.2 % | 170 | 28.0 | 41.2 | 6741 | 0.072 % |
| falling agitated | 11.0 % | 95 | 23.0 | 29.7 | 2755 | 0.044 % |
| unknown | 20.1 % | 238 | 19.0 | 21.7 | 4897 | 0.018 % |
