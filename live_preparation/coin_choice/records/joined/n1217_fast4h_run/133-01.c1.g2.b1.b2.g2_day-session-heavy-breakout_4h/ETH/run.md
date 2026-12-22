# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.014457 | 2.527 |
| w2 | 47 | 0.017617 | 15.617 |
| w3 | 20 | -0.032356 | -3.488 |
| w4 | 40 | 0.086402 | 50.279 |
| w5 | 47 | 0.038529 | 20.119 |
| w6 | 36 | -0.009991 | 5.51 |
| w7 | 17 | 0.009273 | 2.049 |
| w8 | 17 | 0.030031 | 3.964 |
| w9 | 30 | 0.089346 | 8.424 |
| w10 | 22 | 0.078617 | 15.526 |
| w11 | 29 | 0.018366 | 1.717 |
| w12 | 21 | 0.102734 | 9.787 |
| w13 | 53 | 0.099308 | 26.259 |
| w14 | 33 | 0.038553 | 7.545 |
| w15 | 40 | 0.024863 | 14.911 |
| w16 | 39 | -0.000854 | 11.111 |
| w17 | 35 | 0.007789 | 5.74 |
| w18 | 26 | 0.019696 | 4.231 |
| w19 | 26 | 0.015839 | -9.329 |
| w20 | 21 | 0.03027 | 7.263 |
| w21 | 22 | 0.029927 | 3.609 |
| w22 | 25 | -0.051201 | -7.254 |
| w23 | 23 | 0.156816 | 9.185 |
| w24 | 32 | -0.032337 | 0.217 |
| w25 | 31 | -0.04103 | 6.298 |
| w26 | 21 | -0.05447 | -4.585 |
| w27 | 34 | 0.009373 | -0.578 |
| w28 | 28 | 0.014295 | -1.658 |
| w29 | 32 | 0.157702 | 20.475 |
| w30 | 25 | 0.038827 | 1.306 |
| w31 | 25 | 0.064476 | 3.204 |
| w32 | 21 | -0.004843 | 5.903 |

