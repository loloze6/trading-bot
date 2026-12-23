# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 201 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 29 | 0.01572 | -6.653 |
| w10 | 27 | 0.009092 | -1.402 |
| w11 | 21 | -0.004321 | -3.063 |
| w12 | 28 | -0.099452 | -14.103 |
| w13 | 37 | 0.053734 | 26.625 |
| w14 | 44 | -0.040449 | 3.978 |
| w15 | 42 | 0.167971 | 84.791 |
| w16 | 41 | -0.015428 | 20.775 |
| w17 | 34 | -0.017347 | -6.172 |
| w18 | 36 | -0.167018 | -23.48 |
| w19 | 17 | 0.030411 | -3.479 |
| w20 | 21 | -0.026102 | -7.298 |
| w21 | 18 | -0.126704 | -18.334 |
| w22 | 45 | -0.096898 | -8.847 |
| w23 | 27 | -0.050137 | 4.801 |
| w24 | 40 | -0.108496 | -14.454 |
| w25 | 32 | 0.038878 | 2.343 |
| w26 | 19 | -0.060421 | -7.902 |
| w27 | 33 | 0.287496 | 353.364 |
| w28 | 16 | -0.083635 | -7.979 |
| w29 | 28 | 0.163497 | 55.945 |
| w30 | 10 | -0.055885 | -8.854 |
| w31 | 28 | -0.073201 | -11.996 |
| w32 | 28 | 0.078407 | 23.301 |

- w8 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 429, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 74 warm-up bars -- required_bars=161, stable_bars=201 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

