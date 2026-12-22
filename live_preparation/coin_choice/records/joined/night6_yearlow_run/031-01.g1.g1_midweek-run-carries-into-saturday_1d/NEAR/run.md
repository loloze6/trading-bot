# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | 0.147658 | 15.557 |
| w23 | 12 | -0.033089 | -5.18 |
| w24 | 16 | 0.112529 | 4.929 |
| w25 | 14 | -0.031671 | -10.505 |
| w26 | 17 | -0.05674 | -7.57 |
| w27 | 17 | 0.118303 | 10.603 |
| w28 | 14 | -0.069492 | -7.958 |
| w29 | 17 | 0.150155 | 15.846 |
| w30 | 16 | 0.010749 | -0.861 |
| w31 | 16 | 0.12585 | 11.312 |
| w32 | 16 | 0.074546 | 5.702 |

