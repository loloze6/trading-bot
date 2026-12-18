# Backtest of 133-01_two-year-yield-rise-fall_1d

- Plan: `../../../../03_test_plan/n1218_yields_run/plans/133-01_two-year-yield-rise-fall_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 27 | 0.100778 | -33.827 |
| w6 | 26 | -0.15532 | -76.734 |
| w7 | 16 | 0.047847 | 17.885 |
| w8 | 30 | 0.033283 | 13.959 |
| w9 | 25 | 0.008615 | 90.89 |
| w10 | 23 | 0.155389 | 71.858 |
| w11 | 25 | 0.138203 | 83.578 |
| w12 | 26 | 0.020408 | 7.903 |
| w13 | 24 | -0.068547 | -32.391 |
| w14 | 7 | -0.026455 | 6.607 |
| w15 | 11 | -0.035604 | -15.729 |
| w16 | 16 | 0.148859 | -9.87 |
| w17 | 20 | 0.111297 | 83.464 |
| w18 | 12 | -0.045669 | 2.626 |
| w19 | 22 | -0.051962 | 31.624 |
| w20 | 32 | 0.227324 | 102.918 |
| w21 | 27 | 0.021353 | 12.196 |
| w22 | 29 | 0.10372 | -25.923 |
| w23 | 25 | -0.144492 | 4.773 |
| w24 | 21 | -0.028823 | -15.976 |
| w25 | 27 | 0.003741 | -40.03 |
| w26 | 28 | 0.026784 | -19.918 |
| w27 | 32 | -0.010027 | -35.325 |
| w28 | 21 | -0.055896 | 36.73 |
| w29 | 16 | -0.032415 | 3.15 |
| w30 | 27 | 0.07548 | -3.414 |
| w31 | 27 | 0.056317 | 34.42 |
| w32 | 22 | 0.178685 | 2.197 |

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
| w15 | 7 | -0.023343 | 2.559 |
| w16 | 16 | 0.155536 | -12.08 |
| w17 | 17 | 0.001678 | 59.922 |
| w18 | 7 | 0.108513 | -11.348 |
| w19 | 17 | -0.029805 | 37.515 |
| w20 | 30 | 0.037665 | 60.349 |
| w21 | 29 | 0.023365 | 4.003 |
| w22 | 25 | 0.015506 | 6.075 |
| w23 | 22 | -0.060424 | 42.021 |
| w24 | 20 | -0.007222 | 0.421 |
| w25 | 20 | -0.032649 | -28.497 |
| w26 | 16 | 0.026385 | -42.033 |
| w27 | 32 | -0.03103 | -50.444 |
| w28 | 16 | 0.004869 | 27.454 |
| w29 | 13 | 0.002063 | 8.288 |
| w30 | 24 | -0.060467 | -22.226 |
| w31 | 30 | 0.103342 | 4.023 |
| w32 | 18 | 0.026846 | 20.679 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 18 | -0.008181 | 2.444 |
| w8 | 21 | -0.003263 | 15.023 |
| w9 | 20 | -0.035707 | 26.319 |
| w10 | 23 | 0.228779 | 29.442 |
| w11 | 24 | 0.234153 | 56.045 |
| w12 | 24 | 0.030017 | 0.885 |
| w13 | 25 | -0.07933 | 29.047 |
| w14 | 7 | -0.036455 | 4.477 |
| w15 | 8 | -0.158571 | -6.228 |
| w16 | 17 | 0.084398 | -21.592 |
| w17 | 17 | 0.042364 | 57.867 |
| w18 | 16 | 0.086679 | 3.26 |
| w19 | 23 | 0.100098 | 63.877 |
| w20 | 30 | 0.169756 | 57.771 |
| w21 | 26 | 0.028311 | 14.565 |
| w22 | 26 | 0.096658 | 11.111 |
| w23 | 24 | -0.068812 | 18.258 |
| w24 | 17 | -0.110974 | -19.682 |
| w25 | 22 | -0.08821 | -21.427 |
| w26 | 19 | 0.098162 | 74.163 |
| w27 | 26 | -0.130121 | -26.191 |
| w28 | 18 | -0.065198 | 26.234 |
| w29 | 13 | -0.105262 | 14.508 |
| w30 | 32 | -0.205375 | 217.597 |
| w31 | 21 | -0.109303 | -17.539 |
| w32 | 23 | 0.128672 | -32.373 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 26 | -0.048116 | -21.267 |
| w22 | 29 | 0.078781 | 21.81 |
| w23 | 24 | -0.155955 | -9.369 |
| w24 | 21 | 0.051349 | -14.152 |
| w25 | 21 | 0.015503 | -7.334 |
| w26 | 14 | 0.011087 | -12.376 |
| w27 | 28 | 0.006699 | -20.557 |
| w28 | 19 | -0.060114 | 27.908 |
| w29 | 17 | -0.091184 | 14.687 |
| w30 | 25 | -0.03473 | -24.837 |
| w31 | 24 | 0.082595 | 4.598 |
| w32 | 26 | 0.001715 | -55.42 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 25 | 0.124235 | 69.449 |
| w21 | 27 | 0.040581 | 22.162 |
| w22 | 28 | 0.032224 | 34.762 |
| w23 | 26 | -0.085209 | 12.746 |
| w24 | 18 | 0.000626 | -16.861 |
| w25 | 19 | -0.046731 | -20.786 |
| w26 | 17 | 0.028233 | -30.591 |
| w27 | 31 | 0.006284 | -30.13 |
| w28 | 20 | -0.052227 | 32.511 |
| w29 | 13 | -0.008643 | 13.553 |
| w30 | 24 | -0.042712 | -22.441 |
| w31 | 25 | 0.079718 | 20.627 |
| w32 | 19 | 0.048513 | 33.552 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.077305 | 36.808 |
| w18 | 15 | -0.039312 | -18.087 |
| w19 | 23 | -0.067734 | 12.109 |
| w20 | 24 | 0.041729 | 38.427 |
| w21 | 29 | 0.023619 | -73.282 |
| w22 | 28 | 0.152983 | 33.337 |
| w23 | 30 | -0.048827 | 5.962 |
| w24 | 19 | -0.033053 | -15.015 |
| w25 | 23 | -0.009811 | -75.045 |
| w26 | 17 | 0.009269 | -23.269 |
| w27 | 30 | -0.135483 | -57.421 |
| w28 | 19 | -0.077002 | 22.85 |
| w29 | 15 | -0.03956 | 30.67 |
| w30 | 26 | 0.035391 | -10.494 |
| w31 | 24 | 0.059345 | 13.028 |
| w32 | 18 | 0.118428 | 32.962 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 27 | -0.112006 | 0.503 |
| w14 | 13 | 0.063614 | 4.486 |
| w15 | 6 | -0.122688 | -8.952 |
| w16 | 14 | 0.188209 | -5.404 |
| w17 | 27 | -0.004788 | 92.71 |
| w18 | 14 | -0.020734 | -13.099 |
| w19 | 21 | -0.07102 | 73.709 |
| w20 | 26 | 0.134625 | 32.916 |
| w21 | 32 | -0.026818 | 9.276 |
| w22 | 30 | 0.106025 | 3.807 |
| w23 | 26 | -0.04911 | 20.026 |
| w24 | 19 | 0.003251 | 10.333 |
| w25 | 20 | -0.024764 | -18.185 |
| w26 | 18 | 0.023565 | -19.65 |
| w27 | 32 | -0.085619 | -70.893 |
| w28 | 20 | -0.036734 | 4.482 |
| w29 | 15 | 0.008065 | 2.216 |
| w30 | 25 | 0.037107 | -20.716 |
| w31 | 24 | 0.073564 | 24.956 |
| w32 | 19 | 0.06236 | 12.835 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 23 | -0.05425 | 89.841 |
| w20 | 22 | 0.144174 | 70.609 |
| w21 | 26 | -0.044247 | -3.463 |
| w22 | 29 | -0.050015 | -41.84 |
| w23 | 24 | -0.147116 | 12.341 |
| w24 | 20 | 0.078934 | 12.108 |
| w25 | 21 | -0.07683 | -16.48 |
| w26 | 15 | 0.016312 | -23.685 |
| w27 | 31 | -0.007881 | -41.627 |
| w28 | 19 | -0.046914 | 16.775 |
| w29 | 12 | -0.006457 | 3.857 |
| w30 | 24 | -0.125961 | -0.663 |
| w31 | 26 | 0.09574 | 21.531 |
| w32 | 17 | 0.026094 | 10.134 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | 0.103823 | 12.36 |
| w25 | 22 | 0.025636 | -53.214 |
| w26 | 15 | 0.0064 | -18.823 |
| w27 | 29 | 0.043612 | -21.57 |
| w28 | 21 | -0.091298 | 20.045 |
| w29 | 15 | -0.027166 | 10.133 |
| w30 | 25 | -0.092254 | 10.067 |
| w31 | 26 | 0.107063 | 48.297 |
| w32 | 25 | -0.042191 | -75.43 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | -0.086451 | 54.045 |
| w20 | 25 | 0.097105 | 62.016 |
| w21 | 28 | 0.029768 | 22.649 |
| w22 | 29 | 0.040345 | -16.332 |
| w23 | 22 | -0.151282 | 30.72 |
| w24 | 15 | -0.049868 | 4.274 |
| w25 | 18 | 0.004316 | -30.208 |
| w26 | 19 | 0.121563 | -4.689 |
| w27 | 35 | 0.006432 | -65.782 |
| w28 | 21 | 0.044192 | 67.92 |
| w29 | 17 | -0.083318 | 20.237 |
| w30 | 26 | -0.069522 | -18.972 |
| w31 | 23 | 0.097165 | 24.579 |
| w32 | 20 | 0.085129 | -23.318 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 386 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | 0.198877 | 68.556 |
| w21 | 27 | 0.02937 | 11.675 |
| w22 | 28 | 0.035266 | -10.924 |
| w23 | 29 | -0.144237 | -10.388 |
| w24 | 19 | -0.133475 | -12.569 |
| w25 | 21 | 0.013491 | -34.657 |
| w26 | 15 | 0.095901 | 48.719 |
| w27 | 27 | 0.082357 | -24.828 |
| w28 | 19 | 0.008298 | 12.964 |
| w29 | 15 | 0.021989 | 22.433 |
| w30 | 27 | 0.024729 | -26.97 |
| w31 | 25 | 0.081759 | 27.561 |
| w32 | 23 | 0.090234 | -29.391 |

- LTCUSD: 28 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 23 | 0.008945 | -0.503 |
| w6 | 33 | -0.009235 | -81.488 |
| w7 | 18 | 0.061251 | 11.179 |
| w8 | 27 | 0.043586 | 21.52 |
| w9 | 21 | 0.000624 | 49.696 |
| w10 | 23 | 0.157955 | 79.275 |
| w11 | 21 | 0.136463 | 28.837 |
| w12 | 27 | -0.002614 | -2.842 |
| w13 | 26 | -0.059163 | 2.639 |
| w14 | 8 | -0.050125 | 6.697 |
| w15 | 11 | -0.06797 | -14.528 |
| w16 | 18 | 0.069589 | -20.853 |
| w17 | 21 | 0.080993 | 54.477 |
| w18 | 13 | 0.096468 | 5.942 |
| w19 | 23 | -0.010581 | 67.953 |
| w20 | 31 | 0.023093 | 48.431 |
| w21 | 33 | 0.039603 | -33.76 |
| w22 | 29 | 0.127227 | 20.675 |
| w23 | 27 | -0.046785 | 7.545 |
| w24 | 16 | -0.03757 | -0.819 |
| w25 | 19 | -0.011364 | -46.675 |
| w26 | 22 | 0.032659 | -31.32 |
| w27 | 30 | -0.071264 | -46.143 |
| w28 | 19 | -0.166284 | 3.624 |
| w29 | 14 | -0.068874 | 9.006 |
| w30 | 28 | -0.087736 | -3.483 |
| w31 | 23 | 0.065425 | 24.522 |
| w32 | 18 | 0.115969 | 27.2 |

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

25690 coin-days, 25328 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 388 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.7 % | 164 | 35.0 | 46.6 | 7495 | -0.010 % |
| choppy | 22.0 % | 233 | 22.0 | 24.3 | 5593 | -0.053 % |
| falling | 48.2 % | 202 | 61.0 | 61.4 | 12240 | 0.130 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 40 of 395 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 203 | 56.0 | 59.1 | 11837 | 0.042 % |
| agitated | 33.2 % | 165 | 41.0 | 51.7 | 8390 | 0.063 % |
| unknown | 20.1 % | 238 | 19.0 | 21.7 | 5101 | 0.037 % |

**Regime**: false changes 76 of 697 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.4 % | 85 | 18.0 | 25.4 | 2120 | 0.113 % |
| rising agitated | 15.8 % | 101 | 28.0 | 40.2 | 3969 | -0.032 % |
| choppy calm | 11.1 % | 132 | 19.0 | 21.6 | 2818 | -0.161 % |
| choppy agitated | 6.4 % | 87 | 19.0 | 18.9 | 1632 | 0.063 % |
| falling calm | 27.2 % | 170 | 28.0 | 41.2 | 6899 | 0.103 % |
| falling agitated | 11.0 % | 95 | 23.0 | 29.7 | 2789 | 0.199 % |
| unknown | 20.1 % | 238 | 19.0 | 21.7 | 5101 | 0.037 % |
