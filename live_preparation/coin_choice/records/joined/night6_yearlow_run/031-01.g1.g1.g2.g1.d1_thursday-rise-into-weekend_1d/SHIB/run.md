# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | -0.09798 | -7.133 |
| w21 | 5 | 0.18844 | 8.91 |
| w22 | 13 | 0.208208 | 25.117 |
| w23 | 8 | 0.15121 | 25.132 |
| w24 | 14 | -0.02262 | 32.647 |
| w25 | 9 | 0.204789 | 84.697 |
| w26 | 8 | 0.035022 | 0.585 |
| w27 | 20 | 0.18926 | 22.674 |
| w28 | 6 | -0.003172 | -3.423 |
| w29 | 11 | -0.031851 | -3.009 |
| w30 | 5 | -0.250036 | -8.827 |
| w31 | 14 | 0.105858 | -0.538 |
| w32 | 12 | 0.022514 | -3.945 |

