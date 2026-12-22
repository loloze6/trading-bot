# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.060867 | 19.701 |
| w2 | 6 | -0.029195 | -13.355 |
| w3 | 2 | 0.027783 | -13.336 |
| w4 | 4 | -0.093484 | -5.863 |
| w5 | 6 | 0.170563 | 15.176 |
| w6 | 4 | -0.164819 | -16.477 |
| w7 | 1 | -0.019202 | -1.37 |
| w8 | 0 | None | 0.0 |
| w9 | 1 | -0.119562 | -3.877 |
| w10 | 2 | 0.013383 | -3.871 |
| w11 | 4 | -0.084073 | 14.562 |
| w12 | 2 | 0.14409 | 3.204 |
| w13 | 8 | 0.002957 | 3.81 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.133921 | -7.89 |
| w16 | 5 | 0.092063 | -3.863 |
| w17 | 4 | 0.00859 | -3.504 |
| w18 | 6 | 0.123018 | -21.884 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.092272 | 5.885 |
| w21 | 4 | -0.292215 | -5.203 |
| w22 | 6 | -0.006806 | 10.863 |
| w23 | 1 | -0.038217 | -2.791 |
| w24 | 5 | -0.142465 | -1.748 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.011742 | -0.401 |
| w27 | 2 | -0.007537 | -9.368 |
| w28 | 3 | 0.045618 | 4.686 |
| w29 | 4 | 0.120868 | 0.708 |
| w30 | 2 | 0.002308 | -21.939 |
| w31 | 4 | -0.060233 | -3.381 |
| w32 | 2 | -0.045863 | -12.812 |

