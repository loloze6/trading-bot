# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.053435 | 4.118 |
| w2 | 9 | 0.10877 | 27.055 |
| w3 | 23 | 0.130644 | 32.008 |
| w4 | 20 | -0.11275 | -15.936 |
| w5 | 20 | -0.072043 | 4.785 |
| w6 | 21 | 0.061489 | 26.413 |
| w7 | 10 | 0.077057 | 6.933 |
| w8 | 6 | 0.032354 | 3.619 |
| w9 | 6 | -0.01265 | -0.553 |
| w10 | 15 | 0.072112 | 14.743 |
| w11 | 15 | 0.088477 | 28.87 |
| w12 | 7 | -0.108275 | -5.713 |
| w13 | 14 | -0.035947 | -2.357 |
| w14 | 9 | -0.093954 | 6.392 |
| w15 | 20 | -0.011389 | 15.661 |
| w16 | 13 | 0.001831 | 3.589 |
| w17 | 12 | 0.234157 | 23.071 |
| w18 | 9 | 0.106425 | 7.664 |
| w19 | 9 | -0.061096 | -4.682 |
| w20 | 6 | -0.057159 | -4.008 |
| w21 | 9 | 0.101899 | 5.171 |
| w22 | 14 | 0.144603 | 36.499 |
| w23 | 5 | 0.0713 | 2.528 |
| w24 | 20 | 0.010534 | 10.535 |
| w25 | 12 | -0.029605 | -4.932 |
| w26 | 8 | 0.145093 | 16.13 |
| w27 | 13 | 0.051353 | 6.131 |
| w28 | 8 | -0.027824 | -5.459 |
| w29 | 16 | -0.104931 | -7.316 |
| w30 | 9 | -0.267448 | -20.446 |
| w31 | 17 | 0.039762 | -0.729 |
| w32 | 13 | 0.086181 | 1.399 |

