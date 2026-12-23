# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 19 | -0.001394 | 26.776 |
| w17 | 13 | 0.148743 | 16.961 |
| w18 | 13 | 0.001662 | -0.577 |
| w19 | 8 | -0.04104 | -0.829 |
| w20 | 9 | 0.116689 | 4.362 |
| w21 | 4 | 0.288116 | 9.194 |
| w22 | 12 | 0.08899 | 24.008 |
| w23 | 7 | 0.115797 | 6.446 |
| w24 | 13 | -0.098697 | 13.722 |
| w25 | 11 | -0.034096 | -14.465 |
| w26 | 6 | 0.097856 | 1.984 |
| w27 | 14 | 0.210245 | 74.209 |
| w28 | 5 | -0.063457 | -7.814 |
| w29 | 12 | -0.043082 | -2.107 |
| w30 | 5 | -0.256729 | -16.034 |
| w31 | 12 | 0.03452 | 0.089 |
| w32 | 9 | -0.037233 | -10.239 |

