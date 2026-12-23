# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.001972 | -5.98 |
| w20 | 3 | 0.126141 | -4.476 |
| w21 | 4 | -0.024398 | -19.051 |
| w22 | 5 | -0.112132 | -1.01 |
| w23 | 8 | -0.00083 | -4.01 |
| w24 | 14 | -0.140739 | 47.989 |
| w25 | 6 | -0.000229 | 34.535 |
| w26 | 7 | -0.034742 | -1.959 |
| w27 | 4 | 0.055666 | 34.895 |
| w28 | 2 | 0.111718 | 3.44 |
| w29 | 12 | 0.178436 | 12.98 |
| w30 | 2 | -0.108112 | 2.294 |
| w31 | 4 | 0.03934 | -5.534 |
| w32 | 9 | -0.031812 | 4.534 |

