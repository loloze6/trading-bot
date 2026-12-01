# Backtest of 061-01.g1_choppy-calm-day-follow-through_1d

- Plan: `../../../../03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1_choppy-calm-day-follow-through_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.008723 | -15.286 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 8 | 0.019395 | 26.785 |
| w5 | 5 | 0.069542 | -17.85 |
| w6 | 21 | 0.04299 | 28.771 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | -0.112914 | 6.461 |
| w9 | 15 | -0.013978 | -6.852 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 36 | 0.05261 | -17.957 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 18 | -0.046667 | 30.868 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.091518 | -17.272 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | 0.075281 | 7.086 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 9 | -0.036638 | 2.28 |
| w6 | 15 | -0.152489 | -2.13 |
| w7 | 22 | -0.00432 | 2.168 |
| w8 | 4 | -0.095899 | -3.97 |
| w9 | 15 | 0.03951 | -19.378 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.15281 | -0.549 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.045122 | -2.285 |
| w16 | 8 | 0.01845 | 35.995 |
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
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 13 | 0.088051 | -38.421 |
| w4 | 12 | -0.021614 | -24.96 |
| w5 | 27 | 0.070498 | 3.222 |
| w6 | 12 | -0.062576 | -14.519 |
| w7 | 17 | 0.079508 | 13.338 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.11523 | 24.039 |
| w11 | 0 | None | 0.0 |
| w12 | 33 | 0.061891 | 10.413 |
| w13 | 2 | -0.137992 | -4.48 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 15 | 0.012331 | 21.439 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 23 | -0.003237 | -1.668 |
| w20 | 0 | None | 0.0 |
| w21 | 17 | -0.030275 | 13.116 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.034359 | 33.706 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.091149 | -10.494 |
| w2 | 3 | 0.022486 | -2.534 |
| w3 | 11 | -0.007783 | -1.527 |
| w4 | 27 | -0.02298 | 12.027 |
| w5 | 43 | 0.016359 | 23.23 |
| w6 | 18 | 0.020836 | -4.591 |
| w7 | 3 | 0.100049 | 7.212 |
| w8 | 14 | -0.193833 | -9.043 |
| w9 | 12 | 0.080567 | -14.221 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 30 | -0.027656 | -19.678 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.013483 | 23.831 |
| w16 | 11 | -0.049804 | 12.651 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 33 | 0.062289 | -19.138 |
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
| w1 | 5 | 0.02887 | -3.943 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | 0.157806 | 0.0 |
| w4 | 0 | -0.179177 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | 0.156428 | 21.351 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.109348 | 47.269 |
| w11 | 0 | None | 0.0 |
| w12 | 45 | 0.031377 | -21.508 |
| w15 | 8 | 0.034656 | -3.173 |
| w16 | 6 | 0.076713 | 5.539 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.112412 | -5.457 |
| w19 | 16 | -0.15636 | 34.679 |
| w20 | 6 | -0.060887 | -6.27 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.226519 | 53.088 |
| w24 | 18 | -0.002414 | 6.996 |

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
| w1 | 25 | 0.03552 | 19.0 |
| w2 | 3 | -0.104618 | -14.239 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 22 | -0.179246 | -1.212 |
| w7 | 6 | -0.175782 | -15.15 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.047077 | 9.099 |
| w12 | 26 | 0.000416 | -42.891 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | -0.012048 | 10.352 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.054679 | -7.383 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.092682 | -22.212 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 21 | 0.011668 | -0.317 |
| w24 | 4 | 0.008176 | 5.154 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 2064 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 98 | -0.666 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1900 | 0.127 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 66 | -0.123 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 2018 | 0.079 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 46 | 0.179 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 96 | -0.708 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1856 | 0.127 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 66 | -0.123 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 46 | 0.179 % |
