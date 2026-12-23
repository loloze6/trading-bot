# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.08632 | 13.334 |
| w18 | 8 | -0.17452 | -18.877 |
| w19 | 4 | -0.001701 | -1.406 |
| w20 | 10 | -0.089561 | -3.014 |
| w21 | 8 | 0.100113 | 4.914 |
| w22 | 12 | 0.008275 | 3.283 |
| w23 | 11 | 0.171233 | 8.477 |
| w24 | 11 | -0.090434 | -2.499 |
| w25 | 11 | 0.256097 | 45.527 |
| w26 | 6 | -0.005722 | 4.857 |
| w27 | 19 | 0.097506 | 16.206 |
| w28 | 6 | -0.053337 | -3.497 |
| w29 | 16 | 0.008151 | -4.8 |
| w30 | 6 | -0.212111 | -11.968 |
| w31 | 9 | -0.005724 | -3.16 |
| w32 | 17 | -0.119417 | -13.755 |

