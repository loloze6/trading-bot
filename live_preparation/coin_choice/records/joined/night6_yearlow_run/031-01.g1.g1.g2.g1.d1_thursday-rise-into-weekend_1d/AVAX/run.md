# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.031486 | -1.198 |
| w21 | 5 | 0.20584 | 13.905 |
| w22 | 15 | 0.145948 | 14.575 |
| w23 | 6 | 0.148507 | 2.797 |
| w24 | 14 | 0.089615 | 63.956 |
| w25 | 8 | 0.071604 | -1.18 |
| w26 | 11 | 0.156258 | 6.468 |
| w27 | 20 | 0.302999 | 38.654 |
| w28 | 4 | -0.074084 | -3.968 |
| w29 | 13 | -0.121087 | -4.334 |
| w30 | 5 | -0.068023 | -3.824 |
| w31 | 13 | 0.022361 | -4.121 |
| w32 | 12 | 0.060103 | -7.296 |

