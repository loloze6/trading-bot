# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.009189 | 9.087 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.010192 | 15.855 |
| w25 | 1 | -0.006584 | -1.852 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.123047 | 8.838 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.040824 | 8.132 |
| w30 | 8 | -0.006155 | -4.09 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.092057 | 0.873 |

