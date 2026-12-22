# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 34 | -0.051252 | -4.945 |
| w2 | 22 | 0.191037 | 60.799 |
| w3 | 41 | 0.16455 | 17.048 |
| w4 | 36 | -0.068585 | -15.287 |
| w5 | 35 | 0.002465 | 70.171 |
| w6 | 40 | 0.059147 | 107.184 |
| w7 | 28 | 0.037539 | 0.897 |
| w8 | 28 | -0.082902 | -19.902 |
| w9 | 28 | 0.051669 | 11.838 |
| w10 | 36 | -0.010701 | 34.072 |
| w11 | 27 | -0.013464 | 72.022 |
| w12 | 20 | -0.010689 | -17.995 |
| w13 | 38 | -0.029974 | -41.731 |
| w14 | 26 | -0.093143 | 4.145 |
| w15 | 39 | -0.017349 | 131.938 |
| w16 | 36 | 0.073528 | 23.069 |
| w17 | 23 | -0.04 | -22.293 |
| w18 | 29 | 0.056052 | 7.6 |
| w19 | 27 | 0.022919 | 21.841 |
| w20 | 28 | -0.128931 | 7.677 |
| w21 | 24 | -0.020552 | 49.022 |
| w22 | 34 | -0.071632 | -19.356 |
| w23 | 35 | -0.171321 | -44.72 |
| w24 | 32 | 0.041477 | -29.74 |
| w25 | 28 | 0.0115 | 43.997 |
| w26 | 25 | -0.014998 | 1.183 |
| w27 | 38 | 0.117029 | 32.267 |
| w28 | 33 | 0.013436 | 4.99 |
| w29 | 33 | -0.023435 | 16.031 |
| w30 | 32 | 0.013946 | 34.539 |
| w31 | 30 | 0.054212 | 27.476 |
| w32 | 30 | -0.26452 | -58.767 |

