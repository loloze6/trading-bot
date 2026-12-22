# Backtest of 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.035399 | 9.097 |
| w21 | 2 | -0.063058 | -8.574 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.11224 | -6.268 |
| w24 | 3 | -0.026633 | -7.49 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.259457 | -6.324 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.023357 | 1.343 |
| w32 | 3 | 0.15941 | -15.502 |

