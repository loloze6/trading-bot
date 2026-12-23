# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.082587 | 7.822 |
| w18 | 2 | -0.051804 | 0.787 |
| w19 | 2 | -0.068335 | 0.875 |
| w20 | 6 | 0.091497 | 22.31 |
| w21 | 2 | 0.030351 | -17.638 |
| w22 | 6 | -0.046556 | -12.951 |
| w23 | 3 | -0.028554 | -0.624 |
| w24 | 6 | 0.015997 | 4.001 |
| w25 | 3 | -0.023066 | -1.891 |
| w26 | 5 | 0.020004 | 0.252 |
| w27 | 8 | -0.066633 | -7.703 |
| w28 | 5 | 0.265011 | 8.602 |
| w29 | 9 | -0.092523 | -9.887 |
| w30 | 4 | -0.134482 | -16.89 |
| w31 | 2 | 0.026367 | 3.911 |
| w32 | 10 | -0.159516 | -9.206 |

