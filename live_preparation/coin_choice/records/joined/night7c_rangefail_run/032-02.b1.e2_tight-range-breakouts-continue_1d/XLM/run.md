# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 121 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | -0.071968 | 0.0 |
| w11 | 2 | -0.042575 | -1.394 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.073552 | 0.0 |
| w14 | 6 | -0.00922 | -2.616 |
| w15 | 2 | 0.407301 | 22.11 |
| w16 | 2 | 0.103414 | 0.842 |
| w17 | 0 | 0.094127 | 0.0 |
| w18 | 1 | -0.380128 | -2.962 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.004922 | 1.078 |
| w23 | 0 | -0.106001 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.214172 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.239871 | 80.463 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.013212 | -1.444 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | 0.329476 | 0.0 |

- w8 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 429, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 74 warm-up bars -- required_bars=81, stable_bars=121 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

