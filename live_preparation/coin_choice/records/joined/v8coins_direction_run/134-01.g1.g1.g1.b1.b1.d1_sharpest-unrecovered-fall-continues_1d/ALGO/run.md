# Backtest of 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.111369 | 1.828 |
| w20 | 4 | -0.09424 | 13.322 |
| w21 | 3 | -0.031864 | -20.65 |
| w22 | 2 | -0.043739 | 0.963 |
| w23 | 5 | 0.057963 | -2.227 |
| w24 | 2 | 0.047418 | 0.74 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.113567 | -2.433 |
| w27 | 2 | -0.028499 | 0.501 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.054716 | -2.438 |
| w31 | 4 | 0.054909 | 5.968 |
| w32 | 3 | -0.058551 | -13.472 |

