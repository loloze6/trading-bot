# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.083259 | 8.847 |
| w17 | 2 | -0.047364 | -5.442 |
| w18 | 10 | 0.142363 | 27.343 |
| w19 | 5 | -0.000935 | -0.557 |
| w20 | 7 | 0.031655 | 8.911 |
| w21 | 8 | -0.075499 | -15.841 |
| w22 | 6 | -0.042957 | 10.246 |
| w23 | 1 | -0.004602 | 12.636 |
| w24 | 8 | 0.035604 | 1.102 |
| w25 | 5 | -0.05435 | 29.128 |
| w26 | 2 | 0.067563 | -4.762 |
| w27 | 8 | 0.055504 | 129.98 |
| w28 | 2 | 0.136543 | 4.012 |
| w29 | 4 | 0.113008 | 2.36 |
| w30 | 2 | 0.015852 | 2.749 |
| w31 | 6 | 0.003573 | 4.507 |
| w32 | 11 | 0.159218 | 7.774 |

