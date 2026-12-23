# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 182 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 34 | 0.084762 | 18.539 |
| w10 | 28 | 0.15547 | 21.909 |
| w11 | 29 | 0.037282 | 7.829 |
| w12 | 29 | -0.068097 | -15.745 |
| w13 | 18 | 0.131907 | 10.145 |
| w14 | 25 | -0.020535 | -20.386 |
| w15 | 31 | 0.102817 | 103.696 |
| w16 | 30 | 0.176936 | 6.217 |
| w17 | 40 | 0.002312 | 15.812 |
| w18 | 48 | -0.118191 | -16.202 |
| w19 | 27 | 0.04203 | -10.819 |
| w20 | 43 | -0.051269 | 8.984 |
| w21 | 34 | 0.000379 | 1.942 |
| w22 | 29 | 0.002859 | -8.831 |
| w23 | 30 | 0.080754 | 26.273 |
| w24 | 34 | -0.07343 | 5.143 |
| w25 | 37 | -0.005026 | 4.807 |
| w26 | 39 | -0.021082 | -27.8 |
| w27 | 30 | -0.029177 | -48.338 |
| w28 | 38 | -0.080959 | -1.577 |
| w29 | 27 | 0.183867 | 67.299 |
| w30 | 41 | -0.075218 | 6.473 |
| w31 | 36 | -0.105984 | -31.081 |
| w32 | 34 | -0.095322 | -50.198 |

- w8 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 429, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 74 warm-up bars -- required_bars=114, stable_bars=182 loaded (a hole in the loaded history?); the prefetch was insufficient for this config; investigate before proceeding.
```

