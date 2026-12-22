# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.085457 | 6.282 |
| w18 | 15 | 0.205731 | 23.756 |
| w19 | 12 | 0.20735 | 18.223 |
| w20 | 14 | 0.233042 | 28.005 |
| w21 | 16 | -0.001602 | -0.118 |
| w22 | 14 | 0.011549 | -1.29 |
| w23 | 15 | -0.004593 | -2.695 |
| w24 | 17 | 0.056717 | -2.693 |
| w25 | 12 | 0.165622 | 15.13 |
| w26 | 17 | -0.08799 | -14.694 |
| w27 | 16 | -0.02126 | -9.534 |
| w28 | 13 | -0.126448 | -12.114 |
| w29 | 18 | 0.058691 | 2.18 |
| w30 | 15 | -0.104137 | -16.974 |
| w31 | 15 | 0.033878 | 1.076 |
| w32 | 16 | -0.108044 | -16.304 |

