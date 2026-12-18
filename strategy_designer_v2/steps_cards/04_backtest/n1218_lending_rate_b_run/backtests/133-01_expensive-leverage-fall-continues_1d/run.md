# Backtest of 133-01_expensive-leverage-fall-continues_1d

- Plan: `../../../../03_test_plan/n1218_lending_rate_b_run/plans/133-01_expensive-leverage-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, GRTUSD, CRVUSD, TRXUSD, ETHUSD, XMRUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 5 | -0.047457 | 0.245 |
| w8 | 24 | 0.046355 | 8.834 |
| w9 | 10 | -0.031462 | -4.929 |
| w10 | 33 | 0.037297 | -23.501 |
| w11 | 27 | -0.028566 | -3.428 |
| w12 | 15 | -0.038115 | 10.644 |
| w13 | 11 | -0.064223 | -18.538 |
| w14 | 34 | -0.160659 | -17.629 |
| w15 | 15 | 0.040665 | -8.583 |
| w16 | 14 | 0.110044 | 4.472 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.049666 | -4.537 |
| w19 | 22 | -0.163591 | -7.694 |
| w20 | 28 | 0.019783 | 23.561 |
| w21 | 27 | -0.108715 | 2.903 |
| w22 | 31 | 0.056264 | -19.486 |
| w23 | 35 | -0.021539 | -46.375 |
| w24 | 34 | 0.017492 | -14.568 |
| w25 | 18 | -0.069751 | -13.159 |
| w26 | 23 | -0.154573 | -22.001 |
| w27 | 27 | -0.101327 | -32.229 |
| w28 | 22 | -0.085193 | -19.338 |
| w29 | 27 | -0.024842 | -21.921 |
| w30 | 29 | 0.05939 | 2.556 |
| w31 | 30 | -0.057989 | -4.775 |
| w32 | 35 | 0.152492 | 52.255 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 11 | -0.145508 | -16.855 |
| w13 | 19 | -0.005438 | 9.485 |
| w14 | 31 | -0.076431 | -34.892 |
| w15 | 17 | 0.025315 | -1.8 |
| w16 | 14 | 0.157866 | -15.458 |
| w17 | 0 | None | 0.0 |
| w18 | 31 | 0.038733 | -5.445 |
| w19 | 23 | -0.032047 | 14.038 |
| w20 | 29 | -0.097921 | -5.604 |
| w21 | 35 | -0.056537 | -1.509 |
| w22 | 39 | -0.072286 | -26.838 |
| w23 | 34 | -0.244574 | 11.826 |
| w24 | 34 | -0.065226 | -25.605 |
| w25 | 19 | 0.058608 | -6.157 |
| w26 | 26 | -0.201766 | -12.505 |
| w27 | 23 | -0.052666 | -18.655 |
| w28 | 26 | -0.139464 | -1.911 |
| w29 | 21 | -0.081097 | -13.336 |
| w30 | 38 | -0.120998 | 13.147 |
| w31 | 31 | 0.087079 | 5.818 |
| w32 | 32 | 0.112742 | -13.739 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 20 | -0.036693 | -13.477 |
| w6 | 26 | 0.042975 | -4.551 |
| w7 | 2 | -0.038448 | -0.844 |
| w8 | 31 | 0.055962 | 14.057 |
| w9 | 7 | 0.027443 | 2.515 |
| w10 | 33 | 0.038164 | 3.536 |
| w11 | 31 | -0.070272 | -9.215 |
| w12 | 17 | -0.05881 | 6.918 |
| w13 | 19 | -0.010012 | -22.307 |
| w14 | 40 | -0.097056 | -31.226 |
| w15 | 23 | -0.055677 | -18.937 |
| w16 | 15 | 0.131512 | -16.121 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.025587 | -17.537 |
| w19 | 23 | -0.093112 | -22.284 |
| w20 | 28 | -0.021921 | 2.98 |
| w21 | 37 | -0.110999 | -2.359 |
| w22 | 33 | -0.052948 | -2.533 |
| w23 | 32 | -0.122492 | 8.591 |
| w24 | 31 | -0.095939 | -22.024 |
| w25 | 25 | -0.153511 | -19.693 |
| w26 | 28 | -0.01394 | -33.919 |
| w27 | 26 | -0.07951 | -38.112 |
| w28 | 25 | -0.087434 | -21.767 |
| w29 | 24 | 0.037274 | -18.475 |
| w30 | 27 | -0.056631 | -34.729 |
| w31 | 29 | 0.002721 | -9.475 |
| w32 | 33 | 0.071204 | -26.63 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | -0.046784 | 4.232 |
| w22 | 33 | -0.066542 | -20.848 |
| w23 | 38 | -0.237153 | -19.074 |
| w24 | 36 | -0.020993 | -35.64 |
| w25 | 25 | -0.139026 | -28.599 |
| w26 | 29 | -0.038187 | -2.426 |
| w27 | 28 | -0.012173 | -39.866 |
| w28 | 20 | -0.030879 | 16.476 |
| w29 | 20 | 0.003145 | -7.756 |
| w30 | 31 | -0.13102 | -0.224 |
| w31 | 26 | -0.071772 | -0.598 |
| w32 | 32 | 0.133737 | 5.22 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 31 | -0.062676 | 1.128 |
| w19 | 24 | -0.067783 | 11.68 |
| w20 | 21 | -0.041473 | 8.462 |
| w21 | 28 | 0.080964 | 24.248 |
| w22 | 27 | -0.062079 | -27.573 |
| w23 | 27 | -0.108923 | -11.203 |
| w24 | 23 | 0.057915 | -30.942 |
| w25 | 16 | -0.027699 | -2.593 |
| w26 | 22 | -0.25589 | -17.323 |
| w27 | 24 | -0.016369 | -37.211 |
| w28 | 25 | -0.085156 | -14.715 |
| w29 | 18 | -0.075232 | -10.227 |
| w30 | 38 | -0.01159 | -47.592 |
| w31 | 26 | -0.229447 | -16.726 |
| w32 | 28 | 0.064042 | 4.486 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 27 | -0.010551 | -0.607 |
| w15 | 15 | 0.033877 | -14.824 |
| w16 | 13 | 0.111095 | 2.144 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.172627 | -10.22 |
| w19 | 22 | -0.107803 | -14.734 |
| w20 | 24 | -0.096955 | 1.529 |
| w21 | 28 | 0.069172 | 0.553 |
| w22 | 33 | 0.020644 | -3.641 |
| w23 | 30 | -0.106372 | 8.581 |
| w24 | 36 | -0.008729 | -27.917 |
| w25 | 22 | -0.035657 | -12.403 |
| w26 | 23 | -0.127393 | -19.954 |
| w27 | 26 | 0.019986 | -39.143 |
| w28 | 27 | -0.071488 | -12.272 |
| w29 | 20 | 0.014798 | -14.95 |
| w30 | 38 | -0.016953 | 7.126 |
| w31 | 27 | -0.068766 | -6.206 |
| w32 | 39 | 0.092109 | 1.215 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.149451 | -12.73 |
| w19 | 24 | -0.060931 | -7.852 |
| w20 | 25 | -0.138506 | 9.939 |
| w21 | 31 | 0.032654 | 11.491 |
| w22 | 29 | 0.03094 | -29.245 |
| w23 | 31 | -0.067185 | -9.461 |
| w24 | 33 | 0.015193 | -25.86 |
| w25 | 19 | 0.033725 | 4.184 |
| w26 | 16 | -0.104561 | -9.575 |
| w27 | 23 | -0.021526 | -20.134 |
| w28 | 20 | -0.092782 | 2.845 |
| w29 | 17 | -0.031935 | -12.685 |
| w30 | 45 | 0.018086 | 8.037 |
| w31 | 26 | -0.097762 | -4.935 |
| w32 | 37 | 0.187879 | 8.798 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 16 | 0.038048 | -22.031 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.053425 | -26.471 |
| w19 | 20 | -0.044416 | 8.316 |
| w20 | 27 | -0.048383 | 3.977 |
| w21 | 30 | 0.05138 | 24.452 |
| w22 | 28 | -0.026492 | -13.825 |
| w23 | 36 | -0.040275 | 10.377 |
| w24 | 30 | -0.054078 | -8.843 |
| w25 | 20 | -0.073228 | -4.288 |
| w26 | 25 | -0.147117 | -27.706 |
| w27 | 22 | 0.063872 | -12.514 |
| w28 | 25 | -0.263738 | -30.153 |
| w29 | 18 | 0.03055 | -8.493 |
| w30 | 34 | -0.104158 | -1.211 |
| w31 | 28 | -0.133957 | -2.285 |
| w32 | 31 | 0.186308 | -3.51 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | -0.179241 | -27.934 |
| w16 | 15 | 0.165528 | -8.269 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.081302 | 0.868 |
| w19 | 18 | 0.019608 | -1.08 |
| w20 | 20 | 0.028977 | 2.128 |
| w21 | 36 | -0.084071 | -1.678 |
| w22 | 32 | -0.161576 | -27.0 |
| w23 | 30 | -0.162845 | -9.663 |
| w24 | 27 | 0.008989 | -38.844 |
| w25 | 19 | -0.161194 | -23.373 |
| w26 | 23 | 0.008466 | -13.556 |
| w27 | 29 | 0.010261 | -25.136 |
| w28 | 33 | -0.124221 | -16.846 |
| w29 | 12 | -0.10679 | -15.228 |
| w30 | 34 | 0.023044 | -0.709 |
| w31 | 17 | 0.028551 | -0.87 |
| w32 | 30 | 0.056988 | -3.879 |

- ETHUSD: 29 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 9 | 0.025304 | -8.902 |
| w5 | 18 | -0.033562 | -36.238 |
| w6 | 28 | 0.127193 | -15.641 |
| w7 | 4 | -0.127889 | -3.421 |
| w8 | 26 | -0.039537 | 9.388 |
| w9 | 11 | 0.007248 | 0.36 |
| w10 | 32 | 0.051395 | -7.152 |
| w11 | 26 | 0.002074 | -17.062 |
| w12 | 18 | -0.036272 | 11.061 |
| w13 | 13 | -0.094048 | -16.733 |
| w14 | 31 | -0.069259 | -23.26 |
| w15 | 17 | 0.006955 | -11.201 |
| w16 | 17 | 0.174374 | -4.879 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | -0.090736 | -11.089 |
| w19 | 23 | -0.094777 | -6.255 |
| w20 | 26 | 0.049441 | 12.313 |
| w21 | 26 | 0.042495 | 7.23 |
| w22 | 30 | -0.070674 | -26.892 |
| w23 | 30 | -0.087067 | -1.328 |
| w24 | 32 | -0.003493 | -14.519 |
| w25 | 21 | -0.052898 | -10.017 |
| w26 | 30 | -0.127778 | -16.234 |
| w27 | 31 | -0.061983 | -33.024 |
| w28 | 22 | -0.104176 | 6.477 |
| w29 | 16 | -0.033855 | -13.206 |
| w30 | 36 | 0.067546 | 19.603 |
| w31 | 20 | -0.085573 | 10.377 |
| w32 | 35 | 0.171403 | -8.942 |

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
| w5 | 18 | -0.024991 | -12.724 |
| w6 | 22 | 0.015698 | -25.087 |
| w7 | 6 | 0.002099 | 0.858 |
| w8 | 28 | 0.080197 | 18.314 |
| w9 | 13 | -0.051675 | -1.592 |
| w10 | 30 | 0.054726 | -5.589 |
| w11 | 33 | -0.024436 | -17.701 |
| w12 | 25 | -0.009215 | 4.209 |
| w13 | 9 | 0.085685 | 11.208 |
| w14 | 37 | -0.228852 | -18.406 |
| w15 | 15 | -0.020639 | -16.875 |
| w16 | 19 | -0.084752 | -19.415 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | -0.14146 | -8.828 |
| w19 | 20 | -0.203589 | -31.908 |
| w20 | 24 | 0.003284 | 3.562 |
| w21 | 32 | -0.087904 | -24.036 |
| w22 | 33 | -0.215189 | -21.849 |
| w23 | 37 | -0.096713 | 0.663 |
| w24 | 31 | -0.093523 | -36.018 |
| w25 | 24 | -0.042881 | -7.425 |
| w26 | 30 | -0.200405 | -34.094 |
| w27 | 22 | -0.138195 | -19.408 |
| w28 | 18 | 0.021312 | -16.918 |
| w29 | 23 | 0.100779 | -28.747 |
| w30 | 26 | -0.012989 | -25.811 |
| w31 | 30 | -0.07896 | 8.326 |
| w32 | 30 | 0.035377 | -3.381 |

- BTCUSD: 29 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 5 | 0.052532 | 6.961 |
| w5 | 22 | -0.025793 | -24.69 |
| w6 | 25 | 0.063565 | -19.709 |
| w7 | 4 | -0.145608 | -8.881 |
| w8 | 24 | 0.094126 | 15.21 |
| w9 | 10 | -0.024377 | -1.528 |
| w10 | 25 | 0.030107 | -13.074 |
| w11 | 29 | -0.027049 | -23.132 |
| w12 | 18 | -0.059092 | 6.491 |
| w13 | 13 | -0.037183 | 0.718 |
| w14 | 31 | -0.179563 | -15.026 |
| w15 | 17 | 0.063161 | -20.146 |
| w16 | 17 | 0.179147 | 9.334 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.091498 | -1.743 |
| w19 | 22 | -0.079684 | -11.076 |
| w20 | 25 | 0.076224 | 37.643 |
| w21 | 31 | -0.062025 | -3.837 |
| w22 | 27 | -0.015505 | -30.384 |
| w23 | 35 | -0.126665 | 7.843 |
| w24 | 29 | -0.06315 | -28.438 |
| w25 | 23 | 0.010177 | -20.609 |
| w26 | 22 | -0.089032 | -30.349 |
| w27 | 26 | -0.054956 | -42.162 |
| w28 | 21 | -0.050754 | -19.188 |
| w29 | 22 | -0.035673 | 2.9 |
| w30 | 32 | 0.170827 | 23.41 |
| w31 | 25 | -0.109327 | 4.178 |
| w32 | 35 | 0.064164 | -10.661 |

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

31531 coin-days, 14369 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 73 of 476 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.9 % | 217 | 35.0 | 49.3 | 4475 | -0.154 % |
| choppy | 21.9 % | 284 | 21.0 | 24.3 | 3012 | -0.244 % |
| falling | 41.9 % | 224 | 53.5 | 58.9 | 6642 | -0.101 % |
| unknown | 2.3 % | 10 | 85.0 | 73.1 | 240 | -0.178 % |

**Agitation**: false changes 34 of 422 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.1 % | 224 | 53.5 | 59.3 | 6865 | -0.099 % |
| agitated | 30.7 % | 183 | 46.0 | 53.0 | 3906 | -0.221 % |
| unknown | 27.2 % | 274 | 19.0 | 31.3 | 3598 | -0.167 % |

**Regime**: false changes 77 of 757 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.4 % | 110 | 19.0 | 29.9 | 1666 | -0.160 % |
| rising agitated | 14.2 % | 117 | 27.0 | 38.4 | 1628 | -0.163 % |
| choppy calm | 9.8 % | 146 | 19.0 | 21.3 | 1548 | -0.146 % |
| choppy agitated | 6.3 % | 109 | 19.0 | 18.1 | 754 | -0.281 % |
| falling calm | 21.8 % | 163 | 28.0 | 42.2 | 3651 | -0.050 % |
| falling agitated | 10.2 % | 97 | 29.0 | 33.2 | 1524 | -0.254 % |
| unknown | 27.2 % | 274 | 19.0 | 31.3 | 3598 | -0.167 % |
