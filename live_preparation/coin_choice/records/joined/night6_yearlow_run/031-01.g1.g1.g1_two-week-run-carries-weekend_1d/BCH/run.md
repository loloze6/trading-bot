# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 21 | -0.008779 | 4.241 |
| w8 | 25 | 0.065353 | -0.319 |
| w9 | 22 | 0.06225 | 9.309 |
| w10 | 24 | 0.056151 | 6.47 |
| w11 | 23 | 0.091987 | 12.776 |
| w12 | 26 | -0.038648 | -5.72 |
| w13 | 20 | -0.075518 | -11.387 |
| w14 | 25 | 0.087198 | -15.077 |
| w15 | 21 | 0.029076 | 6.265 |
| w16 | 25 | 0.124385 | 30.766 |
| w17 | 23 | 0.040349 | -3.754 |
| w18 | 26 | -0.037248 | -6.156 |
| w19 | 25 | 0.097727 | 17.423 |
| w20 | 28 | -0.043758 | -7.21 |
| w21 | 25 | -0.036355 | -16.965 |
| w22 | 26 | -0.059714 | -6.211 |
| w23 | 21 | 0.134787 | 1.591 |
| w24 | 22 | 0.076305 | -1.372 |
| w25 | 17 | 0.237705 | 68.407 |
| w26 | 31 | -0.077706 | 1.278 |
| w27 | 27 | 0.049062 | 10.832 |
| w28 | 21 | 0.00716 | -0.125 |
| w29 | 25 | -0.233264 | -10.517 |
| w30 | 22 | -0.040871 | -14.743 |
| w31 | 21 | 0.073815 | 18.082 |
| w32 | 24 | -0.048443 | -9.883 |

