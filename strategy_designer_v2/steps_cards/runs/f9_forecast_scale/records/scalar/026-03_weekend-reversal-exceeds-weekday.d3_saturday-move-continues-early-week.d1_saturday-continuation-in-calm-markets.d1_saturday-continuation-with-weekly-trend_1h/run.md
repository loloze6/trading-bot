# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 2 | 0.008467 | -0.441 |
| w3 | 20 | -0.032554 | 11.359 |
| w4 | 3 | 0.012556 | 2.359 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | -0.004568 | -3.316 |
| w7 | 6 | 0.003483 | -1.762 |
| w8 | 17 | -0.002506 | 9.176 |
| w9 | 13 | -0.006943 | 14.75 |
| w10 | 12 | 0.025888 | 21.608 |
| w11 | 3 | -0.003289 | 17.532 |
| w12 | 9 | 0.016772 | 18.828 |
| w13 | 14 | -0.000143 | -6.381 |
| w14 | 10 | 0.009763 | 18.4 |
| w15 | 14 | 0.001864 | 7.12 |
| w16 | 4 | -0.017042 | 3.68 |
| w17 | 5 | 0.030286 | 11.474 |
| w18 | 13 | 0.03704 | -7.466 |
| w19 | 15 | 0.02149 | -1.673 |
| w20 | 11 | 0.004646 | 24.945 |
| w21 | 16 | -0.016001 | -13.228 |
| w22 | 14 | 0.005457 | 1.688 |
| w23 | 19 | 0.010203 | 1.42 |
| w24 | 8 | 0.027133 | 28.791 |
| w25 | 2 | 0.01976 | 3.711 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.019683 | 10.995 |
| w28 | 11 | -0.013063 | 2.376 |
| w29 | 21 | 0.020309 | -8.977 |
| w30 | 6 | -0.003881 | -1.336 |
| w31 | 8 | 0.034662 | -3.606 |
| w32 | 9 | -0.002048 | -3.467 |

- w1 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 8976 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- LTCUSD: 27 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | 0.021066 | 0.0 |
| w7 | 0 | -0.008817 | 0.0 |
| w8 | 0 | -0.004658 | 0.0 |
| w9 | 0 | -0.025946 | 0.0 |
| w10 | 2 | -0.033899 | -0.823 |
| w11 | 6 | 0.005825 | 6.274 |
| w12 | 13 | -0.000245 | 5.898 |
| w13 | 6 | -0.00638 | 8.196 |
| w14 | 17 | -0.005309 | 23.074 |
| w15 | 8 | 0.007408 | -2.671 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.001631 | 11.572 |
| w18 | 8 | 0.028898 | -10.789 |
| w19 | 15 | 0.040109 | 7.58 |
| w20 | 10 | 0.038236 | 14.732 |
| w21 | 14 | 0.010176 | -12.913 |
| w22 | 15 | -0.028629 | 1.122 |
| w23 | 9 | -0.011771 | 2.482 |
| w24 | 20 | 0.027024 | 10.381 |
| w25 | 6 | 0.009583 | -4.568 |
| w26 | 3 | 0.003279 | 2.677 |
| w27 | 14 | 0.000974 | -9.31 |
| w28 | 2 | 0.019089 | 1.11 |
| w29 | 16 | 0.030529 | -6.78 |
| w30 | 12 | 0.008347 | -1.122 |
| w31 | 16 | 0.018523 | -1.255 |
| w32 | 18 | 0.001706 | -7.163 |

- w1 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 2967 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- w2 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 4248 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- w3 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 5740 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- w4 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 6761 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- w5 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 8664 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | -0.002785 | 0.0 |
| w10 | 11 | -0.027249 | 4.098 |
| w11 | 12 | 0.000575 | 27.591 |
| w12 | 8 | 0.011403 | 14.543 |
| w13 | 6 | -0.000187 | -0.163 |
| w14 | 22 | -0.004046 | 9.694 |
| w15 | 8 | 0.015135 | 5.479 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.005876 | 8.123 |
| w18 | 13 | 0.035833 | -4.567 |
| w19 | 19 | 0.041758 | 22.357 |
| w21 | 0 | 0.01222 | 0.0 |
| w22 | 0 | -0.00218 | 0.0 |
| w23 | 0 | -0.003626 | 0.0 |
| w24 | 10 | 0.072435 | 15.6 |
| w25 | 2 | -0.00877 | -7.061 |
| w26 | 7 | 0.022136 | 19.049 |
| w27 | 12 | 0.003699 | 10.873 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.010656 | -1.933 |
| w30 | 14 | -0.019243 | 1.168 |
| w31 | 14 | 0.000842 | 8.174 |
| w32 | 15 | -0.020038 | -2.821 |

