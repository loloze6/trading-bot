# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | -0.030089 | 20.92 |
| w14 | 10 | 0.063238 | 118.568 |
| w15 | 3 | -0.119089 | -0.383 |
| w16 | 4 | -0.047192 | -15.521 |
| w17 | 8 | -0.036879 | -6.754 |
| w18 | 3 | -0.029796 | -10.996 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.152141 | 25.692 |
| w21 | 4 | -0.233173 | -24.824 |
| w22 | 7 | -0.195057 | -18.551 |
| w23 | 7 | -0.087771 | -12.851 |
| w24 | 10 | 0.057608 | 20.571 |
| w25 | 4 | -0.03744 | -6.408 |
| w26 | 4 | 0.065516 | 2.11 |
| w27 | 6 | -0.049675 | 8.144 |
| w28 | 1 | 0.296624 | 4.653 |
| w29 | 12 | 0.020024 | 45.3 |
| w30 | 2 | -0.194375 | -1.03 |
| w31 | 7 | 0.006968 | 5.86 |
| w32 | 14 | -0.0964 | 27.198 |

