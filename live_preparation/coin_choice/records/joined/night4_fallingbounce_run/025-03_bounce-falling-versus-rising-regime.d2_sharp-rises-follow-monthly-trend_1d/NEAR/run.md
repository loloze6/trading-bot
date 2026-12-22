# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.050458 | 8.911 |
| w23 | 4 | -0.004906 | 12.791 |
| w24 | 7 | 0.05558 | 73.188 |
| w25 | 4 | -0.113282 | 41.623 |
| w26 | 3 | -0.005526 | 0.62 |
| w27 | 3 | -0.031554 | -11.416 |
| w28 | 0 | -0.086719 | 0.0 |
| w29 | 4 | -0.027191 | 2.673 |
| w30 | 5 | -0.052441 | -5.618 |
| w31 | 4 | 0.005841 | -5.952 |
| w32 | 8 | -0.060416 | 12.894 |

