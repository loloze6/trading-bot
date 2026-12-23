# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 30 | 0.009256 | -39.607 |
| w10 | 27 | -0.119063 | -31.942 |
| w11 | 28 | 0.157621 | 74.608 |
| w12 | 19 | -0.07784 | -36.364 |
| w13 | 35 | -0.091676 | -35.473 |
| w14 | 31 | 0.061846 | 6.119 |
| w15 | 28 | 0.042656 | -85.067 |
| w16 | 31 | 0.238119 | 64.744 |
| w17 | 24 | -0.133621 | -15.4 |
| w18 | 30 | -0.025358 | -5.915 |
| w19 | 32 | 0.001523 | 29.148 |
| w20 | 33 | 0.00816 | 18.717 |
| w21 | 26 | -0.030437 | 44.865 |
| w22 | 35 | -0.119837 | -45.504 |
| w23 | 28 | -0.116735 | -49.278 |
| w24 | 39 | -0.030666 | -25.365 |
| w25 | 28 | -0.080411 | -29.702 |
| w26 | 25 | -0.016357 | -0.076 |
| w27 | 34 | 0.25128 | 107.155 |
| w28 | 27 | 0.065265 | -17.452 |
| w29 | 29 | 0.200511 | 62.661 |
| w30 | 29 | 0.01749 | 25.02 |
| w31 | 24 | -0.106001 | 7.754 |
| w32 | 26 | 0.297548 | -12.309 |

- w8 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 429, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 74 warm-up bars -- required_bars=91, stable_bars=91 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