- BCHUSD: 23 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.046002 | 2.544 |
| w11 | 10 | -0.024499 | -1.321 |
| w12 | 15 | -0.016361 | 6.844 |
| w13 | 4 | -0.002462 | 1.968 |
| w14 | 17 | 0.001938 | 23.819 |
| w15 | 8 | -0.016324 | 16.617 |
| w16 | 4 | -0.01574 | 2.446 |
| w17 | 13 | 0.005042 | 1.23 |
| w18 | 13 | 0.022642 | -6.511 |
| w19 | 17 | 0.024718 | 23.92 |
| w20 | 6 | -0.02539 | 6.329 |
| w21 | 14 | -0.010739 | -9.938 |
| w22 | 14 | 0.016775 | 4.009 |
| w23 | 10 | -0.008169 | -12.853 |
| w24 | 8 | -0.001341 | 5.455 |
| w25 | 2 | -0.001971 | 0.662 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.010441 | -4.349 |
| w28 | 5 | 0.083948 | -2.845 |
| w29 | 11 | 0.001166 | 1.04 |
| w30 | 11 | 0.002144 | -3.478 |
| w31 | 18 | 0.000274 | -10.366 |
| w32 | 11 | 0.005244 | 8.408 |

- w9 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 9422 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- ETHUSD: 28 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | -0.002507 | 1.693 |
| w6 | 10 | 0.021892 | 5.736 |
| w7 | 0 | -0.010359 | 0.0 |
| w8 | 0 | -0.001935 | 0.0 |
| w9 | 0 | -0.003834 | 0.0 |
| w10 | 10 | 0.020003 | 0.052 |
| w11 | 8 | -0.005709 | 15.995 |
| w12 | 17 | 0.015846 | 20.147 |
| w13 | 6 | 0.013221 | 2.332 |
| w14 | 12 | 0.017475 | 6.906 |
| w15 | 10 | -0.029108 | 5.932 |
| w16 | 2 | -0.009766 | 2.464 |
| w17 | 10 | -0.007279 | 3.889 |
| w18 | 10 | 0.047294 | -0.331 |
| w19 | 10 | 0.04318 | 3.212 |
| w20 | 9 | 0.031058 | 17.443 |
| w21 | 15 | -0.031694 | -1.929 |
| w22 | 11 | 0.034375 | 6.654 |
| w23 | 19 | 0.008743 | 0.568 |
| w24 | 8 | 0.017907 | 12.516 |
| w25 | 4 | 0.00734 | 8.17 |
| w26 | 2 | -0.001322 | 0.544 |
| w27 | 7 | 0.003264 | 3.41 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.006299 | -1.194 |
| w30 | 6 | 0.01199 | -1.87 |
| w31 | 17 | -0.012017 | -0.111 |
| w32 | 16 | 0.008004 | 0.389 |

