# Backtest of 061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d

- Plan: `../../../../03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.075915 | -15.398 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.096751 | 19.224 |
| w5 | 2 | -0.069469 | -12.887 |
| w6 | 4 | 0.080664 | 47.506 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.035727 | 7.368 |
| w9 | 3 | 0.081081 | 5.417 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.114253 | 36.349 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | -0.012209 | -18.274 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.03728 | -24.885 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.042929 | 3.353 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.074816 | -12.739 |
| w6 | 4 | -0.162973 | 5.059 |
| w7 | 6 | -0.030183 | -2.229 |
| w8 | 1 | -0.01066 | -1.984 |
| w9 | 10 | -0.003944 | -20.978 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.123954 | -3.776 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.009883 | -0.135 |
| w16 | 5 | 0.038744 | 21.973 |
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
| w3 | 8 | 0.161685 | -19.508 |
| w4 | 7 | 0.186312 | 20.503 |
| w5 | 7 | 0.11966 | 14.356 |
| w6 | 6 | -0.093933 | -14.317 |
| w7 | 2 | 0.044728 | -5.846 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.081132 | 31.794 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | 0.04484 | -13.595 |
| w13 | 1 | -0.145845 | -1.092 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 8 | -0.013097 | -8.045 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | 0.071507 | 2.671 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.109645 | 23.73 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.073855 | 37.562 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.019716 | -15.619 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 11 | 0.144938 | 13.239 |
| w5 | 14 | -0.041443 | -33.833 |
| w6 | 5 | 0.013268 | 17.829 |
| w7 | 0 | None | 0.0 |
| w8 | 4 | -0.133631 | 1.239 |
| w9 | 4 | -0.05784 | -13.249 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.059885 | -32.695 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.058586 | 27.788 |
| w16 | 6 | -0.078091 | 7.13 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 0.112489 | 63.549 |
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
| w1 | 2 | 0.081785 | 1.007 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.029026 | 0.0 |
| w4 | 0 | -0.039686 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | 0.160961 | 12.044 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.181501 | 57.401 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.120939 | 1.891 |
| w15 | 3 | -0.006903 | -4.154 |
| w16 | 2 | 0.167296 | 9.664 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.012356 | -4.991 |
| w19 | 8 | -0.043883 | 18.294 |
| w20 | 2 | -0.022597 | 4.203 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.266675 | 68.571 |
| w24 | 9 | -0.075434 | -12.943 |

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
| w1 | 5 | 0.024216 | 0.163 |
| w2 | 2 | -0.060547 | -14.837 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 11 | -0.126862 | -24.875 |
| w7 | 1 | -0.060021 | -11.976 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | 0.043528 | 24.647 |
| w12 | 8 | -0.01118 | -26.292 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.037687 | 10.764 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.05831 | 3.683 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.199973 | 5.907 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.050901 | -9.292 |
| w24 | 2 | -0.005767 | 1.107 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 1044 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 39 | -0.790 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 986 | 0.287 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 19 | -0.263 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 1024 | 0.249 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 20 | -0.417 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 38 | -0.636 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 967 | 0.294 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 19 | -0.263 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 20 | -0.417 % |
