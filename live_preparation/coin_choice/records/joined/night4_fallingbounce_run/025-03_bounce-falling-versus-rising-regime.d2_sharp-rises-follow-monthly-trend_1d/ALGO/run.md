# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | 0.079614 | 38.026 |
| w15 | 3 | 0.131017 | 0.393 |
| w16 | 8 | 0.1213 | 15.023 |
| w17 | 4 | 0.079546 | -2.517 |
| w18 | 5 | 0.207241 | 4.436 |
| w19 | 4 | -0.031655 | 7.817 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | 0.133819 | -26.839 |
| w22 | 10 | -0.02074 | -12.69 |
| w23 | 1 | -0.191438 | -0.859 |
| w24 | 10 | -0.007683 | 18.75 |
| w25 | 8 | 0.270458 | 22.575 |
| w26 | 1 | 0.033782 | 0.361 |
| w27 | 10 | 0.119028 | 73.761 |
| w28 | 3 | 0.258091 | 5.403 |
| w29 | 6 | 0.105667 | 18.207 |
| w30 | 2 | 0.033318 | 1.982 |
| w31 | 7 | -0.021004 | -5.344 |
| w32 | 8 | -0.018515 | -1.285 |

