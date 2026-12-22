# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | 0.056327 | 5.638 |
| w15 | 15 | 0.009381 | -8.657 |
| w16 | 12 | -0.077855 | -10.305 |
| w17 | 14 | -0.034209 | -3.352 |
| w18 | 15 | -0.011298 | -2.1 |
| w19 | 15 | 0.139573 | 14.915 |
| w20 | 14 | 0.049247 | 4.587 |
| w21 | 14 | 0.214983 | 34.269 |
| w22 | 15 | 0.044139 | 2.196 |
| w23 | 15 | -0.058094 | -8.842 |
| w24 | 17 | -0.103868 | -13.776 |
| w25 | 17 | -0.082593 | -14.584 |
| w26 | 16 | -0.166224 | -14.552 |
| w27 | 11 | 0.117306 | 18.042 |
| w28 | 14 | -0.05251 | -6.761 |
| w29 | 17 | 0.179801 | 21.452 |
| w30 | 15 | -0.032669 | -3.93 |
| w31 | 15 | 0.003613 | -2.336 |
| w32 | 14 | -0.044429 | -7.65 |

