# Backtest of 061-01.g1.d1.d2_calm-big-rise-near-highs_1d

- Plan: `../../../../03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2_calm-big-rise-near-highs_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.026985 | -6.162 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.040812 | 30.254 |
| w5 | 6 | -0.072312 | -12.388 |
| w6 | 16 | 0.080044 | 47.661 |
| w7 | 0 | None | 0.0 |
| w8 | 6 | -0.086391 | 5.53 |
| w9 | 10 | -0.022374 | -2.592 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | 0.098877 | 18.66 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | -0.075145 | -9.188 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.046284 | -10.38 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.040628 | -9.424 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 7 | -0.077942 | -6.321 |
| w6 | 11 | -0.101303 | -2.088 |
| w7 | 9 | 0.036564 | -7.762 |
| w8 | 5 | -0.095519 | -6.506 |
| w9 | 13 | 0.032514 | -4.184 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.069977 | 1.394 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.010794 | -0.701 |
| w16 | 8 | 0.029358 | 42.127 |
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
| w3 | 8 | 0.152815 | -21.927 |
| w4 | 6 | 0.072282 | 7.845 |
| w5 | 24 | 0.139827 | 10.159 |
| w6 | 11 | -0.124161 | -14.183 |
| w7 | 8 | 0.090258 | -4.088 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.017871 | 17.085 |
| w11 | 0 | None | 0.0 |
| w12 | 25 | 0.069757 | -2.267 |
| w13 | 3 | -0.100564 | -3.142 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | -0.031499 | -0.706 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | 0.069896 | 9.692 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | -0.026539 | 8.687 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.040191 | 30.356 |
| w24 | 0 | None | 0.0 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | -0.010109 | -19.831 |
| w2 | 2 | 0.150365 | 0.987 |
| w3 | 10 | -0.001734 | -2.626 |
| w4 | 21 | 0.0325 | 30.702 |
| w5 | 34 | -0.028507 | -17.72 |
| w6 | 14 | 0.087577 | 16.05 |
| w7 | 0 | None | 0.0 |
| w8 | 8 | -0.18816 | -7.066 |
| w9 | 5 | -0.096219 | -12.211 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 21 | -0.091926 | -21.433 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.116871 | 21.241 |
| w16 | 10 | -0.025103 | 13.386 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 30 | 0.157515 | 33.085 |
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
| w1 | 4 | 0.059385 | -1.133 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.101846 | 0.0 |
| w4 | 0 | -0.124583 | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | 0.174554 | 26.175 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.186374 | 57.282 |
| w11 | 0 | None | 0.0 |
| w12 | 25 | 0.087746 | 2.183 |
| w15 | 8 | 0.044841 | -1.162 |
| w16 | 6 | 0.079746 | 7.712 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.036188 | -0.994 |
| w19 | 8 | -0.056107 | 10.022 |
| w20 | 6 | -0.056536 | -12.496 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.253958 | 49.622 |
| w24 | 10 | -0.054618 | -13.877 |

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
| w1 | 13 | -0.029957 | -4.947 |
| w2 | 2 | -0.088345 | -7.176 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 18 | -0.105324 | -9.392 |
| w7 | 4 | -0.198374 | -10.661 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.06522 | 10.533 |
| w12 | 17 | 0.040486 | -9.979 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.040552 | 7.57 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.045921 | 1.56 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.175347 | -2.109 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 20 | 0.029219 | -6.711 |
| w24 | 5 | 0.007573 | 3.347 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 1828 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 85 | -0.672 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1706 | 0.173 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 37 | 0.174 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 1793 | 0.156 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 35 | -1.019 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 84 | -0.602 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1672 | 0.194 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 37 | 0.174 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 35 | -1.019 % |
