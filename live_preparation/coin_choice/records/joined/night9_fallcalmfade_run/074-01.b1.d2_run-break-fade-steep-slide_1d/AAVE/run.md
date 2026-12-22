# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.050859 | -3.609 |
| w18 | 10 | -0.092862 | -11.175 |
| w19 | 11 | 0.088614 | 7.248 |
| w20 | 6 | -0.061032 | -3.773 |
| w21 | 13 | 0.0763 | 5.409 |
| w22 | 6 | 0.067544 | 1.415 |
| w23 | 7 | -0.058861 | -5.429 |
| w24 | 4 | 0.030887 | -0.714 |
| w25 | 2 | -0.007264 | -0.526 |
| w26 | 7 | 0.04115 | 0.339 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.058738 | 4.906 |
| w29 | 1 | -0.005703 | -0.104 |
| w30 | 13 | -0.089792 | -7.552 |
| w31 | 15 | -0.068447 | -5.856 |
| w32 | 9 | 0.084337 | 4.765 |

