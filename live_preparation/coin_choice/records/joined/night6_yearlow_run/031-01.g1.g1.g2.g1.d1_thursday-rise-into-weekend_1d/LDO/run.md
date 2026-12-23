# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.069719 | 0.837 |
| w22 | 19 | 0.209817 | 16.877 |
| w23 | 11 | 0.077169 | -1.833 |
| w24 | 17 | 0.061488 | 14.956 |
| w25 | 7 | 0.083308 | -8.485 |
| w26 | 10 | -0.013771 | -4.43 |
| w27 | 15 | 0.120517 | 12.016 |
| w28 | 10 | 0.063714 | -0.151 |
| w29 | 14 | 0.06532 | 9.611 |
| w30 | 2 | -0.373838 | -8.725 |
| w31 | 9 | 0.017008 | -10.583 |
| w32 | 9 | 0.002936 | -5.38 |

