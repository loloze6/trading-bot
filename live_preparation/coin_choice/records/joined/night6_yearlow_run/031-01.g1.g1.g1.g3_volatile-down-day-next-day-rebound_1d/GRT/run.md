# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.022083 | -1.068 |
| w21 | 8 | 0.18232 | 7.92 |
| w22 | 10 | -0.013633 | 0.756 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.113464 | 6.722 |
| w25 | 38 | 0.130086 | 14.086 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.005514 | 0.567 |
| w28 | 6 | 0.042833 | 0.376 |
| w29 | 5 | 0.031925 | 1.122 |
| w30 | 18 | 0.000311 | -4.851 |
| w31 | 6 | 0.002113 | -0.606 |
| w32 | 4 | -0.021008 | -1.571 |

