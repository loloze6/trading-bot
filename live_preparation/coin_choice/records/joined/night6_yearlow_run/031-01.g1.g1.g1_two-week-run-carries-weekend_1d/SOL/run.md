# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 22 | 0.023877 | 12.951 |
| w20 | 27 | 0.006606 | -4.177 |
| w21 | 24 | 0.111659 | -0.013 |
| w22 | 19 | 0.142544 | 15.72 |
| w23 | 22 | -0.003653 | 1.295 |
| w24 | 24 | 0.025104 | 29.388 |
| w25 | 21 | -0.019186 | 8.856 |
| w26 | 21 | 0.055945 | 11.585 |
| w27 | 25 | 0.00446 | 20.002 |
| w28 | 21 | -0.010503 | -18.52 |
| w29 | 25 | -0.006403 | 0.712 |
| w30 | 21 | -0.000724 | -9.306 |
| w31 | 22 | 0.032343 | 9.599 |
| w32 | 25 | -0.026973 | -18.968 |

