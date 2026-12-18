# Backtest of 133-03.a1_yield-rise-catch-up-all-coins_1d

- Plan: `../../../../03_test_plan/n1218_yields_run/plans/133-03.a1_yield-rise-catch-up-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | -0.024839 | 6.839 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.054871 | 2.728 |
| w22 | 3 | 0.137824 | -10.603 |
| w23 | 1 | 0.060789 | 6.276 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.02808 | -46.942 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.004715 | 10.923 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.076272 | 18.195 |
| w22 | 2 | 0.151856 | 11.466 |
| w23 | 1 | 0.004871 | 19.608 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.061296 | -33.492 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.017693 | -0.137 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.066177 | 6.011 |
| w22 | 1 | 0.086773 | 15.319 |
| w23 | 1 | 0.081471 | 23.051 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.048792 | -19.592 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | 0.07435 | 17.577 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.033435 | -6.092 |
| w22 | 2 | 0.131216 | -3.821 |
| w23 | 5 | -0.128129 | 0.299 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.059501 | -15.934 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.043482 | 18.94 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.082945 | 7.907 |
| w22 | 1 | 0.116929 | 7.071 |
| w23 | 3 | -0.051965 | 17.195 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.085223 | -37.837 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | -0.038826 | -2.481 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.01041 | 1.382 |
| w22 | 1 | 0.121818 | 10.871 |
| w23 | 1 | 0.031875 | 8.421 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.010735 | -57.788 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.02919 | 13.818 |
| w20 | 1 | 0.135221 | 4.876 |
| w21 | 3 | 0.07872 | 14.64 |
| w22 | 1 | 0.202698 | 14.993 |
| w23 | 1 | 0.050305 | 30.923 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.024811 | -23.375 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.05739 | 0.816 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.094975 | 2.977 |
| w22 | 4 | 0.124935 | -10.873 |
| w23 | 4 | -0.09621 | 16.498 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.015377 | -22.463 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.034129 | 5.309 |
| w23 | 1 | 0.058106 | 16.88 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.063208 | -60.473 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | -0.035477 | 13.639 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.110983 | 4.452 |
| w22 | 3 | 0.106922 | 5.098 |
| w23 | 1 | 0.033247 | 17.637 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.016637 | -30.829 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | -0.110646 | -10.254 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.19695 | 2.854 |
| w22 | 2 | 0.154452 | 7.609 |
| w23 | 1 | 0.107713 | 26.38 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.069752 | -36.088 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | -0.021583 | 18.976 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.099161 | 2.703 |
| w22 | 1 | 0.115799 | 16.356 |
| w23 | 5 | -0.080255 | 14.97 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.010212 | -34.935 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```


## The regime (common/regime.md, A regime's measures)

29586 coin-days, 1672 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 63 of 440 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.6 % | 185 | 36.0 | 47.3 | 456 | -0.650 % |
| choppy | 21.6 % | 262 | 22.0 | 24.4 | 275 | 0.032 % |
| falling | 46.4 % | 225 | 60.0 | 61.0 | 921 | 0.246 % |
| unknown | 2.5 % | 11 | 82.0 | 66.1 | 20 | 0.534 % |

**Agitation**: false changes 42 of 411 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.0 % | 211 | 56.0 | 58.9 | 1028 | 0.266 % |
| agitated | 29.7 % | 171 | 41.0 | 51.5 | 186 | -1.506 % |
| unknown | 28.2 % | 272 | 19.0 | 30.7 | 458 | -0.094 % |

**Regime**: false changes 78 of 720 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.2 % | 90 | 18.0 | 26.8 | 213 | 0.279 % |
| rising agitated | 14.4 % | 106 | 27.5 | 40.1 | 145 | -1.761 % |
| choppy calm | 10.0 % | 138 | 19.0 | 21.3 | 205 | 0.090 % |
| choppy agitated | 5.8 % | 89 | 19.0 | 19.4 | 21 | -1.412 % |
| falling calm | 23.9 % | 173 | 28.0 | 40.9 | 610 | 0.320 % |
| falling agitated | 9.5 % | 95 | 23.0 | 29.7 | 20 | 0.246 % |
| unknown | 28.2 % | 272 | 19.0 | 30.7 | 458 | -0.094 % |
