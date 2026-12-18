# Backtest of 133-02_cheap-leverage-fall-rebounds_1d

- Plan: `../../../../03_test_plan/n1218_lending_rate_run/plans/133-02_cheap-leverage-fall-rebounds_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, GRTUSD, CRVUSD, TRXUSD, ETHUSD, XMRUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 40 | -0.027187 | -6.152 |
| w8 | 38 | 0.098572 | -6.11 |
| w9 | 32 | -0.238361 | -26.706 |
| w10 | 27 | 0.080808 | 5.695 |
| w11 | 34 | 0.010602 | -2.977 |
| w12 | 45 | -0.052896 | -11.373 |
| w13 | 31 | 0.105913 | 6.079 |
| w14 | 42 | 0.063389 | 6.144 |
| w15 | 36 | 0.106557 | 26.948 |
| w16 | 29 | 0.027281 | 7.677 |
| w17 | 42 | 0.108858 | 2.609 |
| w18 | 39 | -0.003023 | -10.704 |
| w19 | 36 | -0.123156 | -17.126 |
| w20 | 44 | 0.02729 | -17.148 |
| w21 | 35 | -0.010001 | -7.466 |
| w22 | 35 | -0.063771 | 2.502 |
| w23 | 36 | -0.018245 | -5.396 |
| w24 | 38 | 0.070456 | 7.167 |
| w25 | 39 | -0.018412 | 2.526 |
| w26 | 41 | -0.119179 | -12.79 |
| w27 | 31 | -0.00498 | 6.59 |
| w28 | 34 | 0.063498 | -2.704 |
| w29 | 38 | 0.117409 | 30.867 |
| w30 | 37 | 0.021338 | 4.303 |
| w31 | 40 | 0.221418 | 5.333 |
| w32 | 42 | -0.127468 | -39.058 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 36 | -0.002782 | 19.538 |
| w13 | 30 | 0.039163 | -20.803 |
| w14 | 28 | -0.011257 | 10.075 |
| w15 | 34 | 0.031588 | 9.565 |
| w16 | 32 | 0.036448 | 24.562 |
| w17 | 40 | 0.088763 | 7.415 |
| w18 | 40 | 0.244733 | 36.061 |
| w19 | 39 | 0.057193 | -12.368 |
| w20 | 44 | -0.068606 | 1.807 |
| w21 | 37 | 0.105337 | -0.071 |
| w22 | 33 | 0.01304 | 6.016 |
| w23 | 43 | 0.013253 | -18.656 |
| w24 | 48 | 0.107244 | 27.477 |
| w25 | 43 | -0.037756 | -4.218 |
| w26 | 47 | -0.048709 | -21.927 |
| w27 | 34 | -0.098321 | 20.636 |
| w28 | 40 | 0.066337 | -7.684 |
| w29 | 45 | 0.094012 | 9.87 |
| w30 | 39 | 0.104604 | -19.553 |
| w31 | 33 | -0.024341 | -7.294 |
| w32 | 38 | -0.021218 | -10.184 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 33 | -0.059642 | 5.972 |
| w6 | 34 | 0.088211 | 25.578 |
| w7 | 49 | -0.014544 | -3.279 |
| w8 | 44 | 0.056438 | 7.651 |
| w9 | 34 | -0.054588 | -28.42 |
| w10 | 35 | 0.109773 | -0.121 |
| w11 | 46 | 0.02988 | -0.616 |
| w12 | 37 | -0.05244 | -10.427 |
| w13 | 31 | -0.059882 | 2.936 |
| w14 | 35 | 0.07503 | 11.449 |
| w15 | 48 | 0.103639 | 12.93 |
| w16 | 24 | -0.056981 | 8.877 |
| w17 | 36 | 0.147092 | -6.41 |
| w18 | 28 | -0.057234 | 2.465 |
| w19 | 35 | -0.142306 | 2.754 |
| w20 | 47 | -0.048022 | -5.492 |
| w21 | 36 | 0.027753 | -4.351 |
| w22 | 38 | 0.139351 | 7.852 |
| w23 | 37 | -0.051151 | -22.367 |
| w24 | 39 | 0.061851 | 19.095 |
| w25 | 37 | -0.081361 | -12.551 |
| w26 | 33 | -0.121197 | -0.428 |
| w27 | 33 | -0.004271 | 8.762 |
| w28 | 38 | -0.090226 | -6.829 |
| w29 | 42 | 0.111875 | 9.092 |
| w30 | 21 | 0.050961 | 59.426 |
| w31 | 34 | -0.105942 | -3.669 |
| w32 | 30 | -0.016324 | 0.987 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 36 | 0.013479 | -5.679 |
| w22 | 36 | 0.066725 | 5.391 |
| w23 | 42 | 0.022068 | -3.336 |
| w24 | 54 | 0.093702 | 34.507 |
| w25 | 41 | 0.022028 | -8.752 |
| w26 | 38 | 0.00182 | -17.085 |
| w27 | 37 | -0.045544 | 12.706 |
| w28 | 33 | -0.017783 | -13.412 |
| w29 | 34 | -0.055421 | 4.055 |
| w30 | 42 | 0.143998 | -8.144 |
| w31 | 35 | 0.074023 | -15.64 |
| w32 | 36 | -0.143351 | -9.651 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 38 | 0.149964 | -0.18 |
| w18 | 36 | -0.031361 | -15.743 |
| w19 | 36 | -0.132436 | -25.286 |
| w20 | 47 | -0.029404 | -12.573 |
| w21 | 34 | -0.057997 | -13.38 |
| w22 | 32 | 0.01406 | 5.673 |
| w23 | 31 | -0.076027 | -8.238 |
| w24 | 38 | 0.046133 | 32.567 |
| w25 | 35 | -0.157185 | -7.082 |
| w26 | 36 | -0.026491 | -16.125 |
| w27 | 45 | -0.019538 | 20.628 |
| w28 | 37 | 0.028211 | -6.657 |
| w29 | 52 | 0.143379 | 4.905 |
| w30 | 35 | 0.015467 | 8.342 |
| w31 | 38 | 0.090204 | -8.526 |
| w32 | 45 | 0.042306 | -7.354 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 25 | -0.092436 | 38.725 |
| w15 | 32 | 0.096096 | 15.108 |
| w16 | 30 | 0.250222 | 57.341 |
| w17 | 35 | 0.155564 | 5.484 |
| w18 | 39 | 0.161392 | -2.44 |
| w19 | 32 | -0.022927 | -10.549 |
| w20 | 39 | -0.018101 | -11.359 |
| w21 | 30 | -0.058881 | -2.089 |
| w22 | 27 | -0.055677 | -2.633 |
| w23 | 39 | 0.022178 | -10.902 |
| w24 | 31 | 0.05358 | 21.203 |
| w25 | 37 | -0.011003 | 13.369 |
| w26 | 48 | 0.033548 | -5.546 |
| w27 | 34 | -0.088008 | 16.628 |
| w28 | 36 | -0.00392 | -15.653 |
| w29 | 42 | 0.039735 | 5.874 |
| w30 | 44 | 0.075351 | -6.929 |
| w31 | 37 | 0.06579 | -1.587 |
| w32 | 45 | -0.006261 | -15.121 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 44 | 0.177512 | -4.429 |
| w18 | 30 | 0.031115 | -3.079 |
| w19 | 38 | -0.078741 | -10.023 |
| w20 | 46 | -0.02073 | -15.094 |
| w21 | 37 | -0.060684 | -11.086 |
| w22 | 31 | -0.043405 | 22.162 |
| w23 | 46 | -0.034835 | -1.054 |
| w24 | 38 | 0.026476 | 24.798 |
| w25 | 37 | 0.024285 | 11.697 |
| w26 | 40 | 0.02182 | -16.462 |
| w27 | 34 | 0.001799 | 18.661 |
| w28 | 36 | -0.003304 | -17.778 |
| w29 | 48 | 0.122877 | 8.43 |
| w30 | 47 | 0.037522 | -19.49 |
| w31 | 49 | 0.124116 | -8.329 |
| w32 | 43 | -0.113675 | -20.324 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 28 | 0.05097 | 36.827 |
| w17 | 46 | 0.143051 | 7.813 |
| w18 | 36 | 0.170522 | 16.385 |
| w19 | 34 | -0.209063 | -19.075 |
| w20 | 43 | -0.060947 | -0.888 |
| w21 | 38 | 0.052556 | -2.2 |
| w22 | 39 | -0.007388 | 5.265 |
| w23 | 30 | 0.036816 | -15.379 |
| w24 | 41 | 0.046467 | 11.46 |
| w25 | 38 | -0.090665 | -11.954 |
| w26 | 41 | -0.001973 | -4.897 |
| w27 | 37 | -0.076686 | 19.55 |
| w28 | 36 | 0.026523 | 1.607 |
| w29 | 43 | 0.094566 | 1.662 |
| w30 | 40 | -0.013277 | -8.715 |
| w31 | 37 | 0.099534 | -9.405 |
| w32 | 32 | -0.081849 | -8.315 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 32 | 0.068702 | 4.544 |
| w16 | 33 | -0.090239 | 14.844 |
| w17 | 38 | 0.225025 | 1.544 |
| w18 | 38 | 0.077508 | 10.779 |
| w19 | 28 | -0.120069 | -17.734 |
| w20 | 40 | 0.015511 | -4.569 |
| w21 | 38 | 0.012161 | -11.839 |
| w22 | 40 | 0.297433 | 29.279 |
| w23 | 32 | -0.003296 | -1.91 |
| w24 | 37 | 0.153769 | 30.987 |
| w25 | 36 | -0.092775 | -8.436 |
| w26 | 41 | -0.090847 | -1.221 |
| w27 | 41 | -0.025311 | 1.028 |
| w28 | 40 | 0.150198 | 6.554 |
| w29 | 29 | 0.076808 | 18.198 |
| w30 | 42 | 0.067343 | -4.201 |
| w31 | 33 | 0.129513 | 1.787 |
| w32 | 30 | -0.012852 | -13.524 |

- ETHUSD: 29 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 24 | 0.036776 | 49.055 |
| w5 | 26 | 0.062791 | 9.682 |
| w6 | 35 | 0.14255 | 25.352 |
| w7 | 41 | -0.134587 | -5.612 |
| w8 | 40 | 0.003988 | -17.828 |
| w9 | 37 | -0.035066 | -17.363 |
| w10 | 25 | 0.032866 | 2.882 |
| w11 | 37 | 0.004686 | -4.0 |
| w12 | 34 | -0.045416 | -10.669 |
| w13 | 33 | 0.079209 | -5.929 |
| w14 | 28 | 0.069452 | 9.408 |
| w15 | 29 | 0.017655 | 13.189 |
| w16 | 27 | 0.111935 | 30.993 |
| w17 | 41 | 0.083565 | 0.643 |
| w18 | 33 | 0.109156 | 10.302 |
| w19 | 33 | -0.203809 | -19.167 |
| w20 | 35 | -0.119593 | -19.103 |
| w21 | 39 | -0.022913 | -5.695 |
| w22 | 27 | 0.018207 | 12.292 |
| w23 | 38 | 0.107371 | -3.29 |
| w24 | 38 | 0.105901 | 18.265 |
| w25 | 31 | -0.057108 | -0.273 |
| w26 | 43 | -0.064213 | -16.318 |
| w27 | 34 | -0.01164 | 13.836 |
| w28 | 38 | -0.023229 | -18.179 |
| w29 | 35 | 0.012827 | 17.969 |
| w30 | 43 | 0.015459 | -5.096 |
| w31 | 43 | -0.041477 | -12.617 |
| w32 | 38 | -0.066 | -14.733 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```

