# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.015972 | 13.45 |
| w2 | 10 | 0.099194 | 0.831 |
| w3 | 4 | 0.099577 | 4.589 |
| w4 | 12 | 0.001396 | 2.033 |
| w5 | 2 | 0.02307 | 0.911 |
| w6 | 7 | 0.087289 | 9.866 |
| w7 | 8 | -0.147224 | -4.874 |
| w8 | 13 | 0.127668 | -6.103 |
| w9 | 6 | 0.001959 | -6.324 |
| w10 | 5 | -0.026173 | 7.111 |
| w11 | 8 | -0.011556 | -5.084 |
| w12 | 5 | 0.204412 | 23.743 |
| w13 | 7 | 0.137105 | 7.244 |
| w14 | 5 | 0.12912 | 8.064 |
| w15 | 3 | -0.09221 | -8.257 |
| w16 | 6 | 0.059822 | 16.187 |
| w17 | 2 | 0.376266 | 17.756 |
| w18 | 3 | -0.000243 | 0.894 |
| w19 | 8 | 0.109037 | 14.718 |
| w20 | 3 | -0.297104 | -10.147 |
| w21 | 7 | 0.045341 | 4.35 |
| w22 | 1 | 0.039893 | -0.066 |
| w23 | 4 | 0.000978 | -7.193 |
| w24 | 7 | -0.053916 | 10.872 |
| w25 | 6 | 0.072352 | 13.569 |
| w26 | 10 | -0.09729 | -7.1 |
| w27 | 7 | 0.106681 | 28.222 |
| w28 | 8 | -0.073629 | 11.224 |
| w29 | 4 | -0.077886 | -1.003 |
| w30 | 7 | -0.155842 | -2.653 |
| w31 | 14 | 0.097762 | 0.066 |
| w32 | 8 | -0.06667 | -25.277 |

