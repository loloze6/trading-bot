# Backtest of 059-01.b1_calm-swing-scaled-move-continues_1d

- Plan: `../../../../03_test_plan/replay_night8_risingagitated_run/plans/059-01.b1_calm-swing-scaled-move-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 57 | -0.091945 | -16.122 |
| w2 | 8 | 0.082639 | 19.26 |
| w3 | 31 | -0.171107 | -15.49 |
| w4 | 50 | -0.029233 | 36.163 |
| w5 | 68 | -0.054309 | -14.617 |
| w6 | 44 | 0.031089 | 57.19 |
| w7 | 48 | -0.014939 | -2.213 |
| w8 | 19 | 0.100707 | 39.052 |
| w9 | 28 | -0.083289 | -23.127 |
| w10 | 24 | 0.090214 | 37.985 |
| w11 | 0 | None | 0.0 |
| w12 | 48 | 0.022512 | 5.066 |
| w13 | 0 | None | 0.0 |
| w14 | 51 | 0.065676 | 58.628 |
| w15 | 10 | 0.152241 | 44.831 |
| w16 | 38 | 0.080137 | 23.32 |
| w17 | 36 | 0.078765 | 79.932 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | -0.074588 | -2.64 |
| w22 | 20 | -0.000465 | -6.149 |
| w23 | 33 | -0.017043 | -1.244 |
| w24 | 58 | -0.071501 | -3.106 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 50 | 0.010646 | 9.91 |
| w2 | 21 | 0.18841 | 49.518 |
| w3 | 3 | -0.210026 | -35.596 |
| w4 | 34 | -0.137531 | -16.075 |
| w5 | 61 | -0.143881 | -22.24 |
| w6 | 52 | -0.02993 | -16.61 |
| w7 | 47 | 0.059102 | 39.664 |
| w8 | 9 | -0.104431 | -12.402 |
| w9 | 48 | -0.078827 | -30.076 |
| w10 | 20 | 0.16921 | 80.455 |
| w11 | 2 | 0.337375 | 43.446 |
| w12 | 54 | -0.015207 | 0.386 |
| w13 | 18 | 0.062114 | 24.719 |
| w14 | 16 | -0.053643 | -1.66 |
| w15 | 58 | 0.047337 | 5.278 |
| w16 | 24 | 0.031014 | 42.361 |
| w17 | 6 | 0.000961 | -7.12 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.118657 | -1.51 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 58 | -0.171891 | -38.599 |
| w2 | 10 | 0.039522 | 15.625 |
| w3 | 53 | -0.086233 | -25.767 |
| w4 | 48 | -0.001651 | 0.441 |
| w5 | 32 | -0.099102 | -23.704 |
| w6 | 34 | -0.112294 | -25.16 |
| w7 | 55 | 0.019201 | 30.377 |
| w8 | 0 | None | 0.0 |
| w9 | 44 | -0.047278 | -20.425 |
| w10 | 27 | 0.030977 | 30.525 |
| w11 | 0 | None | 0.0 |
| w12 | 51 | 0.016979 | 5.956 |
| w13 | 6 | -0.048125 | -3.047 |
| w14 | 58 | -0.037823 | -3.003 |
| w15 | 0 | None | 0.0 |
| w16 | 33 | 0.054115 | 16.001 |
| w17 | 1 | -0.162477 | -11.495 |
| w18 | 0 | None | 0.0 |
| w19 | 42 | 0.048822 | 22.925 |
| w20 | 16 | 0.06771 | -0.563 |
| w21 | 17 | -0.065521 | 3.035 |
| w22 | 0 | None | 0.0 |
| w23 | 30 | 0.049152 | 15.643 |
| w24 | 20 | -0.371778 | -40.044 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 48 | -0.240739 | -41.129 |
| w2 | 3 | -0.107558 | -0.459 |
| w3 | 51 | -0.071699 | -24.426 |
| w4 | 64 | -0.030572 | -13.733 |
| w5 | 62 | -0.002381 | 8.372 |
| w6 | 69 | -0.121178 | -11.531 |
| w7 | 39 | -0.006188 | 12.255 |
| w8 | 20 | 0.050982 | 20.681 |
| w9 | 50 | -0.081941 | -20.714 |
| w10 | 23 | 0.062879 | 48.788 |
| w11 | 0 | None | 0.0 |
| w12 | 53 | -0.039078 | -13.407 |
| w14 | 48 | 0.04497 | 34.541 |
| w15 | 37 | -0.067412 | -7.916 |
| w16 | 32 | -0.010696 | -6.153 |
| w17 | 15 | -0.059916 | -4.644 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.119439 | 1.675 |
| w20 | 0 | None | 0.0 |
| w21 | 47 | 0.060544 | -18.544 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.251633 | 61.386 |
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
| w1 | 62 | -0.054947 | -4.881 |
| w2 | 49 | -0.027614 | 26.015 |
| w3 | 0 | 0.024737 | 0.0 |
| w4 | 0 | -0.014051 | 0.0 |
| w5 | 0 | -0.074739 | 0.0 |
| w6 | 25 | 0.007338 | 8.091 |
| w8 | 55 | -0.133017 | -17.4 |
| w9 | 60 | -0.019159 | -3.944 |
| w10 | 27 | 0.097196 | 36.854 |
| w11 | 0 | None | 0.0 |
| w12 | 58 | -0.095241 | -13.343 |
| w15 | 31 | -0.065848 | -16.517 |
| w16 | 24 | 0.036791 | 8.49 |
| w17 | 20 | 0.18407 | 107.663 |
| w18 | 7 | 0.002283 | -1.112 |
| w19 | 41 | 0.047181 | 22.318 |
| w20 | 15 | 0.021691 | 2.915 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 34 | 0.07059 | 36.825 |
| w24 | 53 | -0.114309 | -9.711 |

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
| w1 | 51 | 0.060947 | 6.815 |
| w2 | 12 | 0.037993 | 5.286 |
| w3 | 71 | -0.071972 | -4.499 |
| w4 | 60 | -0.092318 | -22.687 |
| w5 | 53 | -0.026506 | 0.594 |
| w6 | 60 | -0.07147 | -17.182 |
| w7 | 56 | -0.042806 | -5.795 |
| w8 | 36 | 0.028687 | 1.721 |
| w9 | 28 | -0.072936 | -23.966 |
| w10 | 23 | 0.050043 | 30.85 |
| w11 | 5 | -0.087041 | -13.269 |
| w12 | 32 | 0.08238 | 5.356 |
| w14 | 61 | -0.098115 | -20.322 |
| w15 | 47 | 0.055382 | 4.152 |
| w16 | 4 | 0.293848 | 63.081 |
| w17 | 8 | -0.04431 | -6.145 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.024741 | 5.738 |
| w20 | 2 | 0.140975 | -8.448 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 30 | -0.073178 | -24.058 |
| w24 | 23 | 0.088224 | 107.156 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 7779 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 2241 | 0.140 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1902 | 0.171 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 3636 | 0.011 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 7640 | 0.089 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 139 | -0.041 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 2201 | 0.133 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1855 | 0.179 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 3584 | 0.017 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 139 | -0.041 % |