- w2 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```

- w3 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```

- XMRUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 29 | -0.026038 | 12.44 |
| w6 | 32 | 0.054219 | 14.013 |
| w7 | 46 | 0.093486 | -2.79 |
| w8 | 47 | 0.10347 | 5.618 |
| w9 | 33 | 0.031931 | -24.154 |
| w10 | 29 | 0.052503 | 5.733 |
| w11 | 31 | 0.051245 | 3.928 |
| w12 | 35 | -0.003786 | -12.428 |
| w13 | 24 | 0.044993 | -4.367 |
| w14 | 37 | 0.218814 | 12.157 |
| w15 | 36 | 0.0812 | 7.914 |
| w16 | 23 | -0.02573 | 15.451 |
| w17 | 46 | 0.122188 | 9.173 |
| w18 | 36 | 0.132985 | -2.57 |
| w19 | 30 | -0.217828 | -15.93 |
| w20 | 39 | 0.016873 | -5.428 |
| w21 | 37 | 0.116698 | 6.36 |
| w22 | 45 | 0.152708 | 12.85 |
| w23 | 40 | 0.057211 | -10.538 |
| w24 | 43 | 0.045224 | 12.834 |
| w25 | 33 | 0.129846 | -6.25 |
| w26 | 39 | 0.085993 | 12.773 |
| w27 | 35 | -0.006416 | 2.848 |
| w28 | 29 | 0.121443 | 10.487 |
| w29 | 39 | -0.02993 | -0.985 |
| w30 | 35 | 0.040634 | 16.087 |
| w31 | 38 | 0.030624 | -11.768 |
| w32 | 32 | 0.200284 | 2.766 |

