# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 10 | -0.166502 | -0.506 |
| w15 | 12 | 0.039041 | 50.312 |
| w16 | 14 | 0.063748 | 27.899 |
| w17 | 12 | 0.170069 | 9.08 |
| w18 | 8 | -0.045286 | -6.047 |
| w19 | 7 | -0.053987 | -2.287 |
| w20 | 5 | -0.088043 | -1.994 |
| w21 | 9 | 0.072592 | 59.464 |
| w22 | 16 | 0.0036 | 1.768 |
| w23 | 8 | 0.02952 | 8.496 |
| w24 | 12 | 0.068136 | 1.576 |
| w25 | 13 | 0.092374 | 10.648 |
| w26 | 9 | 0.210755 | 13.6 |
| w27 | 18 | 0.065846 | 38.8 |
| w28 | 5 | 0.017745 | -2.913 |
| w29 | 14 | 0.053802 | 11.839 |
| w30 | 4 | -0.204404 | -11.041 |
| w31 | 11 | 0.037286 | -5.867 |
| w32 | 6 | 0.187343 | 11.286 |

