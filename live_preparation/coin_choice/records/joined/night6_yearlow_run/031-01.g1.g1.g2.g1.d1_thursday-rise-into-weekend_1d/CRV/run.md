# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.086381 | 23.799 |
| w17 | 15 | 0.217901 | 7.803 |
| w18 | 12 | -0.210182 | -16.795 |
| w19 | 6 | -0.051377 | -0.829 |
| w20 | 7 | -0.105359 | -8.673 |
| w21 | 6 | 0.13249 | 3.877 |
| w22 | 15 | 0.329616 | 24.955 |
| w23 | 8 | 0.148276 | 6.831 |
| w24 | 15 | 0.09376 | 15.883 |
| w25 | 10 | 0.012831 | -6.035 |
| w26 | 11 | 0.122486 | 6.133 |
| w27 | 13 | 0.215524 | 74.594 |
| w28 | 8 | -0.16203 | -11.211 |
| w29 | 11 | 0.083853 | 9.198 |
| w30 | 2 | -0.476286 | -26.225 |
| w31 | 10 | 0.064752 | -1.658 |
| w32 | 15 | -0.0793 | -18.686 |

