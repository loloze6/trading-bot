# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | 0.232535 | 37.285 |
| w15 | 7 | 0.078167 | 3.918 |
| w16 | 10 | -0.043752 | -0.386 |
| w17 | 7 | -0.07368 | -6.345 |
| w18 | 8 | -0.049425 | -5.336 |
| w19 | 3 | 0.084088 | 2.684 |
| w20 | 5 | 0.13807 | 6.339 |
| w21 | 7 | -0.006039 | -3.828 |
| w22 | 9 | -0.005816 | -1.492 |
| w23 | 5 | 0.005493 | -2.09 |
| w24 | 9 | 0.069052 | 8.573 |
| w25 | 8 | -0.043971 | -6.142 |
| w26 | 7 | 0.128171 | 5.175 |
| w27 | 8 | 0.092223 | 12.508 |
| w28 | 8 | -0.033561 | -2.93 |
| w29 | 5 | 0.106708 | 7.218 |
| w30 | 4 | 0.003439 | -1.58 |
| w31 | 5 | -0.059034 | -5.318 |
| w32 | 8 | -0.14589 | -11.49 |

