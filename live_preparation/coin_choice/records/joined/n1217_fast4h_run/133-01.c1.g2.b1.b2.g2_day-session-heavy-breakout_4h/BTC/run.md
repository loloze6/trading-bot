# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | 0.018343 | 5.482 |
| w2 | 28 | 0.020134 | 12.726 |
| w3 | 40 | -0.0066 | 18.522 |
| w4 | 46 | 0.023664 | 5.381 |
| w5 | 48 | -0.01786 | -0.21 |
| w6 | 51 | 0.039645 | 6.602 |
| w7 | 25 | -0.033415 | 2.92 |
| w8 | 22 | 0.056331 | 7.997 |
| w9 | 29 | 0.055976 | 1.1 |
| w10 | 25 | 0.106674 | 7.965 |
| w11 | 31 | -0.042584 | 2.703 |
| w12 | 23 | 0.101806 | 16.83 |
| w13 | 48 | 0.094514 | 13.469 |
| w14 | 31 | 0.005351 | -0.974 |
| w15 | 57 | 0.049612 | 17.982 |
| w16 | 46 | 0.002064 | -4.64 |
| w17 | 30 | 0.005586 | 3.479 |
| w18 | 32 | 0.000985 | -6.778 |
| w19 | 20 | 0.015253 | -6.962 |
| w20 | 25 | -0.029933 | 1.499 |
| w21 | 18 | 0.078878 | 8.974 |
| w22 | 20 | -0.079647 | 12.337 |
| w23 | 18 | 0.021648 | -3.224 |
| w24 | 32 | -0.101943 | -5.868 |
| w25 | 35 | 0.109541 | 25.135 |
| w26 | 37 | 0.010105 | -1.369 |
| w27 | 39 | -0.031913 | 10.932 |
| w28 | 33 | 0.050806 | -2.864 |
| w29 | 33 | 0.005966 | 7.707 |
| w30 | 28 | 0.014283 | -8.462 |
| w31 | 31 | 0.055473 | 2.435 |
| w32 | 33 | -0.025392 | 0.657 |

