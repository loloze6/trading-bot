# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 12 | 0.151693 | 55.277 |
| w7 | 4 | 0.062294 | -0.531 |
| w8 | 3 | 0.07387 | 4.752 |
| w9 | 10 | 0.078309 | -13.904 |
| w10 | 6 | -0.07297 | -0.281 |
| w11 | 4 | 0.248451 | -4.706 |
| w12 | 5 | -0.08701 | -8.363 |
| w13 | 6 | 0.136992 | -6.866 |
| w14 | 6 | 0.132448 | 23.316 |
| w15 | 6 | 0.265559 | 186.823 |
| w16 | 8 | 0.098021 | 41.471 |
| w17 | 10 | 0.041299 | 21.372 |
| w18 | 1 | -0.002564 | 0.958 |
| w19 | 2 | 0.110637 | -0.138 |
| w20 | 2 | 0.050268 | -1.499 |
| w21 | 10 | 0.052898 | -7.206 |
| w22 | 5 | -0.208518 | -8.758 |
| w23 | 3 | -0.111318 | 1.318 |
| w24 | 5 | 0.085329 | -3.528 |
| w25 | 7 | -0.131828 | -8.158 |
| w26 | 6 | 0.155434 | 0.699 |
| w27 | 9 | 0.195608 | 125.098 |
| w28 | 2 | 0.041233 | -0.09 |
| w29 | 11 | 0.034452 | 20.602 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.020125 | -3.027 |
| w32 | 11 | 0.009257 | -6.745 |

