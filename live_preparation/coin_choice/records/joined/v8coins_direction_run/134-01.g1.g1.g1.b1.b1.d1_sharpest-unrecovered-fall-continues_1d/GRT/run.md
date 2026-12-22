# Backtest of 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.065653 | 18.3 |
| w21 | 7 | 0.29658 | 25.403 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.052567 | -6.603 |
| w24 | 3 | -0.00145 | -8.954 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.261456 | -3.842 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.016643 | 6.265 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.029399 | 0.497 |
| w32 | 4 | 0.077925 | 21.631 |