- BTCUSD: 29 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 23 | 0.031362 | 8.767 |
| w5 | 26 | 0.048883 | 32.469 |
| w6 | 33 | -0.058405 | 17.173 |
| w7 | 39 | -0.005989 | 2.385 |
| w8 | 39 | 0.030234 | -5.909 |
| w9 | 37 | -0.040043 | -23.625 |
| w10 | 27 | 0.048998 | 7.894 |
| w11 | 36 | 0.027507 | 4.501 |
| w12 | 40 | 0.073591 | 7.077 |
| w13 | 28 | 0.088071 | -11.854 |
| w14 | 25 | 0.090961 | 6.885 |
| w15 | 23 | -0.03428 | 12.986 |
| w16 | 32 | 0.004633 | 2.25 |
| w17 | 49 | 0.101788 | 4.478 |
| w18 | 34 | 0.033235 | -3.651 |
| w19 | 30 | -0.04173 | -5.83 |
| w20 | 40 | -0.1272 | -25.861 |
| w21 | 35 | -0.001582 | -2.573 |
| w22 | 27 | -0.064782 | 10.52 |
| w23 | 46 | 0.051799 | -6.436 |
| w24 | 30 | 0.11527 | 15.998 |
| w25 | 33 | 0.041243 | 23.441 |
| w26 | 33 | 0.026856 | -6.833 |
| w27 | 29 | -0.008564 | 17.439 |
| w28 | 39 | -0.0094 | -12.447 |
| w29 | 42 | 0.10871 | 5.519 |
| w30 | 41 | -0.030167 | -11.637 |
| w31 | 43 | -0.041601 | -13.633 |
| w32 | 45 | -0.04079 | -16.439 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```

- w2 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```