- w4 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 8940 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.015807 | 7.246 |
| w14 | 4 | -0.00803 | 17.137 |
| w15 | 10 | -0.03823 | 10.958 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.010123 | 9.714 |
| w18 | 10 | 0.030473 | 0.177 |
| w19 | 13 | 0.041737 | 9.358 |
| w20 | 9 | -0.017976 | 3.005 |
| w21 | 14 | -0.022158 | -12.485 |
| w22 | 15 | -0.049729 | -4.981 |
| w23 | 14 | 0.006256 | 2.083 |
| w24 | 10 | 0.005589 | 9.165 |
| w25 | 4 | 0.012031 | 0.36 |
| w26 | 2 | 0.009307 | 2.203 |
| w27 | 12 | 0.018235 | 8.947 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.013705 | 0.623 |
| w30 | 12 | 0.014859 | -3.497 |
| w31 | 22 | -0.035849 | -10.915 |
| w32 | 10 | -0.010752 | 2.774 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.000708 | 3.68 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.005666 | -4.265 |
| w18 | 12 | 0.039645 | -5.798 |
| w19 | 16 | -0.011861 | 4.607 |
| w20 | 11 | 0.014531 | 6.701 |
| w21 | 20 | 0.005729 | -15.661 |
| w22 | 16 | -0.016501 | -4.54 |
| w23 | 19 | -0.008779 | -1.222 |
| w24 | 8 | -0.023415 | 8.747 |
| w25 | 2 | 0.007182 | -1.036 |
| w26 | 9 | 0.057339 | 4.081 |
| w27 | 14 | 0.010019 | -1.751 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.016656 | -16.398 |
| w30 | 8 | 0.030215 | 1.087 |
| w31 | 16 | 0.005741 | 5.949 |
| w32 | 16 | 0.001917 | 3.759 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | 0.01825 | 4.307 |
| w18 | 4 | 0.024014 | 2.493 |
| w19 | 14 | 0.035832 | 9.021 |
| w20 | 12 | 0.04195 | -16.237 |
| w21 | 9 | 0.004327 | -8.653 |
| w22 | 19 | -0.026405 | -8.716 |
| w23 | 17 | -0.009382 | -7.923 |
| w24 | 10 | -0.009595 | 4.555 |
| w25 | 4 | -0.007212 | -0.794 |
| w26 | 10 | 0.05269 | 1.896 |
| w27 | 10 | 0.003889 | 8.971 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.024557 | -4.008 |
| w30 | 16 | 0.033002 | -4.167 |
| w31 | 16 | -0.01346 | -10.289 |
| w32 | 12 | 0.008553 | -5.329 |

- TRXUSD: 15 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | 0.029557 | -18.638 |
| w19 | 22 | -0.023331 | 1.782 |
| w20 | 1 | 0.017024 | 0.223 |
| w21 | 16 | 0.017181 | -7.83 |
| w22 | 11 | -0.00045 | -1.032 |
| w23 | 18 | -0.025502 | 4.682 |
| w24 | 19 | 0.019755 | -6.593 |
| w25 | 12 | 0.02627 | 21.138 |
| w26 | 20 | -0.001135 | 32.88 |
| w27 | 10 | -0.005566 | -13.791 |
| w28 | 2 | -0.012674 | -0.731 |
| w29 | 12 | 0.01648 | 3.435 |
| w30 | 20 | -0.009541 | -5.458 |
| w31 | 26 | -0.040376 | -18.877 |
| w32 | 18 | -0.016723 | 3.698 |

