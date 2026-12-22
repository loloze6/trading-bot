# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.012595 | 0.017 |
| w22 | 3 | 0.050697 | 1.554 |
| w23 | 11 | -0.011963 | -2.414 |
| w24 | 4 | 0.056102 | 2.081 |
| w25 | 4 | 0.126189 | 10.411 |
| w26 | 12 | 0.055836 | 3.648 |
| w27 | 3 | -0.035879 | -1.759 |
| w28 | 11 | 0.121499 | 10.813 |
| w29 | 5 | -0.198182 | -10.124 |
| w30 | 14 | 0.005115 | 1.003 |
| w31 | 15 | -0.020576 | -2.962 |
| w32 | 4 | 0.09035 | 3.581 |

