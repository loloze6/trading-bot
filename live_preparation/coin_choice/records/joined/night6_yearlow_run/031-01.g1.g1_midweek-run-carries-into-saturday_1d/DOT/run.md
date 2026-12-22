# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | 0.230268 | 24.653 |
| w17 | 14 | 0.045243 | 4.056 |
| w18 | 15 | -0.036902 | -6.464 |
| w19 | 14 | 0.118541 | 9.239 |
| w20 | 13 | -0.025745 | -2.331 |
| w21 | 15 | -0.035474 | -5.43 |
| w22 | 16 | 0.115467 | 12.289 |
| w23 | 14 | -0.062076 | -9.86 |
| w24 | 17 | 0.060754 | -5.986 |
| w25 | 16 | 0.07857 | 1.8 |
| w26 | 17 | -0.165258 | -23.084 |
| w27 | 15 | -0.045507 | -9.662 |
| w28 | 13 | -0.129235 | -13.006 |
| w29 | 18 | 0.149605 | 14.94 |
| w30 | 16 | -0.091804 | -13.0 |
| w31 | 14 | 0.020982 | -0.28 |
| w32 | 16 | 0.033739 | -0.042 |

