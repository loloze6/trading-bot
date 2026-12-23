# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 32 | 0.04565 | 13.918 |
| w18 | 30 | -0.118895 | -20.825 |
| w19 | 32 | 0.048964 | -5.62 |
| w20 | 25 | -0.003563 | -5.116 |
| w21 | 39 | -0.062137 | -17.302 |
| w22 | 32 | 0.022162 | -27.476 |
| w23 | 39 | 0.041784 | -7.046 |
| w24 | 34 | 0.009991 | -1.401 |
| w25 | 28 | -0.01605 | 37.025 |
| w26 | 31 | 0.193022 | -16.306 |
| w27 | 36 | -0.100168 | 13.639 |
| w28 | 38 | -0.027256 | 15.317 |
| w29 | 33 | -0.084338 | -7.764 |
| w30 | 27 | 0.122366 | 2.439 |
| w31 | 29 | -0.052393 | 12.507 |
| w32 | 40 | 0.187811 | 26.391 |

