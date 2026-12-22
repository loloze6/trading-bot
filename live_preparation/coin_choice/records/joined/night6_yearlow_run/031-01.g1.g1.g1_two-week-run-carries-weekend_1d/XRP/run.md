# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 20 | -0.046365 | 8.078 |
| w7 | 23 | -0.005268 | 1.4 |
| w8 | 23 | 0.014607 | 1.068 |
| w9 | 23 | 0.04505 | 5.931 |
| w10 | 22 | -0.040933 | 1.069 |
| w11 | 28 | -0.035584 | -4.408 |
| w12 | 25 | -0.067976 | -8.672 |
| w13 | 20 | 0.001722 | -1.608 |
| w14 | 26 | 0.201586 | 15.591 |
| w15 | 16 | 0.31474 | 66.958 |
| w16 | 19 | 0.062145 | 9.817 |
| w17 | 22 | 0.134954 | 7.887 |
| w18 | 27 | 0.027096 | 1.636 |
| w19 | 23 | 0.156551 | 11.844 |
| w20 | 24 | 0.059591 | 4.839 |
| w21 | 20 | -0.014783 | -4.444 |
| w22 | 18 | -0.094651 | -6.12 |
| w23 | 19 | -0.034654 | -1.178 |
| w24 | 15 | -0.015534 | 18.908 |
| w25 | 24 | 0.068663 | 7.179 |
| w26 | 22 | -0.039752 | -1.971 |
| w27 | 22 | 0.209989 | 51.919 |
| w28 | 27 | -0.017266 | -20.161 |
| w29 | 22 | 0.037397 | 4.883 |
| w30 | 27 | -0.074521 | -20.754 |
| w31 | 23 | -0.007095 | -0.958 |
| w32 | 27 | -0.044436 | -22.537 |

