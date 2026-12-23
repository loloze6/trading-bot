# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 12 | 0.193755 | 14.537 |
| w14 | 6 | 0.151184 | 8.247 |
| w15 | 19 | 0.069381 | 8.47 |
| w16 | 14 | 0.145059 | 18.456 |
| w17 | 10 | 0.11211 | 9.499 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.057849 | 2.603 |
| w21 | 3 | -0.085712 | -1.831 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.001912 | -1.39 |
| w24 | 10 | 0.064645 | 4.44 |
| w25 | 35 | 0.150026 | 10.379 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.055661 | -0.453 |
| w28 | 12 | 0.018833 | 0.041 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.042063 | -4.921 |
| w31 | 11 | 0.232364 | 11.095 |
| w32 | 7 | -0.049848 | -3.74 |

