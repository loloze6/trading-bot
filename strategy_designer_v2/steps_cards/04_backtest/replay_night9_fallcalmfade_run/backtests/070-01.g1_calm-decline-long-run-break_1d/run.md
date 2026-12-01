# Backtest of 070-01.g1_calm-decline-long-run-break_1d

- Plan: `../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1_calm-decline-long-run-break_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.090213 | -12.473 |
| w2 | 1 | -0.012666 | -0.16 |
| w3 | 11 | -0.131012 | -16.675 |
| w4 | 1 | 0.006236 | -0.477 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | 0.042071 | -1.082 |
| w7 | 11 | 0.14087 | 18.691 |
| w8 | 1 | -0.078295 | -5.068 |
| w9 | 5 | -0.081176 | -6.861 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 16 | 0.024216 | 20.566 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | 0.066736 | 9.722 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.127829 | -7.538 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.00473 | -0.438 |
| w2 | 5 | 0.062567 | 10.243 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | -0.014654 | -7.551 |
| w7 | 12 | 0.201129 | 38.747 |
| w8 | 0 | None | 0.0 |
| w9 | 15 | 0.076692 | 15.674 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.060685 | 11.11 |
| w15 | 0 | None | 0.0 |
| w16 | 4 | 0.042748 | 4.427 |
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
| w1 | 15 | 0.137017 | 21.983 |
| w2 | 3 | 0.138401 | 12.651 |
| w3 | 9 | 0.044887 | -2.311 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | 0.056192 | 2.225 |
| w7 | 15 | 0.092777 | 17.897 |
| w8 | 0 | None | 0.0 |
| w9 | 10 | -0.107657 | -14.09 |
| w10 | 2 | 0.002732 | -1.067 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.021459 | -1.98 |
| w13 | 0 | None | 0.0 |
| w14 | 17 | 0.222612 | 63.915 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | 0.024098 | 1.643 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.005493 | -0.394 |
| w20 | 2 | 0.058269 | 3.547 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.080664 | -11.067 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.022256 | -0.728 |
| w2 | 0 | None | 0.0 |
| w3 | 9 | 0.063785 | 5.751 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.065001 | -6.328 |
| w7 | 12 | 0.28974 | 47.255 |
| w8 | 1 | -0.051063 | -3.258 |
| w9 | 12 | -0.061425 | -7.793 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.083803 | -6.828 |
| w14 | 14 | 0.052209 | 13.346 |
| w15 | 0 | None | 0.0 |
| w16 | 1 | 0.017783 | 0.707 |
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
| w1 | 14 | 0.038429 | 6.127 |
| w2 | 2 | -0.123966 | 16.515 |
| w3 | 0 | -0.004545 | 0.0 |
| w4 | 0 | 0.011389 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w8 | 19 | 0.179464 | 25.887 |
| w9 | 16 | 0.051865 | 9.591 |
| w10 | 4 | -0.047132 | -7.157 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w15 | 2 | 0.039037 | 3.452 |
| w16 | 5 | 0.024331 | 2.244 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.011238 | -0.924 |
| w20 | 1 | 0.177847 | 11.899 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.037389 | -4.855 |
| w24 | 7 | -0.014255 | -0.228 |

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
| w2 | 1 | -0.045816 | -2.262 |
| w3 | 19 | 0.006651 | 4.314 |
| w4 | 15 | 0.099663 | 11.579 |
| w5 | 12 | -0.051369 | -6.344 |
| w6 | 5 | -0.055223 | -8.542 |
| w7 | 16 | 0.099711 | 19.057 |
| w8 | 11 | 0.073226 | 5.526 |
| w9 | 10 | -0.054767 | -5.624 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.0062 | -0.416 |
| w14 | 18 | 0.128544 | 32.802 |
| w15 | 1 | 0.095846 | 5.847 |
| w16 | 1 | -0.041094 | -3.856 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.140975 | 6.613 |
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

16922 coin-days, 470 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 0 | - |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 0 | - |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 470 | 0.761 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 470 | 0.761 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 0 | - |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 0 | - |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 0 | - |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 470 | 0.761 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 0 | - |
