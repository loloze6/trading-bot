# Backtest of 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | 0.095763 | 0.0 |
| w11 | 2 | 0.022009 | -0.757 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.013321 | 0.669 |
| w20 | 2 | -0.007378 | -2.322 |
| w21 | 4 | 0.315408 | 15.785 |
| w22 | 4 | -0.062942 | -28.861 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.214349 | -20.168 |
| w27 | 2 | 0.01698 | -4.284 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.089829 | 5.431 |
| w31 | 2 | -0.00265 | -2.397 |
| w32 | 0 | None | 0.0 |

