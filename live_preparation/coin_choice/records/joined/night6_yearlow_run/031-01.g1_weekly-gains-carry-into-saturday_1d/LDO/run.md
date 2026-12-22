# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.104302 | -7.63 |
| w22 | 10 | -0.049322 | -2.999 |
| w23 | 6 | -0.031687 | -3.573 |
| w24 | 9 | -0.094055 | -4.905 |
| w25 | 6 | -0.16501 | -12.807 |
| w26 | 6 | 0.013512 | -0.768 |
| w27 | 9 | -0.011852 | -0.603 |
| w28 | 8 | -0.087513 | -8.574 |
| w29 | 8 | 0.246887 | 24.679 |
| w30 | 6 | 0.003969 | -0.79 |
| w31 | 7 | -0.087069 | -8.248 |
| w32 | 8 | -0.041403 | -5.085 |

