# Backtest of 058-02.b2_calm-range-position-continues_1d

- Plan: `../../../../03_test_plan/replay_night8_choppycalm_run/plans/058-02.b2_calm-range-position-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.072571 | 10.434 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.06178 | 24.913 |
| w5 | 8 | -0.100551 | -8.718 |
| w6 | 13 | 0.124334 | 32.478 |
| w7 | 0 | None | 0.0 |
| w8 | 9 | -0.011052 | 4.325 |
| w9 | 12 | 0.069756 | 9.534 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 29 | 0.064355 | 3.326 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 20 | 0.096983 | 32.673 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.142045 | 28.532 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | 0.077892 | 18.491 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 8 | -0.146406 | -2.988 |
| w6 | 16 | 0.031409 | 22.464 |
| w7 | 21 | 0.06174 | 6.254 |
| w8 | 7 | -0.12152 | -7.021 |
| w9 | 21 | -0.194309 | -17.354 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.002651 | 2.541 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | 0.023099 | -1.271 |
| w16 | 9 | 0.098394 | 45.701 |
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
| w3 | 12 | -0.103536 | -29.023 |
| w4 | 16 | -0.185979 | -16.955 |
| w5 | 25 | -0.032317 | -9.503 |
| w6 | 14 | -0.210301 | -20.579 |
| w7 | 17 | 0.110364 | 14.973 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.000124 | 7.804 |
| w11 | 0 | None | 0.0 |
| w12 | 37 | 0.031219 | 11.2 |
| w13 | 4 | -0.054509 | -4.426 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 18 | 0.032289 | 12.559 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 25 | 0.009829 | 4.271 |
| w20 | 0 | None | 0.0 |
| w21 | 17 | -0.021617 | -10.797 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | 0.044285 | 19.684 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 16 | -0.07766 | -28.388 |
| w2 | 3 | -0.146 | -2.526 |
| w3 | 16 | -0.064393 | -3.252 |
| w4 | 42 | 0.027479 | 7.087 |
| w5 | 51 | 0.006797 | 0.308 |
| w6 | 25 | 0.010834 | -7.582 |
| w7 | 3 | 0.108416 | 7.726 |
| w8 | 13 | -0.114431 | -8.878 |
| w9 | 13 | 0.07625 | -1.773 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 39 | -0.177271 | -11.576 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | 0.099115 | 20.645 |
| w16 | 21 | 0.013295 | -1.824 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 46 | 0.033942 | -15.602 |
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
| w1 | 6 | 0.013612 | 2.47 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.036522 | 0.0 |
| w4 | 0 | -0.071187 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | 0.184384 | 32.181 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.246124 | 50.252 |
| w11 | 0 | None | 0.0 |
| w12 | 48 | -0.060635 | -14.385 |
| w15 | 9 | -0.030324 | -2.3 |
| w16 | 5 | 0.057694 | 10.669 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.040372 | -1.844 |
| w19 | 22 | -0.005115 | 9.181 |
| w20 | 6 | 0.029759 | 3.305 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.194432 | 45.359 |
| w24 | 22 | -0.135799 | -8.637 |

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
| w1 | 30 | 0.087443 | 20.557 |
| w2 | 6 | 0.120435 | 11.805 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 29 | -0.160734 | -16.477 |
| w7 | 11 | -0.080952 | -4.478 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.069243 | 14.899 |
| w12 | 30 | -0.020542 | -21.485 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.091589 | 13.532 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.020021 | -5.753 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.066118 | 12.174 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 33 | -0.094587 | -19.759 |
| w24 | 2 | 0.007285 | 1.13 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 2023 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 68 | -0.570 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1903 | 0.170 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 52 | 0.071 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 1974 | 0.144 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 49 | 0.105 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 67 | -0.551 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1855 | 0.171 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 52 | 0.071 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 49 | 0.105 % |
