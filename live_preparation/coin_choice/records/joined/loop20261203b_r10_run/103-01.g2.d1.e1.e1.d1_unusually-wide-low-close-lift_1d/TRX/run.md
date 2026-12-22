# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.049156 | 3.494 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.183716 | 2.938 |
| w21 | 0 | 0.003937 | 0.0 |
| w22 | 13 | -0.0754 | 5.171 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.063366 | 14.448 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.108666 | 5.499 |
| w31 | 22 | -0.078821 | -5.463 |
| w32 | 0 | None | 0.0 |

