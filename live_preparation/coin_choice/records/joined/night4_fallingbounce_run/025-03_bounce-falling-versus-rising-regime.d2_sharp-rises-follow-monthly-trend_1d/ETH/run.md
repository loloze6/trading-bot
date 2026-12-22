# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.115214 | 32.538 |
| w2 | 6 | -0.06549 | -11.028 |
| w3 | 6 | 0.027066 | -4.425 |
| w4 | 13 | 0.097317 | 93.012 |
| w5 | 10 | 0.001369 | 17.837 |
| w6 | 8 | 0.318222 | 43.139 |
| w7 | 6 | 0.026044 | 4.645 |
| w8 | 3 | 0.108428 | 9.026 |
| w9 | 10 | -0.072254 | -13.063 |
| w10 | 7 | 0.004885 | 7.923 |
| w11 | 7 | 0.245548 | 30.319 |
| w12 | 5 | 0.083086 | 4.35 |
| w13 | 8 | 0.102772 | 20.218 |
| w14 | 9 | -0.020669 | 18.103 |
| w15 | 6 | 0.035408 | -1.128 |
| w16 | 4 | -0.05154 | 5.951 |
| w17 | 13 | -0.06148 | 8.337 |
| w18 | 6 | -0.002542 | 8.607 |
| w19 | 7 | 0.008537 | -10.285 |
| w20 | 4 | -0.040683 | 0.645 |
| w21 | 6 | 0.039187 | -17.744 |
| w22 | 9 | 0.038091 | 22.385 |
| w23 | 4 | -0.141349 | -7.119 |
| w24 | 9 | -0.117638 | -21.416 |
| w25 | 6 | 0.044424 | 18.825 |
| w26 | 4 | 0.115941 | 0.988 |
| w27 | 7 | 0.007435 | 23.724 |
| w28 | 4 | 0.344073 | 11.274 |
| w29 | 6 | 0.128608 | 26.859 |
| w30 | 2 | -0.06525 | 2.621 |
| w31 | 9 | -0.03033 | 3.081 |
| w32 | 8 | 0.036904 | 5.725 |

