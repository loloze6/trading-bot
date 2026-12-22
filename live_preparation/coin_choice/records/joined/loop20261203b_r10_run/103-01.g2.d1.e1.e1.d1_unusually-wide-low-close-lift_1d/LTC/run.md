# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.322681 | 0.0 |
| w2 | 0 | 0.136736 | 0.0 |
| w3 | 0 | -0.011891 | 0.0 |
| w4 | 5 | -0.127814 | -8.089 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.090769 | 2.823 |
| w8 | 11 | -0.05263 | -12.528 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.045465 | -5.378 |
| w14 | 9 | 0.131662 | 17.986 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.007253 | 15.742 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.088327 | -14.25 |
| w22 | 12 | 0.1945 | 28.584 |
| w23 | 17 | 0.119358 | 53.514 |
| w24 | 12 | -0.004309 | -6.108 |
| w25 | 22 | 0.055741 | -5.042 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.010781 | 18.837 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.191879 | 27.767 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.040204 | -6.217 |

