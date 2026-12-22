# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.021896 | -3.265 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.045733 | 2.697 |
| w14 | 12 | 0.177627 | 27.633 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.109798 | 6.85 |
| w18 | 27 | -0.012659 | -1.65 |
| w19 | 4 | 0.020679 | -1.754 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.292089 | -4.563 |
| w22 | 37 | 0.0324 | 19.298 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.009509 | -1.188 |
| w25 | 17 | 0.088431 | 10.899 |
| w26 | 4 | -0.029963 | -2.265 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.011037 | 5.917 |
| w30 | 11 | 0.067622 | 4.982 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.069694 | 0.712 |

