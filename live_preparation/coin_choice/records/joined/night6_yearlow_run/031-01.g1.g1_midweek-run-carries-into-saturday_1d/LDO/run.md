# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.061524 | -6.016 |
| w22 | 14 | 0.059472 | 2.937 |
| w23 | 15 | -0.053172 | -7.451 |
| w24 | 16 | -0.140396 | -18.454 |
| w25 | 17 | 0.000687 | -1.75 |
| w26 | 15 | -0.064796 | -7.445 |
| w27 | 15 | 0.000572 | -3.133 |
| w28 | 14 | -0.056524 | -5.933 |
| w29 | 16 | 0.164074 | 17.871 |
| w30 | 11 | 0.007831 | -0.838 |
| w31 | 17 | 0.021588 | -0.291 |
| w32 | 14 | -0.012457 | -4.595 |

