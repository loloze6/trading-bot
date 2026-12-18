# Backtest of 133-04_unpriced-yield-fall-catchup-rise_1d

- Plan: `../../../../03_test_plan/n1218_yields_run/plans/133-04_unpriced-yield-fall-catchup-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 4 | 0.017849 | 34.964 |
| w3 | 2 | -0.007493 | 2.105 |
| w4 | 4 | 0.039918 | 16.796 |
| w5 | 6 | -0.025538 | 10.895 |
| w6 | 0 | 0.164189 | 0.0 |
| w7 | 13 | 0.019363 | 16.142 |
| w8 | 7 | -0.008299 | -0.997 |
| w9 | 7 | -0.026209 | -26.498 |
| w10 | 6 | 0.004758 | 25.985 |
| w11 | 6 | 0.037059 | 23.249 |
| w12 | 9 | 0.031749 | 11.305 |
| w13 | 8 | -0.061626 | -24.935 |
| w14 | 4 | 0.011281 | 12.7 |
| w15 | 5 | -0.120693 | 36.783 |
| w16 | 6 | 0.252113 | 51.946 |
| w17 | 8 | -0.10135 | 2.063 |
| w18 | 5 | 0.012976 | 6.361 |
| w19 | 5 | 0.20369 | 4.261 |
| w20 | 6 | 0.101012 | -9.935 |
| w21 | 4 | -0.014769 | -1.882 |
| w22 | 3 | 0.245738 | 14.523 |
| w23 | 6 | 0.074184 | 7.431 |
| w24 | 5 | -0.051535 | 3.53 |
| w25 | 4 | 0.08029 | 16.917 |
| w26 | 12 | 0.091988 | 49.212 |
| w27 | 4 | 0.10075 | 9.178 |
| w28 | 10 | 0.025363 | 14.625 |
| w29 | 10 | 0.008885 | 8.146 |
| w30 | 15 | 0.069623 | -8.689 |
| w31 | 7 | -0.027537 | -6.064 |
| w32 | 10 | -0.165108 | 25.516 |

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
| w12 | 7 | 0.047693 | 13.993 |
| w13 | 4 | -0.097826 | -35.692 |
| w14 | 9 | 0.021525 | 97.151 |
| w15 | 8 | 0.019673 | 31.117 |
| w16 | 5 | 0.165561 | 7.502 |
| w17 | 8 | -0.040377 | -3.632 |
| w18 | 3 | 0.000879 | 13.318 |
| w19 | 4 | 0.026646 | -8.066 |
| w20 | 3 | -0.058909 | -21.119 |
| w21 | 10 | 0.036933 | -2.199 |
| w22 | 5 | -0.027671 | 2.366 |
| w23 | 10 | 0.024924 | 3.777 |
| w24 | 10 | -0.05273 | 18.118 |
| w25 | 7 | 0.087435 | -3.752 |
| w26 | 14 | 0.024707 | -29.055 |
| w27 | 2 | 0.026121 | 14.692 |
| w28 | 15 | 0.058098 | -1.77 |
| w29 | 12 | 0.004103 | 22.24 |
| w30 | 15 | -0.028108 | -36.423 |
| w31 | 7 | 0.111922 | -0.284 |
| w32 | 8 | 0.12738 | -7.458 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 5 | -0.015216 | 5.162 |
| w6 | 2 | -0.035189 | 8.883 |
| w7 | 9 | -0.06263 | 11.005 |
| w8 | 9 | -0.005891 | -2.141 |
| w9 | 9 | -0.02579 | -27.445 |
| w10 | 7 | 0.173966 | 27.236 |
| w11 | 6 | 0.016067 | 2.191 |
| w12 | 10 | 0.074589 | -4.971 |
| w13 | 5 | -0.073328 | 52.738 |
| w14 | 3 | -0.006865 | 4.044 |
| w15 | 9 | -0.101921 | 2.348 |
| w16 | 5 | 0.016839 | 18.264 |
| w17 | 10 | 0.069158 | -2.089 |
| w18 | 5 | 0.004655 | -3.562 |
| w19 | 5 | 0.127502 | 12.903 |
| w20 | 8 | 0.107698 | -6.61 |
| w21 | 8 | 0.023501 | 6.164 |
| w22 | 5 | 0.003924 | 9.097 |
| w23 | 9 | 0.011004 | 10.709 |
| w24 | 6 | 0.099829 | 8.756 |
| w25 | 4 | 0.031021 | -1.851 |
| w26 | 11 | -0.087058 | 6.426 |
| w27 | 2 | 0.071052 | -1.928 |
| w28 | 10 | -0.028119 | 10.511 |
| w29 | 10 | -0.08043 | 17.226 |
| w30 | 1 | -0.120806 | -3.452 |
| w31 | 3 | 0.086532 | -6.651 |
| w32 | 8 | 0.010578 | 45.43 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | -0.03934 | -10.662 |
| w20 | 6 | -0.06432 | -17.898 |
| w21 | 7 | -0.005647 | -8.925 |
| w22 | 2 | 0.090935 | 3.664 |
| w23 | 8 | -0.028497 | 6.815 |
| w24 | 3 | -0.043792 | 0.869 |
| w25 | 5 | 0.077415 | -4.31 |
| w26 | 14 | -0.015638 | 15.063 |
| w27 | 4 | 0.064092 | 13.669 |
| w28 | 12 | 0.082053 | -6.564 |
| w29 | 10 | -0.002255 | 10.636 |
| w30 | 14 | -0.063381 | -31.235 |
| w31 | 9 | 0.07633 | -2.379 |
| w32 | 9 | -0.092144 | 11.3 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.123542 | -12.669 |
| w18 | 4 | 0.046503 | -2.559 |
| w19 | 6 | 0.086624 | 4.278 |
| w20 | 8 | 0.034419 | -15.739 |
| w21 | 6 | 0.039512 | -11.801 |
| w22 | 3 | 0.014688 | 2.387 |
| w23 | 7 | -0.023503 | 7.137 |
| w24 | 6 | -0.03733 | 30.041 |
| w25 | 7 | 0.081881 | 4.669 |
| w26 | 11 | -0.050472 | -5.245 |
| w27 | 6 | 0.077304 | 12.565 |
| w28 | 12 | 0.051657 | -3.018 |
| w29 | 9 | -0.001429 | 7.288 |
| w30 | 14 | -0.061675 | -32.662 |
| w31 | 6 | 0.052609 | -7.277 |
| w32 | 11 | -0.112786 | -5.417 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | 0.085414 | 36.277 |
| w15 | 12 | -0.047218 | 93.92 |
| w16 | 5 | 0.731035 | 147.968 |
| w17 | 7 | -0.00366 | 11.678 |
| w18 | 4 | 0.204187 | 5.056 |
| w19 | 2 | 0.042971 | -1.477 |
| w20 | 4 | -0.006772 | -17.988 |
| w21 | 5 | 0.136314 | 22.422 |
| w22 | 5 | 0.063219 | 15.308 |
| w23 | 9 | -0.040715 | 1.524 |
| w24 | 5 | -0.021413 | 18.683 |
| w25 | 4 | 0.033001 | 1.157 |
| w26 | 14 | 0.022961 | -7.875 |
| w27 | 3 | 0.046269 | 6.415 |
| w28 | 9 | 0.027289 | -14.572 |
| w29 | 9 | 0.003066 | 17.978 |
| w30 | 14 | -0.010147 | -19.11 |
| w31 | 7 | 0.147274 | -2.288 |
| w32 | 5 | -0.057095 | -6.134 |

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | -0.027572 | 2.169 |
| w11 | 12 | 0.07354 | 5.065 |
| w12 | 12 | 0.072581 | -2.612 |
| w13 | 6 | -0.107183 | -3.159 |
| w14 | 5 | 0.034977 | 17.337 |
| w15 | 10 | -0.151314 | 27.241 |
| w16 | 5 | 0.088302 | 5.351 |
| w17 | 7 | -0.007127 | 5.681 |
| w18 | 6 | 0.057489 | -4.307 |
| w19 | 5 | 0.057272 | -0.338 |
| w20 | 11 | 0.063058 | -3.789 |
| w21 | 6 | 0.010772 | -16.82 |
| w22 | 5 | 0.103707 | 9.337 |
| w23 | 10 | -0.001161 | 1.965 |
| w24 | 7 | 0.036807 | 46.854 |
| w25 | 7 | 0.160407 | -0.894 |
| w26 | 12 | 0.000308 | -2.075 |
| w27 | 6 | 0.043739 | 27.243 |
| w28 | 11 | 0.032353 | 1.881 |
| w29 | 9 | -0.016592 | 32.999 |
| w30 | 15 | -0.049386 | -30.495 |
| w31 | 10 | 0.120294 | -1.194 |
| w32 | 3 | -0.107174 | -22.017 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.030695 | 6.707 |
| w18 | 5 | 0.003754 | -3.752 |
| w19 | 4 | 0.034704 | -9.355 |
| w20 | 5 | -0.051415 | -20.367 |
| w21 | 10 | 0.024022 | -15.82 |
| w22 | 2 | -0.039597 | 0.96 |
| w23 | 7 | -0.060344 | 12.883 |
| w24 | 10 | 0.067119 | 38.044 |
| w25 | 6 | 0.097011 | 1.601 |
| w26 | 16 | -0.02306 | -14.063 |
| w27 | 6 | 0.060722 | 8.869 |
| w28 | 11 | 0.085004 | 3.013 |
| w29 | 10 | 0.014273 | 4.18 |
| w30 | 12 | -0.022571 | -9.989 |
| w31 | 7 | 0.094591 | 2.049 |
| w32 | 10 | 0.002644 | -11.083 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.04353 | 3.746 |
| w23 | 7 | -0.052313 | -2.064 |
| w24 | 6 | -0.072054 | 35.598 |
| w25 | 4 | 0.051301 | 2.037 |
| w26 | 7 | -0.141236 | 1.359 |
| w27 | 5 | 0.049836 | 20.665 |
| w28 | 15 | 0.07754 | -5.874 |
| w29 | 9 | -0.005146 | 8.152 |
| w30 | 15 | -0.029921 | -23.443 |
| w31 | 7 | -0.005848 | 15.427 |
| w32 | 11 | -0.046815 | 11.564 |

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.073834 | 7.107 |
| w17 | 9 | 0.05876 | 6.397 |
| w18 | 2 | 0.076055 | 8.335 |
| w19 | 4 | 0.108732 | -1.188 |
| w20 | 6 | -0.008809 | -19.159 |
| w21 | 5 | 0.029924 | -3.974 |
| w22 | 2 | 0.026992 | 4.752 |
| w23 | 5 | -0.003185 | 3.271 |
| w24 | 9 | 0.135944 | 15.064 |
| w25 | 6 | 0.093308 | 1.943 |
| w26 | 16 | 0.19689 | 31.128 |
| w27 | 6 | 0.003784 | 3.749 |
| w28 | 12 | 0.037681 | 17.094 |
| w29 | 13 | -0.057993 | 31.301 |
| w30 | 15 | -0.020714 | -22.587 |
| w31 | 9 | 0.105612 | -2.27 |
| w32 | 7 | -0.036249 | 4.601 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.041153 | 1.407 |
| w18 | 2 | 0.111315 | 23.851 |
| w19 | 6 | 0.035576 | 1.881 |
| w20 | 7 | 0.040665 | -2.173 |
| w21 | 6 | -0.004308 | -4.301 |
| w22 | 4 | 0.016384 | 3.332 |
| w23 | 8 | -0.000621 | 18.869 |
| w24 | 9 | 0.01528 | 33.741 |
| w25 | 7 | 0.0869 | -1.253 |
| w26 | 11 | 0.035045 | 32.366 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.072423 | -2.263 |
| w29 | 8 | -0.019737 | 33.708 |
| w30 | 15 | -0.007806 | -13.488 |
| w31 | 11 | 0.194826 | -1.528 |
| w32 | 10 | -0.048916 | 40.232 |

- LTCUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 4 | -0.014354 | 10.542 |
| w3 | 6 | 0.022205 | 22.592 |
| w4 | 5 | 0.006172 | 74.403 |
| w5 | 6 | -0.035451 | 13.361 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.037037 | 4.312 |
| w8 | 10 | 0.005889 | -9.478 |
| w9 | 7 | 0.018071 | -16.852 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.038308 | 6.7 |
| w12 | 12 | 0.016057 | -6.762 |
| w13 | 6 | -0.08424 | 3.119 |
| w14 | 7 | -0.010195 | 16.56 |
| w15 | 9 | 0.026898 | 26.373 |
| w16 | 7 | 0.147916 | 36.121 |
| w17 | 8 | -0.053877 | 3.218 |
| w18 | 2 | 0.071769 | 0.316 |
| w19 | 7 | 0.151385 | 4.123 |
| w20 | 5 | -0.02956 | -19.155 |
| w21 | 2 | -0.052754 | 4.622 |
| w22 | 6 | 0.141779 | 9.8 |
| w23 | 8 | 0.022878 | 28.082 |
| w24 | 11 | 0.058366 | 14.479 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.004757 | -15.693 |
| w27 | 2 | -0.021687 | 0.513 |
| w28 | 6 | 0.025634 | -1.718 |
| w29 | 8 | 0.000214 | 15.626 |
| w30 | 16 | 0.005894 | -10.283 |
| w31 | 8 | 0.06798 | -1.778 |
| w32 | 11 | -0.06943 | -1.291 |

- w1 not run: the dates were not fetched (run the data tool).

```
  File "/home/user/trading-bot/trading-bot/data/coverage.py", line 100, in check
    raise DataNotFetched(f"{file_name}: {days} not fetched (no coverage in {path_for(data_dir)}): a backtest reads "
                         f"local data only; fetch these days first with the data tool, {tool or DATA_TOOL}")
