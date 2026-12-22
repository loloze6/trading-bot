# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.303628 | 82.114 |
| w19 | 11 | -0.156207 | -16.57 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.120991 | -27.579 |
| w22 | 6 | -0.181138 | -8.919 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.103799 | 19.901 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.1962 | 37.462 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.095963 | 10.153 |
| w30 | 15 | 0.128859 | 7.061 |
| w31 | 0 | None | 0.0 |
| w32 | 31 | -0.07874 | -27.391 |

