# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | -0.109539 | -4.371 |
| w16 | 28 | 0.007 | 1.217 |
| w17 | 20 | 0.044076 | 0.89 |
| w18 | 22 | 0.038065 | 6.089 |
| w19 | 22 | 0.026802 | 10.087 |
| w20 | 25 | -0.031143 | -8.649 |
| w21 | 30 | -0.126213 | -0.151 |
| w22 | 24 | -0.032433 | -17.124 |
| w23 | 24 | 0.015092 | -13.886 |
| w24 | 22 | 0.009298 | 7.232 |
| w25 | 23 | 0.046452 | -2.286 |
| w26 | 26 | 0.021138 | -6.329 |
| w27 | 25 | 0.008378 | 3.094 |
| w28 | 20 | -0.026549 | 0.663 |
| w29 | 27 | -0.028365 | -3.918 |
| w30 | 23 | 0.15769 | -9.698 |
| w31 | 19 | 0.254768 | 25.792 |
| w32 | 25 | -0.036551 | -12.615 |

