# Backtest of 136-01.g1.e2_convex-scaled-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.e2_convex-scaled-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | -0.005909 | 3.037 |
| w15 | 6 | 0.106269 | 15.022 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.035649 | 10.024 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.111667 | 2.417 |
| w26 | 3 | -0.033554 | -0.998 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.101787 | 4.156 |
| w29 | 10 | -0.053133 | -1.322 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

