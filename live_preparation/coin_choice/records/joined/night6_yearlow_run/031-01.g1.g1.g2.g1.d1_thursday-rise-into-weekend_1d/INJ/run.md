# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.244741 | 23.841 |
| w20 | 7 | -0.050181 | -8.869 |
| w21 | 10 | 0.100997 | 10.415 |
| w22 | 19 | 0.000687 | 12.146 |
| w23 | 12 | 0.070317 | 4.476 |
| w24 | 23 | 0.053977 | 35.583 |
| w25 | 6 | 0.003445 | -9.81 |
| w26 | 9 | -0.001283 | -3.363 |
| w27 | 19 | 0.160888 | 17.447 |
| w28 | 5 | -0.047451 | -2.862 |
| w29 | 15 | -0.113954 | -3.973 |
| w30 | 2 | -0.275947 | -13.154 |
| w31 | 11 | 0.057184 | 2.284 |
| w32 | 18 | -0.018304 | -3.378 |

