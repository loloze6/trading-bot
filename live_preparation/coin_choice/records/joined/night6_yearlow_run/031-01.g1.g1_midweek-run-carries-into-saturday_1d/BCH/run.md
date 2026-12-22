# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 14 | -0.042972 | -4.619 |
| w8 | 18 | 0.080646 | 6.194 |
| w9 | 15 | 0.077794 | 10.654 |
| w10 | 15 | 0.016429 | -0.917 |
| w11 | 15 | -0.012656 | -2.259 |
| w12 | 14 | -0.061274 | -8.19 |
| w13 | 14 | 0.030498 | -0.683 |
| w14 | 17 | 0.194357 | 20.239 |
| w15 | 16 | -0.048468 | -11.328 |
| w16 | 14 | 0.087558 | 4.904 |
| w17 | 12 | 0.05386 | 2.337 |
| w18 | 17 | 0.03978 | -0.27 |
| w19 | 15 | 0.119033 | 9.857 |
| w20 | 13 | -0.004422 | -1.305 |
| w21 | 15 | -0.035217 | -5.008 |
| w22 | 13 | -0.025109 | -6.271 |
| w23 | 14 | 0.068186 | -1.662 |
| w24 | 15 | 0.012009 | -2.348 |
| w25 | 15 | 0.305364 | 57.917 |
| w26 | 18 | -0.105929 | -17.251 |
| w27 | 14 | 0.002741 | -2.033 |
| w28 | 15 | -0.001264 | -3.524 |
| w29 | 16 | -0.078451 | -11.295 |
| w30 | 15 | -0.01888 | -6.799 |
| w31 | 16 | 0.050378 | 0.833 |
| w32 | 15 | -0.045893 | -7.222 |

