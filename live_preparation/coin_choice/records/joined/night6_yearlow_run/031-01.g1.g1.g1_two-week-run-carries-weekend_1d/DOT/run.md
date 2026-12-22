# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 25 | 0.247074 | 28.665 |
| w17 | 23 | 0.025575 | 2.028 |
| w18 | 24 | -0.011779 | -2.073 |
| w19 | 29 | 0.093384 | 21.32 |
| w20 | 25 | -0.053445 | -2.238 |
| w21 | 23 | -0.006587 | -1.146 |
| w22 | 22 | 0.058828 | 7.139 |
| w23 | 24 | 0.012777 | 3.914 |
| w24 | 30 | 0.066784 | 13.312 |
| w25 | 28 | 0.078565 | 3.311 |
| w26 | 17 | 0.001975 | 8.965 |
| w27 | 25 | 0.248455 | 45.875 |
| w28 | 20 | -0.032724 | 0.982 |
| w29 | 24 | 0.061547 | 4.245 |
| w30 | 23 | -0.05758 | -14.352 |
| w31 | 19 | 0.006185 | 3.946 |
| w32 | 25 | -0.139799 | -22.044 |

