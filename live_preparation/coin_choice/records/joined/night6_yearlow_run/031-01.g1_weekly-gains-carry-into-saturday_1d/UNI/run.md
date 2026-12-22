# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.02234 | -0.289 |
| w18 | 6 | 0.036027 | 0.865 |
| w19 | 3 | 0.037066 | 0.362 |
| w20 | 8 | 0.056716 | 2.912 |
| w21 | 7 | -0.033139 | -2.882 |
| w22 | 10 | 0.131269 | 9.606 |
| w23 | 7 | -0.088667 | -9.354 |
| w24 | 8 | 0.012982 | 3.517 |
| w25 | 8 | 0.008694 | 1.686 |
| w26 | 7 | 0.137754 | 8.789 |
| w27 | 9 | 0.080585 | 12.714 |
| w28 | 7 | -0.026864 | -3.299 |
| w29 | 7 | 0.056464 | 8.061 |
| w30 | 3 | 0.016615 | -0.502 |
| w31 | 4 | -0.036107 | -3.449 |
| w32 | 7 | -0.019895 | -0.051 |

