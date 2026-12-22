# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.117843 | 11.671 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | -0.035565 | -6.566 |
| w14 | 0 | None | 0.0 |
| w15 | 20 | 0.029504 | 5.167 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 37 | -0.029214 | -5.87 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.03477 | 4.834 |
| w23 | 31 | -0.032537 | -2.302 |
| w24 | 5 | 0.102487 | -0.541 |
| w25 | 22 | 0.036607 | -4.536 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.003532 | 51.922 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.274355 | 31.765 |
| w30 | 3 | 0.05793 | -1.139 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.488624 | 11.856 |

