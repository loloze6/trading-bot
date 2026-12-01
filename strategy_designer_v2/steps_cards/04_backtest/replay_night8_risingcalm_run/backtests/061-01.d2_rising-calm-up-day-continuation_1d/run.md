# Backtest of 061-01.d2_rising-calm-up-day-continuation_1d

- Plan: `../../../../03_test_plan/replay_night8_risingcalm_run/plans/061-01.d2_rising-calm-up-day-continuation_1d.md`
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
| w4 | 25 | -0.006597 | 18.814 |
| w5 | 41 | -0.083484 | -18.092 |
| w6 | 14 | 0.009984 | 12.689 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | -0.011983 | -3.722 |
| w9 | 0 | None | 0.0 |
| w10 | 17 | -0.037983 | 34.992 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | -0.079662 | -17.895 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | 0.141329 | 37.32 |
| w16 | 3 | -0.115929 | -20.401 |
| w17 | 39 | -0.002977 | 132.845 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.06689 | -8.663 |
| w22 | 14 | -0.025948 | -3.964 |
| w23 | 28 | -0.049937 | 0.946 |
| w24 | 19 | 0.071745 | -8.388 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.016081 | -5.598 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 26 | 0.000467 | 15.867 |
| w5 | 32 | -0.12973 | -11.948 |
| w6 | 12 | -0.019867 | -0.09 |
| w7 | 0 | -0.097736 | 0.0 |
| w8 | 3 | -0.031338 | -0.591 |
| w9 | 0 | None | 0.0 |
| w10 | 17 | 0.0885 | 97.169 |
| w11 | 2 | 0.394338 | 38.317 |
| w12 | 35 | -0.012095 | 7.702 |
| w13 | 15 | -0.003351 | -1.88 |
| w14 | 0 | None | 0.0 |
| w15 | 31 | 0.00863 | 27.927 |
| w16 | 5 | -0.124513 | -18.65 |
| w17 | 5 | -0.083037 | -19.649 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.006179 | -2.212 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 4 | 0.018695 | 1.526 |
| w4 | 25 | -0.043263 | -8.673 |
| w5 | 8 | -0.098626 | -20.907 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.016813 | 0.16 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.069501 | -4.383 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 3 | -0.090187 | -17.574 |
| w17 | 1 | -0.133768 | -9.713 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.093556 | -14.19 |
| w24 | 16 | -0.157086 | -18.574 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | -0.122101 | -4.385 |
| w5 | 11 | -0.087543 | -6.177 |
| w6 | 18 | -0.089635 | -14.273 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 21 | -0.124231 | 44.713 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 20 | -0.005887 | -14.536 |
| w16 | 2 | -0.178257 | -19.296 |
| w17 | 6 | -0.236155 | -2.868 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.017154 | -19.827 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.151337 | -0.488 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | 0.289469 | 45.411 |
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
| w3 | 0 | -0.011407 | 0.0 |
| w4 | 0 | -0.117278 | 0.0 |
| w5 | 0 | -0.027493 | 0.0 |
| w6 | 17 | -0.200986 | -14.437 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.049942 | -4.231 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.237627 | -18.628 |
| w15 | 7 | 0.008588 | -1.815 |
| w16 | 0 | None | 0.0 |
| w17 | 17 | 0.126254 | 221.753 |
| w18 | 1 | None | -0.039 |
| w19 | 3 | -0.027742 | -10.658 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.038479 | -1.672 |
| w24 | 14 | 0.013711 | 0.525 |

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
| w1 | 2 | -0.087331 | -7.807 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.053916 | -2.037 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 21 | 0.068826 | 42.611 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.330117 | 31.538 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | -0.07056 | -4.3 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.034253 | 116.58 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 2194 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 2124 | 0.185 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 70 | 0.298 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 2118 | 0.162 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 76 | 0.927 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 2060 | 0.158 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 58 | 0.296 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 0 | - |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 76 | 0.927 % |
