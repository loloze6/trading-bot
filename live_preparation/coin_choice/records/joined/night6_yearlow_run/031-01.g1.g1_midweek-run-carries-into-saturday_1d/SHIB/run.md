# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | 0.108073 | 8.404 |
| w21 | 14 | 0.06587 | 6.875 |
| w22 | 14 | 0.082491 | 4.323 |
| w23 | 16 | -0.036979 | -12.437 |
| w24 | 15 | 0.128795 | 5.591 |
| w25 | 14 | 0.190283 | 19.809 |
| w26 | 17 | -0.208956 | -22.848 |
| w27 | 15 | 0.100328 | 9.158 |
| w28 | 14 | -0.140505 | -13.825 |
| w29 | 17 | 0.166041 | 15.902 |
| w30 | 14 | -0.051335 | -8.4 |
| w31 | 13 | -0.003523 | -3.841 |
| w32 | 15 | -0.141075 | -22.667 |

