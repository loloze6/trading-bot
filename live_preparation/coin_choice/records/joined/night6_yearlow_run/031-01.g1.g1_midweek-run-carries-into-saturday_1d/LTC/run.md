# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.069718 | 0.002 |
| w2 | 16 | -0.069996 | -10.405 |
| w3 | 14 | -0.033714 | -8.181 |
| w4 | 13 | 0.017201 | -1.181 |
| w5 | 14 | 0.049591 | 4.512 |
| w6 | 18 | -0.04049 | -7.233 |
| w7 | 13 | -0.088845 | -7.77 |
| w8 | 17 | 0.064138 | 6.951 |
| w9 | 15 | 0.149376 | 20.141 |
| w10 | 14 | 0.071035 | 6.14 |
| w11 | 16 | -0.037333 | -5.26 |
| w12 | 12 | -0.094731 | -8.829 |
| w13 | 16 | 0.052668 | 2.202 |
| w14 | 15 | 0.221304 | 27.439 |
| w15 | 14 | 0.061077 | 3.169 |
| w16 | 17 | 0.029246 | 1.697 |
| w17 | 13 | 0.064666 | 5.966 |
| w18 | 17 | -0.012146 | -3.414 |
| w19 | 17 | 0.091645 | 7.487 |
| w20 | 15 | 0.065522 | 4.773 |
| w21 | 18 | 0.047162 | 3.625 |
| w22 | 14 | -0.006446 | -2.622 |
| w23 | 15 | -0.051356 | -6.024 |
| w24 | 10 | -0.092896 | -8.031 |
| w25 | 14 | 0.137285 | 16.049 |
| w26 | 17 | -0.01611 | -5.346 |
| w27 | 15 | 0.040256 | 6.922 |
| w28 | 14 | -0.133315 | -10.516 |
| w29 | 17 | 0.177648 | 19.59 |
| w30 | 15 | -0.120622 | -13.117 |
| w31 | 17 | 0.077014 | 6.783 |
| w32 | 17 | 0.059142 | 3.514 |

