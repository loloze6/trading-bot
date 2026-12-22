# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.011959 | 2.864 |
| w2 | 16 | -0.052424 | 0.667 |
| w3 | 5 | -0.117199 | 10.109 |
| w4 | 23 | 0.02619 | 0.428 |
| w5 | 35 | 0.037708 | 12.156 |
| w6 | 42 | 0.07822 | 39.912 |
| w7 | 14 | -0.019118 | 1.133 |
| w8 | 22 | 0.005399 | 0.044 |
| w9 | 25 | 0.089542 | 6.352 |
| w10 | 36 | 0.160891 | 34.471 |
| w11 | 28 | -0.008059 | -1.576 |
| w12 | 29 | 0.078706 | 7.083 |
| w13 | 51 | 0.07121 | 10.995 |
| w14 | 27 | -0.020071 | -5.121 |
| w15 | 42 | 0.018079 | 21.121 |
| w16 | 36 | 0.027594 | 7.461 |
| w17 | 32 | -0.018934 | -6.875 |
| w18 | 30 | 0.098286 | 1.961 |
| w19 | 17 | 0.040101 | 6.779 |
| w20 | 21 | -0.054922 | -6.248 |
| w21 | 28 | -0.036074 | 6.187 |
| w22 | 23 | -0.05334 | -5.347 |
| w23 | 27 | -0.025742 | 7.602 |
| w24 | 35 | -0.039665 | -3.204 |
| w25 | 29 | 0.117605 | 18.986 |
| w26 | 28 | -0.075266 | -7.557 |
| w27 | 39 | -0.047166 | -0.454 |
| w28 | 36 | 0.007527 | 1.202 |
| w29 | 32 | 0.027755 | 1.676 |
| w30 | 19 | 0.081737 | 8.454 |
| w31 | 24 | -0.055964 | -18.094 |
| w32 | 21 | 0.11573 | 10.243 |

