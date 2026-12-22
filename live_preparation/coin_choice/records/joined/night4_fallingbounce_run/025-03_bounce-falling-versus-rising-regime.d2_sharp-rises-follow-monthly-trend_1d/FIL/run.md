# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.038187 | -1.68 |
| w18 | 4 | 0.163062 | -2.87 |
| w19 | 3 | -0.010843 | -2.081 |
| w20 | 3 | 0.065698 | -1.131 |
| w21 | 4 | 0.09 | 3.673 |
| w22 | 7 | 0.008251 | -10.661 |
| w23 | 4 | -0.041743 | -7.527 |
| w24 | 7 | -0.188695 | -9.649 |
| w25 | 5 | 0.155165 | 16.047 |
| w26 | 7 | 0.16205 | -4.279 |
| w27 | 6 | -0.060384 | 5.133 |
| w28 | 3 | 0.276813 | 4.995 |
| w29 | 4 | 0.031959 | 8.325 |
| w30 | 5 | -0.231506 | -17.617 |
| w31 | 5 | -0.006204 | 3.374 |
| w32 | 7 | -0.229616 | -13.351 |