- w17 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 9418 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```


# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE as DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | 0.003395 | -3.243 |
| w20 | 15 | 0.011498 | 9.337 |
| w21 | 14 | -0.004489 | -8.0 |
| w22 | 16 | -0.014131 | 0.681 |
| w23 | 12 | 0.012447 | -3.86 |
| w24 | 11 | 0.013838 | 13.16 |
| w25 | 2 | 0.001804 | -0.742 |
| w26 | 5 | 0.053715 | 2.202 |
| w27 | 11 | -0.001602 | -6.971 |
| w28 | 6 | 0.037183 | 5.451 |
| w29 | 24 | -0.005711 | -10.639 |
| w30 | 6 | 0.017174 | -2.044 |
| w31 | 6 | -0.042606 | 0.855 |
| w32 | 15 | -0.004321 | -1.598 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | 0.014187 | 0.215 |
| w24 | 12 | 0.001523 | -0.834 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.048223 | 10.506 |
| w27 | 14 | -0.003264 | 6.626 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.011571 | -11.62 |
| w30 | 10 | 0.009041 | -0.82 |
| w31 | 27 | 0.004481 | -7.739 |
| w32 | 16 | -0.013895 | -9.87 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.003795 | -4.968 |
| w25 | 4 | 0.042515 | 0.221 |
| w26 | 9 | 0.031373 | 11.25 |
| w27 | 10 | 0.022527 | 18.514 |
| w28 | 11 | 0.078922 | 17.253 |
| w29 | 20 | -0.008032 | -11.663 |
| w30 | 11 | -0.012201 | -2.338 |
| w31 | 20 | -0.012428 | -0.044 |
| w32 | 6 | -0.003561 | -0.475 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.032833 | 3.439 |
| w28 | 14 | 0.020127 | -8.816 |
| w29 | 22 | 0.035945 | -11.746 |
| w30 | 16 | 0.013623 | -8.085 |
| w31 | 20 | 0.026183 | 8.375 |
| w32 | 12 | 0.010311 | -7.236 |

- ZECUSD: 25 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.007384 | 0.0 |
| w9 | 0 | -0.006007 | 0.0 |
| w10 | 8 | 0.026569 | -3.117 |
| w11 | 12 | 0.015805 | 16.8 |
| w12 | 6 | -0.015768 | 2.934 |
| w13 | 4 | -0.016877 | 21.166 |
| w14 | 12 | 0.023425 | 3.997 |
| w15 | 8 | -0.007388 | 23.452 |
| w16 | 4 | 0.030934 | 0.955 |
| w17 | 9 | -0.008055 | 2.626 |
| w18 | 13 | -0.021989 | -20.389 |
| w19 | 6 | -0.013305 | 4.337 |
| w20 | 12 | 0.007907 | 9.333 |
| w21 | 16 | -0.014152 | -5.51 |
| w22 | 25 | -0.012071 | -10.459 |
| w23 | 10 | -0.003944 | -0.546 |
| w24 | 19 | 0.008643 | 0.127 |
| w25 | 4 | 0.010695 | -3.896 |
| w26 | 2 | 0.001134 | 2.974 |
| w27 | 7 | 0.003538 | 4.665 |
| w28 | 6 | 0.053779 | -1.17 |
| w29 | 23 | 0.012198 | -10.422 |
| w30 | 6 | -0.011123 | 3.158 |
| w31 | 14 | 0.011436 | 18.228 |
| w32 | 13 | -0.004779 | -0.053 |

- w7 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 9318 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.020726 | 0.0 |
| w9 | 0 | 0.000953 | 0.0 |
| w10 | 12 | -0.020671 | 15.853 |
| w11 | 12 | -0.017552 | 7.505 |
| w12 | 14 | 0.005719 | 3.796 |
| w13 | 2 | -0.012675 | 1.728 |
| w14 | 28 | 0.001384 | -3.612 |
| w15 | 8 | -0.018747 | 4.927 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.023326 | 4.405 |
| w18 | 20 | 0.032572 | -23.704 |
| w19 | 13 | -0.00208 | 4.334 |
| w20 | 4 | 0.019665 | 1.384 |
| w21 | 22 | -0.009332 | -11.28 |
| w22 | 19 | 0.030762 | -4.325 |
| w23 | 12 | -0.022787 | 1.756 |
| w24 | 16 | -0.033478 | -8.383 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.0775 | 1.65 |
| w27 | 11 | -0.001044 | -2.279 |
| w28 | 8 | 0.037517 | 15.933 |
| w29 | 6 | 0.005152 | 1.088 |
| w30 | 8 | -0.003268 | -1.696 |
| w31 | 10 | 0.073376 | 19.195 |
| w32 | 14 | -0.000404 | 14.47 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 22 | -0.004814 | -8.113 |
| w20 | 9 | 0.020869 | -4.363 |
| w21 | 12 | 0.016789 | -12.002 |
| w22 | 11 | 0.008939 | 6.12 |
| w23 | 13 | 0.021056 | 5.879 |
| w24 | 13 | 0.018791 | 4.801 |
| w25 | 4 | 0.015199 | 1.624 |
| w26 | 4 | -0.003704 | -1.271 |
| w27 | 13 | 0.025283 | 9.085 |
| w28 | 4 | 0.000438 | -2.283 |
| w29 | 12 | 0.026968 | -3.232 |
| w30 | 6 | 0.014999 | -6.39 |
| w31 | 21 | -0.004038 | -1.56 |
| w32 | 10 | 0.018058 | 11.128 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | -0.021988 | 3.589 |
| w21 | 10 | 0.021424 | -12.941 |
| w22 | 18 | -0.017357 | 1.621 |
| w23 | 12 | -0.000417 | -5.522 |
| w24 | 8 | -0.025231 | 4.568 |
| w25 | 8 | 0.020891 | -0.927 |
| w26 | 6 | -0.012618 | -10.998 |
| w27 | 10 | -0.022304 | -2.822 |
| w28 | 6 | 0.017004 | -0.118 |
| w29 | 25 | -0.000197 | 3.639 |
| w30 | 10 | 0.054127 | 9.933 |
| w31 | 14 | -0.041078 | -11.146 |
| w32 | 12 | -0.005609 | 0.135 |


# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../steps/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.02231 | -0.975 |
| w23 | 16 | -0.004283 | -2.396 |
| w24 | 19 | 0.01927 | 23.778 |
| w25 | 4 | 0.025514 | -3.927 |
| w26 | 6 | 0.039997 | 6.197 |
| w27 | 18 | -0.006458 | -2.088 |
| w28 | 17 | 0.065272 | 6.745 |
| w29 | 32 | 0.004132 | -13.189 |
| w30 | 11 | 0.028304 | -0.888 |
| w31 | 16 | -0.021075 | -6.443 |
| w32 | 9 | -0.005362 | -4.084 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | 0.006752 | -1.538 |
| w25 | 2 | 0.000935 | 0.796 |
| w26 | 3 | 0.05056 | 5.354 |
| w27 | 14 | -0.000951 | -3.28 |
| w28 | 6 | 0.025577 | -3.708 |
| w29 | 18 | -0.007795 | -3.78 |
| w30 | 9 | -0.01673 | -2.367 |
| w31 | 18 | -0.0318 | -0.3 |
| w32 | 12 | -0.018813 | 17.717 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 7 | 0.030321 | 2.36 |
| w31 | 14 | -0.027621 | -8.552 |
| w32 | 9 | -0.001138 | 14.553 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 16 | 0.030111 | 20.551 |
| w20 | 3 | 0.003382 | 1.411 |
| w21 | 10 | 0.003429 | -13.284 |
| w22 | 4 | -0.022001 | -3.633 |
| w23 | 11 | 0.019701 | 4.694 |
| w24 | 10 | 0.026079 | 10.66 |
| w25 | 2 | 0.007462 | 16.693 |
| w26 | 10 | 0.064795 | -3.58 |
| w27 | 16 | 0.021376 | -0.804 |
| w28 | 8 | 0.013593 | 1.385 |
| w29 | 23 | -0.011468 | -11.279 |
| w30 | 7 | 0.015983 | 2.934 |
| w31 | 6 | -0.027339 | 1.503 |
| w32 | 12 | -0.011217 | -6.754 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.0024 | -3.715 |
| w21 | 19 | -0.01539 | -18.266 |
| w22 | 10 | -0.034149 | -0.57 |
| w23 | 13 | -0.000533 | 9.693 |
| w24 | 10 | 0.030761 | 4.048 |
| w25 | 4 | 0.041252 | 5.279 |
| w26 | 6 | 0.05899 | 4.634 |
| w27 | 14 | 0.023171 | 25.644 |
| w28 | 10 | 0.040428 | 3.476 |
| w29 | 20 | -0.009447 | -7.772 |
| w30 | 6 | 0.012959 | -4.515 |
| w31 | 18 | -0.034313 | -2.907 |
| w32 | 14 | -0.003096 | 1.395 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.01625 | 4.017 |
| w31 | 7 | 0.010184 | 9.995 |
| w32 | 14 | 0.006309 | 4.738 |

- DOGEUSD: 15 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.019638 | -13.011 |
| w19 | 21 | 0.036443 | -7.205 |
| w20 | 10 | 0.03187 | 12.104 |
| w21 | 10 | -0.007523 | -5.122 |
| w22 | 14 | 0.004032 | 17.334 |
| w23 | 16 | 0.004999 | -0.853 |
| w24 | 11 | 0.021089 | 10.26 |
| w25 | 6 | 0.001357 | 7.606 |
| w26 | 2 | -0.016558 | -0.828 |
| w27 | 5 | -0.001169 | -4.805 |
| w28 | 12 | -0.001859 | -4.961 |
| w29 | 20 | 0.01362 | -6.361 |
| w30 | 6 | 0.002612 | -2.415 |
| w31 | 27 | 0.010391 | -6.617 |
| w32 | 12 | 0.007747 | -7.28 |

- w17 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 9315 warm-up bars -- required_bars=9480, stable_bars=9480 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 12 | 0.006912 | -0.937 |
| w28 | 20 | 0.109628 | 7.822 |
| w29 | 19 | 0.008129 | -1.802 |
| w30 | 11 | 0.022029 | 0.387 |
| w31 | 16 | -0.01339 | -6.955 |
| w32 | 19 | 0.006526 | -1.063 |


