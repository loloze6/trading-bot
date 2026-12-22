# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | 0.059186 | -9.48 |
| w15 | 9 | -0.047905 | 22.348 |
| w16 | 9 | 0.166619 | 134.749 |
| w17 | 7 | -0.053894 | -3.113 |
| w18 | 3 | -0.056094 | 4.073 |
| w19 | 6 | -0.395445 | -19.698 |
| w20 | 2 | -0.080892 | -11.201 |
| w21 | 3 | 0.390778 | 99.711 |
| w22 | 9 | -0.09971 | -14.973 |
| w23 | 7 | -0.139418 | -1.198 |
| w24 | 6 | -0.268475 | -12.645 |
| w25 | 6 | 0.026609 | 100.214 |
| w26 | 3 | -0.176937 | 0.099 |
| w27 | 9 | 0.235531 | 57.798 |
| w28 | 1 | 0.264676 | 6.98 |
| w29 | 6 | -0.034394 | 8.934 |
| w30 | 2 | 0.024768 | 3.069 |
| w31 | 9 | 0.003315 | 4.875 |
| w32 | 9 | 0.102642 | 7.005 |

