# Backtest of 061-01.g1.d1.d2.d3_calm-big-rise-longer-hold_1d

- Plan: `../../../../03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2.d3_calm-big-rise-longer-hold_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.02083 | -15.188 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 2 | 0.037309 | 25.556 |
| w5 | 3 | -0.042481 | -3.839 |
| w6 | 9 | 0.134983 | 68.76 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.066338 | 7.419 |
| w9 | 8 | -0.049136 | -15.425 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 9 | 0.110014 | 18.857 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 6 | -0.082053 | -24.487 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.057074 | -18.817 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.052755 | -20.501 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.075306 | -2.463 |
| w6 | 9 | -0.034677 | 27.279 |
| w7 | 5 | 0.109854 | -18.13 |
| w8 | 3 | -0.120373 | -10.201 |
| w9 | 9 | 0.026668 | -12.677 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.07447 | 1.164 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.009285 | -5.086 |
| w16 | 4 | 0.042315 | 45.538 |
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
| w3 | 5 | 0.144406 | -0.785 |
| w4 | 4 | 0.034253 | 10.393 |
| w5 | 13 | 0.161611 | 4.412 |
| w6 | 5 | -0.157974 | -16.428 |
| w7 | 5 | 0.102709 | -8.402 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.037409 | 20.023 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | 0.097865 | 6.039 |
| w13 | 2 | -0.091893 | -4.023 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | -0.032293 | -4.924 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 9 | 0.063551 | 25.505 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.024127 | 46.641 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.084352 | 30.991 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.018207 | -40.155 |
| w2 | 2 | 0.150365 | -5.931 |
| w3 | 2 | -0.017467 | -0.587 |
| w4 | 13 | 0.026681 | 19.296 |
| w5 | 19 | -0.036587 | -12.408 |
| w6 | 9 | 0.071538 | 8.605 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | -0.201989 | -12.356 |
| w9 | 6 | -0.076384 | -27.14 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.080588 | -25.311 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.102062 | 26.652 |
| w16 | 5 | -0.009525 | 15.38 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.15497 | 36.473 |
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
| w1 | 2 | 0.037994 | -10.214 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.082503 | 0.0 |
| w4 | 0 | -0.174514 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | 0.197083 | 25.468 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.200015 | 57.447 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | 0.083533 | -8.916 |
| w15 | 4 | 0.046378 | -0.856 |
| w16 | 4 | 0.072506 | 2.041 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.056601 | 0.004 |
| w19 | 8 | -0.069025 | 1.011 |
| w20 | 4 | -0.046132 | -4.864 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.267535 | 40.075 |
| w24 | 7 | -0.03659 | -14.362 |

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
| w1 | 8 | -0.04527 | -13.571 |
| w2 | 2 | -0.101884 | -4.497 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 13 | -0.170439 | -8.383 |
| w7 | 3 | -0.202936 | -22.07 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.088868 | 23.725 |
| w12 | 8 | 0.041369 | 34.519 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.057526 | 17.256 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.039587 | 1.178 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.169584 | -4.105 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.026825 | -1.924 |
| w24 | 5 | 0.010959 | 12.143 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 2315 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 256 | -0.318 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1909 | 0.203 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 150 | -0.035 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 2194 | 0.155 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 121 | -0.330 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 250 | -0.310 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1796 | 0.235 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 148 | -0.032 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 121 | -0.330 % |
