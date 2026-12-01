# Backtest of 038-01_calm-scaled-weekly-rise-continues_1d

- Plan: `../../../../03_test_plan/replay_night7_chopreversal_run/plans/038-01_calm-scaled-weekly-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.0155 | -8.251 |
| w2 | 1 | -0.179294 | -4.227 |
| w3 | 21 | -0.038122 | -24.628 |
| w4 | 33 | 0.138894 | 95.299 |
| w5 | 28 | -0.021598 | -19.393 |
| w6 | 34 | 0.055476 | 51.666 |
| w7 | 26 | 0.122526 | 3.695 |
| w8 | 18 | 0.189876 | 44.034 |
| w9 | 14 | 0.00344 | -2.559 |
| w10 | 22 | 0.091168 | 25.868 |
| w11 | 0 | None | 0.0 |
| w12 | 33 | 0.01312 | -2.952 |
| w13 | 0 | None | 0.0 |
| w14 | 29 | 0.008871 | -22.174 |
| w15 | 4 | 0.120459 | 46.488 |
| w16 | 30 | -0.027263 | -0.326 |
| w17 | 46 | -0.01981 | 44.516 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | -0.177626 | -11.286 |
| w22 | 10 | -0.009317 | -11.612 |
| w23 | 22 | 0.035184 | 10.278 |
| w24 | 28 | 0.087771 | 6.636 |

- ETHUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 32 | 0.079855 | 1.102 |
| w2 | 5 | -0.116589 | -4.904 |
| w3 | 1 | -0.025767 | -17.3 |
| w4 | 28 | -0.101895 | -1.591 |
| w5 | 27 | -0.165775 | -31.218 |
| w6 | 32 | -0.023166 | 18.574 |
| w7 | 22 | 0.006246 | -18.527 |
| w8 | 5 | -0.132277 | -12.319 |
| w9 | 30 | 0.004638 | 0.17 |
| w10 | 16 | 0.138983 | 56.923 |
| w11 | 4 | 0.355623 | 56.953 |
| w12 | 37 | -0.082989 | 5.565 |
| w13 | 16 | 0.06239 | 16.085 |
| w14 | 7 | -0.062309 | -6.357 |
| w15 | 32 | 0.153219 | 41.202 |
| w16 | 22 | 0.034278 | 44.324 |
| w17 | 6 | -0.169085 | -21.916 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.020232 | -1.462 |

- LTCUSD: 24 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 35 | 0.016675 | -5.192 |
| w2 | 1 | -0.127282 | -14.08 |
| w3 | 32 | -0.024046 | -4.754 |
| w4 | 34 | -0.041243 | -4.559 |
| w5 | 11 | 0.051506 | 1.635 |
| w6 | 33 | 0.00377 | 7.388 |
| w7 | 27 | -0.005627 | -16.719 |
| w8 | 0 | None | 0.0 |
| w9 | 27 | -0.046934 | -11.145 |
| w10 | 24 | 0.074906 | 28.896 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | 0.015167 | 10.019 |
| w13 | 6 | -0.02757 | -1.337 |
| w14 | 23 | -0.004243 | -23.456 |
| w15 | 0 | None | 0.0 |
| w16 | 24 | 0.027087 | 13.884 |
| w17 | 1 | -0.133768 | -9.071 |
| w18 | 0 | None | 0.0 |
| w19 | 27 | 0.004948 | -2.209 |
| w20 | 5 | 0.050416 | 0.08 |
| w21 | 10 | 0.035946 | 8.67 |
| w22 | 0 | None | 0.0 |
| w23 | 21 | 0.067667 | 35.301 |
| w24 | 10 | -0.047517 | -11.023 |

- XMRUSD: 23 of 24 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | -0.157149 | -27.98 |
| w2 | 0 | None | 0.0 |
| w3 | 44 | -0.09551 | -18.666 |
| w4 | 38 | -0.01053 | -1.435 |
| w5 | 22 | 0.177157 | 11.748 |
| w6 | 48 | -0.036628 | 12.293 |
| w7 | 21 | -0.020902 | -10.071 |
| w8 | 12 | 0.105817 | 18.243 |
| w9 | 32 | -0.034418 | -14.337 |
| w10 | 22 | 0.044033 | 43.836 |
| w11 | 0 | None | 0.0 |
| w12 | 24 | -0.052878 | -8.79 |
| w14 | 20 | -0.017236 | -11.298 |
| w15 | 30 | -0.009494 | -1.823 |
| w16 | 23 | 0.042584 | 29.405 |
| w17 | 7 | -0.206781 | -13.098 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | 0.073598 | 5.873 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.139157 | 24.243 |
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
| w1 | 28 | 0.068135 | -0.311 |
| w2 | 0 | -0.026503 | 0.0 |
| w3 | 0 | 0.016323 | 0.0 |
| w4 | 0 | -0.080112 | 0.0 |
| w5 | 0 | -0.001 | 0.0 |
| w6 | 19 | 0.076398 | 19.199 |
| w8 | 24 | -0.00941 | 3.982 |
| w9 | 34 | -0.057577 | -14.587 |
| w10 | 12 | 0.221594 | 73.984 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | -0.062827 | -9.336 |
| w15 | 26 | 0.073368 | 21.444 |
| w16 | 19 | 0.007457 | 7.795 |
| w17 | 15 | 0.172165 | 95.753 |
| w18 | 4 | 0.045935 | 3.686 |
| w19 | 20 | 0.033361 | 8.157 |
| w20 | 11 | 0.217152 | 25.345 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | 0.148894 | 51.849 |
| w24 | 31 | -0.067868 | -17.022 |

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
| w1 | 28 | -0.062565 | -5.939 |
| w2 | 0 | None | 0.0 |
| w3 | 30 | -0.085332 | -20.173 |
| w4 | 34 | -0.15306 | -18.346 |
| w5 | 31 | -0.010247 | -13.868 |
| w6 | 51 | -0.058163 | -1.947 |
| w7 | 26 | -0.043131 | -14.325 |
| w8 | 24 | 0.102636 | 24.084 |
| w9 | 22 | -0.082301 | -13.937 |
| w10 | 15 | 0.121032 | 46.55 |
| w11 | 4 | 0.146328 | 38.523 |
| w12 | 30 | 0.044498 | 2.881 |
| w14 | 20 | 0.018275 | -19.36 |
| w15 | 23 | 0.08255 | 22.244 |
| w16 | 5 | 0.245437 | 57.553 |
| w17 | 1 | -0.017595 | -0.504 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | -0.112124 | -7.756 |
| w24 | 17 | 0.155588 | 98.66 |

- w13 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 429 warm-up bars -- required_bars=475. 2x-required_bars was insufficient for this config; investigate before proceeding.
```


## The regime (common/regime.md, A regime's measures)

16922 coin-days, 4809 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 287 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 131 | 35.0 | 46.7 | 1457 | 0.233 % |
| choppy | 25.8 % | 176 | 21.0 | 24.8 | 1226 | 0.185 % |
| falling | 38.1 % | 119 | 39.0 | 54.1 | 2126 | 0.093 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 250 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 131 | 64.0 | 61.0 | 4728 | 0.161 % |
| agitated | 34.6 % | 109 | 44.0 | 53.7 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 81 | 0.001 % |

**Regime**: false changes 54 of 469 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.9 % | 78 | 19.0 | 30.1 | 1432 | 0.233 % |
| rising agitated | 15.9 % | 72 | 27.0 | 37.3 | 0 | - |
| choppy calm | 11.7 % | 95 | 19.0 | 20.9 | 1190 | 0.183 % |
| choppy agitated | 8.9 % | 75 | 20.0 | 20.2 | 0 | - |
| falling calm | 21.6 % | 84 | 27.0 | 43.6 | 2106 | 0.100 % |
| falling agitated | 9.7 % | 55 | 29.0 | 30.0 | 0 | - |
| unknown | 18.2 % | 149 | 19.0 | 20.7 | 81 | 0.001 % |