data.coverage.DataNotFetched: fred_DGS10_1d.csv: <date> to <date> not fetched (no coverage in /home/user/trading-bot/trading-bot/local_data/coverage.yaml): a backtest reads local data only; fetch these days first with the data tool, trading-bot/tools/fetch_macro.py
```


## The regime (common/regime.md, A regime's measures)

29586 coin-days, 13421 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 63 of 440 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.6 % | 185 | 36.0 | 47.3 | 2777 | 0.169 % |
| choppy | 21.6 % | 262 | 22.0 | 24.4 | 3155 | 0.093 % |
| falling | 46.4 % | 225 | 60.0 | 61.0 | 7294 | 0.103 % |
| unknown | 2.5 % | 11 | 82.0 | 66.1 | 195 | 0.125 % |

**Agitation**: false changes 42 of 411 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 42.0 % | 211 | 56.0 | 58.9 | 5898 | 0.162 % |
| agitated | 29.7 % | 171 | 41.0 | 51.5 | 4013 | 0.079 % |
| unknown | 28.2 % | 272 | 19.0 | 30.7 | 3510 | 0.076 % |

**Regime**: false changes 78 of 720 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.2 % | 90 | 18.0 | 26.8 | 784 | 0.227 % |
| rising agitated | 14.4 % | 106 | 27.5 | 40.1 | 1325 | 0.089 % |
| choppy calm | 10.0 % | 138 | 19.0 | 21.3 | 1264 | 0.148 % |
| choppy agitated | 5.8 % | 89 | 19.0 | 19.4 | 1069 | 0.033 % |
| falling calm | 23.9 % | 173 | 28.0 | 40.9 | 3850 | 0.153 % |
| falling agitated | 9.5 % | 95 | 23.0 | 29.7 | 1619 | 0.102 % |
| unknown | 28.2 % | 272 | 19.0 | 30.7 | 3510 | 0.076 % |
