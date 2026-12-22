# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.09692 | -8.955 |
| w2 | 6 | -0.011971 | -1.675 |
| w3 | 9 | -0.090026 | -4.536 |
| w4 | 9 | 0.009578 | -0.575 |
| w5 | 10 | 0.050145 | 3.479 |
| w6 | 9 | 0.111137 | 23.476 |
| w7 | 5 | -0.048353 | -4.975 |
| w8 | 7 | 0.091506 | 1.023 |
| w9 | 5 | 0.104999 | 3.782 |
| w10 | 9 | 0.117691 | 10.089 |
| w11 | 8 | 0.070929 | 3.786 |
| w12 | 6 | -0.050002 | -4.417 |
| w13 | 11 | -0.017112 | -1.983 |
| w14 | 7 | 0.27701 | 22.703 |
| w15 | 8 | 0.086004 | 6.922 |
| w16 | 10 | 0.083553 | 7.645 |
| w17 | 8 | -0.02783 | -1.914 |
| w18 | 9 | 0.022627 | 0.88 |
| w19 | 5 | 0.10433 | 3.972 |
| w20 | 4 | 0.040621 | 0.075 |
| w21 | 10 | 0.037202 | 2.899 |
| w22 | 10 | -0.080476 | -5.891 |
| w23 | 4 | -0.028195 | -2.863 |
| w24 | 11 | -0.046235 | -3.63 |
| w25 | 7 | 0.020297 | 5.378 |
| w26 | 5 | 0.048705 | 1.579 |
| w27 | 9 | 0.159004 | 27.266 |
| w28 | 8 | -0.039102 | -2.933 |
| w29 | 7 | 0.130983 | 13.116 |
| w30 | 5 | 0.036714 | 0.691 |
| w31 | 6 | -0.026491 | -4.406 |
| w32 | 5 | 0.003362 | -1.72 |

