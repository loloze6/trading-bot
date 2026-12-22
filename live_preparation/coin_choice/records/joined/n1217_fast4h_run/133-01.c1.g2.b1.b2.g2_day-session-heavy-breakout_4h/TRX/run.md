# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | -0.075768 | 4.919 |
| w16 | 41 | -0.058074 | -7.324 |
| w17 | 23 | 0.017338 | 5.084 |
| w18 | 32 | -0.004806 | -7.08 |
| w19 | 35 | -0.028412 | -11.014 |
| w20 | 20 | -0.070324 | -1.605 |
| w21 | 21 | -0.005334 | -8.295 |
| w22 | 15 | -0.009015 | 3.765 |
| w23 | 31 | -0.001601 | -6.615 |
| w24 | 38 | -0.002289 | -8.307 |
| w25 | 40 | -0.005812 | -1.426 |
| w26 | 38 | 0.169731 | 24.045 |
| w27 | 42 | 0.167057 | 94.082 |
| w28 | 16 | 0.025981 | -3.592 |
| w29 | 44 | -0.03488 | -14.398 |
| w30 | 24 | 0.041861 | 1.438 |
| w31 | 32 | 0.088994 | -4.287 |
| w32 | 35 | -0.00151 | -3.846 |

