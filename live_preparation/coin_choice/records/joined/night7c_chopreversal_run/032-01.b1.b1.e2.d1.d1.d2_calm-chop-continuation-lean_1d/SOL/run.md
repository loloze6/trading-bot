# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 29 | 0.116446 | 58.746 |
| w20 | 38 | -0.020631 | -23.924 |
| w21 | 33 | 0.103837 | -45.577 |
| w22 | 28 | 0.120309 | 20.555 |
| w23 | 40 | 0.070724 | 20.072 |
| w24 | 26 | 0.032679 | 0.573 |
| w25 | 20 | 0.016172 | -0.62 |
| w26 | 36 | -0.031881 | -13.55 |
| w27 | 29 | -0.0022 | 0.888 |
| w28 | 37 | 0.003119 | -13.511 |
| w29 | 28 | -0.070964 | -10.294 |
| w30 | 40 | -0.015752 | 1.689 |
| w31 | 24 | 0.013768 | 19.764 |
| w32 | 31 | 0.157639 | -5.308 |

