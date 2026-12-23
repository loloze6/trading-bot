# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | 0.080577 | 6.098 |
| w18 | 7 | 0.033116 | -1.577 |
| w19 | 7 | 0.061069 | 0.342 |
| w20 | 9 | -0.088199 | -3.576 |
| w21 | 9 | 0.112829 | 6.72 |
| w22 | 11 | 0.061836 | 6.001 |
| w23 | 8 | 0.289826 | 11.645 |
| w24 | 17 | -0.085763 | -5.568 |
| w25 | 11 | -0.001656 | -2.758 |
| w26 | 15 | 0.033267 | -6.002 |
| w27 | 18 | 0.090851 | 17.689 |
| w28 | 4 | -0.056272 | -3.382 |
| w29 | 18 | -0.037495 | -1.24 |
| w30 | 3 | -0.231548 | -5.873 |
| w31 | 8 | -0.048776 | -13.457 |
| w32 | 13 | 0.224138 | 25.817 |

