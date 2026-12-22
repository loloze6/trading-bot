# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | 0.012723 | -1.336 |
| w18 | 15 | 0.070798 | 4.779 |
| w19 | 14 | 0.058805 | 2.708 |
| w20 | 17 | -0.099112 | -9.168 |
| w21 | 16 | -0.024435 | -4.31 |
| w22 | 17 | 0.052146 | 7.067 |
| w23 | 13 | -0.094916 | -8.355 |
| w24 | 15 | -0.06504 | -10.851 |
| w25 | 12 | 0.260197 | 28.216 |
| w26 | 16 | -0.027422 | -4.549 |
| w27 | 15 | -0.010669 | -6.033 |
| w28 | 15 | -0.085257 | -8.601 |
| w29 | 17 | 0.110582 | 9.505 |
| w30 | 14 | -0.086558 | -11.351 |
| w31 | 15 | 0.052107 | 0.59 |
| w32 | 15 | -0.101899 | -16.344 |

