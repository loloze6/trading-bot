# Backtest of 136-01.g1.e2_convex-scaled-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.e2_convex-scaled-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.197413 | 5.284 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.299015 | 7.91 |
| w16 | 7 | 0.003476 | 7.613 |
| w17 | 6 | 0.056711 | 2.886 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.010571 | -4.202 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.049051 | 3.5 |
| w25 | 1 | -0.133838 | -7.384 |
| w26 | 0 | -0.057971 | 0.0 |
| w27 | 18 | -0.054645 | -7.722 |
| w28 | 4 | 0.233996 | 7.098 |
| w29 | 1 | 0.028014 | 1.867 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

