# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 14 | 0.073928 | 7.27 |
| w20 | 13 | 0.023503 | 2.708 |
| w21 | 12 | 0.021253 | -1.373 |
| w22 | 14 | -0.016823 | -3.414 |
| w23 | 15 | 0.069483 | 4.862 |
| w24 | 17 | 0.137727 | 21.487 |
| w25 | 15 | 0.034043 | 1.07 |
| w26 | 14 | -0.016077 | -3.545 |
| w27 | 15 | 0.060445 | 5.981 |
| w28 | 13 | 0.172673 | 20.8 |
| w29 | 18 | 0.034922 | 3.155 |
| w30 | 16 | -0.022559 | -3.181 |
| w31 | 16 | 0.073874 | 7.409 |
| w32 | 14 | 0.06933 | 6.56 |

