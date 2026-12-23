# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.096361 | -6.171 |
| w21 | 3 | -0.049978 | -3.496 |
| w22 | 5 | -0.030226 | -7.195 |
| w23 | 6 | -0.07199 | -0.633 |
| w24 | 1 | -0.303821 | -7.83 |
| w25 | 4 | 0.344792 | 167.439 |
| w26 | 6 | 0.168983 | 6.722 |
| w27 | 6 | 0.021279 | -19.32 |
| w28 | 5 | 0.255275 | 4.459 |
| w29 | 5 | -0.046659 | 3.293 |
| w30 | 2 | 0.02798 | 3.421 |
| w31 | 8 | -0.0877 | -4.639 |
| w32 | 7 | -0.02663 | -9.41 |

