# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.005343 | -7.058 |
| w22 | 4 | 0.009212 | 0.157 |
| w23 | 4 | 0.243115 | 17.661 |
| w24 | 7 | 0.03777 | 6.416 |
| w25 | 2 | -0.081488 | -3.725 |
| w26 | 2 | 0.010145 | -0.489 |
| w27 | 2 | -0.110423 | -7.198 |
| w28 | 5 | -0.09099 | -9.861 |
| w29 | 4 | -0.026203 | -2.279 |
| w30 | 7 | 0.059096 | 2.569 |
| w31 | 3 | 0.061693 | 2.549 |
| w32 | 4 | 0.040044 | 1.861 |

