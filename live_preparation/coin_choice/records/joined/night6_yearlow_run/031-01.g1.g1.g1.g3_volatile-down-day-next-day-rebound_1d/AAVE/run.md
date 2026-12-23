# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 20 | 0.188772 | 19.36 |
| w21 | 7 | 0.247315 | 11.956 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.194186 | 9.508 |
| w24 | 2 | 0.071181 | 0.471 |
| w25 | 27 | -0.003245 | -6.176 |
| w26 | 6 | 0.082393 | 5.058 |
| w27 | 28 | 0.123334 | 23.711 |
| w28 | 16 | 0.139022 | 8.868 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.072722 | 2.647 |
| w32 | 3 | 0.058648 | 1.742 |

