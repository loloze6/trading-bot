# Backtest of 058-03.g1_calm-downtrend-weekly-continuation_1d

- Plan: `../../../../03_test_plan/replay_night8_fallingcalm_run/plans/058-03.g1_calm-downtrend-weekly-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 61 | -0.061129 | 28.584 |
| w2 | 9 | 0.086757 | 29.544 |
| w3 | 38 | -0.050122 | -23.793 |
| w4 | 7 | 0.227835 | 41.448 |
| w5 | 0 | None | 0.0 |
| w6 | 17 | -0.045993 | -16.443 |
| w7 | 58 | 0.079092 | 5.73 |
| w8 | 14 | 0.121566 | 16.863 |
| w9 | 23 | -0.260266 | -38.842 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 52 | 0.060202 | 22.185 |
| w15 | 0 | None | 0.0 |
| w16 | 20 | -0.00301 | -19.865 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.192262 | -17.152 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 50 | -0.002845 | 1.833 |
| w2 | 23 | 0.077965 | 59.581 |
| w3 | 1 | -0.240943 | -7.223 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 31 | 0.063022 | 2.813 |
| w7 | 54 | -0.036702 | -9.407 |
| w8 | 0 | None | 0.0 |
| w9 | 54 | 0.001438 | 21.064 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.093552 | 12.329 |
| w14 | 22 | -0.066569 | -7.207 |
| w15 | 0 | None | 0.0 |
| w16 | 11 | -0.020222 | 11.173 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 68 | 0.040024 | 43.198 |
| w2 | 8 | 0.021661 | 20.861 |
| w3 | 35 | -0.05462 | 8.286 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 38 | -0.038814 | -14.362 |
| w7 | 60 | 0.015004 | -0.253 |
| w8 | 0 | None | 0.0 |
| w9 | 52 | -0.001337 | 3.43 |
| w10 | 18 | 0.102819 | 25.647 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.002068 | -11.418 |
| w13 | 2 | 0.080036 | 8.379 |
| w14 | 59 | 0.060537 | -2.874 |
| w15 | 0 | None | 0.0 |
| w16 | 17 | 0.065092 | 36.291 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 15 | -0.067447 | -1.149 |
| w20 | 13 | 0.158763 | 34.412 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 15 | -0.014213 | 4.923 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 26 | -0.000841 | -0.61 |
| w2 | 0 | None | 0.0 |
| w3 | 39 | -0.139936 | -31.58 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | 0.30634 | 29.006 |
| w6 | 20 | -0.126515 | -1.019 |
| w7 | 53 | -0.037939 | -14.606 |
| w8 | 9 | 0.260999 | 27.22 |
| w9 | 42 | -0.064743 | 3.846 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | 0.088381 | 15.025 |
| w14 | 60 | 0.061211 | 16.493 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | 0.070638 | 13.197 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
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
| w1 | 57 | 0.01622 | 29.953 |
| w2 | 53 | -0.044514 | -2.119 |
| w3 | 0 | 0.127289 | 0.0 |
| w4 | 0 | 0.265839 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w8 | 68 | -0.07365 | -20.548 |
| w9 | 63 | -0.006636 | 21.961 |
| w10 | 11 | 0.064461 | 6.253 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w15 | 7 | 0.280159 | -7.327 |
| w16 | 17 | -0.022916 | 9.976 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 16 | 0.006424 | -5.745 |
| w20 | 6 | 0.177342 | 34.986 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.020563 | 18.097 |
| w24 | 20 | -0.060877 | -0.557 |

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
| w1 | 7 | -0.056303 | 10.097 |
| w2 | 8 | -0.05193 | -2.614 |
| w3 | 64 | -0.148403 | -20.687 |
| w4 | 67 | -0.090668 | -6.091 |
| w5 | 51 | 0.056882 | 1.85 |
| w6 | 31 | -0.024039 | 20.807 |
| w7 | 68 | -0.043621 | -20.642 |
| w8 | 33 | 0.124341 | 28.086 |
| w9 | 48 | 0.006798 | -18.617 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | 0.059316 | 3.46 |
| w14 | 71 | 0.064479 | 1.822 |
| w15 | 10 | 0.000646 | 8.581 |
| w16 | 7 | 0.249507 | 63.034 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.140975 | -7.734 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 3699 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 0 | - |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 78 | 0.674 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 3621 | 0.122 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 3647 | 0.138 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 52 | -0.182 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 75 | 0.675 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 3572 | 0.127 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 52 | -0.182 % |