- w3 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: bitfinex_fUSD_p30_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_bitfinex_lending.py
```


## The regime (common/regime.md, A regime's measures)

31531 coin-days, 20851 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 73 of 476 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.9 % | 217 | 35.0 | 49.3 | 6744 | 0.040 % |
| choppy | 21.9 % | 284 | 21.0 | 24.3 | 4620 | 0.032 % |
| falling | 41.9 % | 224 | 53.5 | 58.9 | 8977 | -0.019 % |
| unknown | 2.3 % | 10 | 85.0 | 73.1 | 510 | 0.155 % |

**Agitation**: false changes 34 of 422 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.1 % | 224 | 53.5 | 59.3 | 8834 | -0.019 % |
| agitated | 30.7 % | 183 | 46.0 | 53.0 | 6243 | 0.031 % |
| unknown | 27.2 % | 274 | 19.0 | 31.3 | 5774 | 0.052 % |

**Regime**: false changes 77 of 757 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.4 % | 110 | 19.0 | 29.9 | 2024 | 0.070 % |
| rising agitated | 14.2 % | 117 | 27.0 | 38.4 | 2818 | 0.003 % |
| choppy calm | 9.8 % | 146 | 19.0 | 21.3 | 2015 | -0.009 % |
| choppy agitated | 6.3 % | 109 | 19.0 | 18.1 | 1370 | 0.039 % |
| falling calm | 21.8 % | 163 | 28.0 | 42.2 | 4795 | -0.060 % |
| falling agitated | 10.2 % | 97 | 29.0 | 33.2 | 2055 | 0.063 % |
| unknown | 27.2 % | 274 | 19.0 | 31.3 | 5774 | 0.052 % |
