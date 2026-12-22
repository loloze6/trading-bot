# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | -0.002695 | 3.415 |
| w2 | 42 | 0.029755 | -4.188 |
| w3 | 42 | -0.009738 | 1.007 |
| w4 | 37 | -0.061714 | -15.363 |
| w5 | 40 | -0.045339 | 18.29 |
| w6 | 64 | 0.037604 | -0.477 |
| w7 | 29 | 0.011863 | 6.969 |
| w8 | 47 | -0.058554 | -0.369 |
| w9 | 50 | -0.039376 | -23.958 |
| w10 | 22 | 0.00626 | 18.515 |
| w11 | 35 | -0.003243 | 8.458 |
| w12 | 38 | 0.055763 | 0.396 |
| w13 | 50 | -0.032432 | -19.59 |
| w14 | 23 | -0.017459 | 14.412 |
| w15 | 41 | 0.08065 | 23.487 |
| w16 | 36 | -0.00065 | 13.355 |
| w17 | 46 | -0.020368 | 30.183 |
| w18 | 48 | -0.009105 | -8.89 |
| w19 | 38 | 0.037569 | -0.579 |
| w20 | 46 | -0.035636 | 3.945 |
| w21 | 40 | -0.071048 | -8.527 |
| w22 | 39 | 0.005949 | 23.385 |
| w23 | 40 | -0.010582 | 7.625 |
| w24 | 32 | 0.027436 | 29.224 |
| w25 | 55 | 0.033489 | 24.374 |
| w26 | 46 | 0.021164 | 3.252 |
| w27 | 39 | -0.024121 | 19.066 |
| w28 | 42 | 0.042389 | 21.951 |
| w29 | 43 | 0.018395 | 23.691 |
| w30 | 57 | -0.008605 | -12.041 |
| w31 | 36 | 0.000288 | -3.194 |
| w32 | 27 | 0.035043 | -13.056 |

