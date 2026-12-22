# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 21 | 0.006022 | -0.843 |
| w2 | 20 | 0.109937 | 41.798 |
| w3 | 26 | -0.021844 | -1.61 |
| w4 | 22 | -0.044197 | -4.268 |
| w5 | 22 | 0.068953 | 19.367 |
| w6 | 27 | -0.010692 | 7.73 |
| w7 | 27 | 0.004486 | 0.245 |
| w8 | 27 | -0.001058 | -7.678 |
| w9 | 24 | 0.057424 | 1.853 |
| w10 | 28 | 0.027913 | 1.062 |
| w11 | 17 | 0.099297 | 25.873 |
| w12 | 19 | 0.029283 | 14.16 |
| w13 | 24 | 0.019587 | 7.106 |
| w14 | 23 | 0.072844 | -0.912 |
| w15 | 26 | 0.070223 | 14.593 |
| w16 | 24 | 0.100434 | 8.04 |
| w17 | 21 | 0.041623 | 1.49 |
| w18 | 22 | -0.034279 | -6.898 |
| w19 | 22 | 0.019943 | 9.843 |
| w20 | 20 | 0.019875 | -8.443 |
| w21 | 21 | 0.05308 | 5.484 |
| w22 | 24 | -0.003179 | 6.73 |
| w23 | 17 | -0.041401 | -5.797 |
| w24 | 17 | -0.01917 | 6.089 |
| w25 | 24 | -0.016964 | 6.248 |
| w26 | 25 | -0.034591 | 2.433 |
| w27 | 23 | -0.064382 | 4.428 |
| w28 | 14 | -0.023231 | -21.013 |
| w29 | 21 | -0.006783 | -0.297 |
| w30 | 22 | -0.024814 | -14.103 |
| w31 | 25 | 0.059406 | 2.47 |
| w32 | 26 | -0.05931 | -16.585 |

