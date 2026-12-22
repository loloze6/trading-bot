# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 14 | 0.124471 | 18.293 |
| w20 | 13 | 0.000898 | -3.383 |
| w21 | 16 | -0.009027 | -2.909 |
| w22 | 16 | -0.00026 | -1.018 |
| w23 | 14 | 0.065005 | 2.379 |
| w24 | 15 | -0.038987 | -0.9 |
| w25 | 16 | -0.053031 | -8.809 |
| w26 | 16 | 0.066628 | 4.545 |
| w27 | 13 | 0.074118 | 4.839 |
| w28 | 15 | -0.00752 | -3.099 |
| w29 | 17 | 0.08127 | 6.97 |
| w30 | 16 | -0.072764 | -10.336 |
| w31 | 16 | 0.052928 | 0.921 |
| w32 | 17 | -0.025398 | -9.027 |

