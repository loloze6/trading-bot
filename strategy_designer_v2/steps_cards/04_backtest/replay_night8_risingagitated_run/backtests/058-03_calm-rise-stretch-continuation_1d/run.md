# Backtest of 058-03_calm-rise-stretch-continuation_1d

- Plan: `../../../../03_test_plan/replay_night8_risingagitated_run/plans/058-03_calm-rise-stretch-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 27 | -0.097096 | 1.018 |
| w5 | 14 | 0.067271 | 4.215 |
| w6 | 20 | -0.06453 | 11.033 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.085308 | -3.135 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.097449 | 31.387 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.179618 | -8.89 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.157326 | 48.007 |
| w16 | 3 | -0.118085 | -0.774 |
| w17 | 38 | 0.052846 | 96.912 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | -0.068256 | 1.253 |
| w22 | 8 | -0.020322 | -3.732 |
| w23 | 26 | -0.012433 | 3.746 |
| w24 | 14 | -0.010796 | -7.946 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 27 | -0.134452 | -3.566 |
| w5 | 22 | -0.137693 | -20.895 |
| w6 | 18 | -0.055175 | 1.125 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | -0.031941 | -1.238 |
| w9 | 0 | None | 0.0 |
| w10 | 17 | 0.143692 | 65.83 |
| w11 | 4 | 0.365894 | 49.834 |
| w12 | 38 | 0.004256 | -0.832 |
| w13 | 10 | 0.030121 | 11.333 |
| w14 | 0 | None | 0.0 |
| w15 | 27 | 0.13319 | 36.746 |
| w16 | 5 | -0.112947 | -6.725 |
| w17 | 5 | -0.051724 | -12.626 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.089601 | -7.592 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 1 | -0.068582 | -0.011 |
| w4 | 21 | 0.004078 | -1.938 |
| w5 | 1 | -0.068275 | -6.414 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.094195 | -7.676 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.099938 | -0.489 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 1 | -0.13009 | -3.6 |
| w17 | 1 | -0.133768 | -6.035 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.103044 | -14.816 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.097077 | -9.18 |
| w24 | 14 | -0.178873 | -26.614 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 19 | -0.108279 | -12.867 |
| w5 | 1 | -0.054376 | -1.435 |
| w6 | 23 | -0.215899 | -13.192 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 22 | 0.012317 | 24.782 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 15 | -0.032338 | -4.179 |
| w16 | 2 | -0.135362 | -6.25 |
| w17 | 11 | -0.165934 | -6.727 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.233803 | 47.221 |
| w24 | 0 | None | 0.0 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 364 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```

- XRPUSD: 21 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.092046 | 0.0 |
| w4 | 0 | -0.107537 | 0.0 |
| w5 | 0 | -0.0162 | 0.0 |
| w6 | 12 | -0.221157 | -14.332 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.024833 | 0.055 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.208283 | -7.081 |
| w15 | 7 | -0.103568 | -6.796 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.215065 | 125.403 |
| w18 | 0 | -0.005108 | 0.0 |
| w19 | 1 | -0.06966 | -1.734 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.126882 | -2.108 |
| w24 | 9 | -0.045537 | -8.474 |

- w7 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 347 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 228 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```

- w14 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 470 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```

- ZECUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | -0.048542 | -0.813 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 18 | 0.063479 | 36.776 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.185776 | 4.101 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | -0.002695 | 4.412 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.093442 | 93.043 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 1471 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 1460 | 0.256 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 11 | 0.192 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 1436 | 0.260 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 35 | 0.096 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 1432 | 0.259 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 4 | 0.452 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 0 | - |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 35 | 0.096 % |
