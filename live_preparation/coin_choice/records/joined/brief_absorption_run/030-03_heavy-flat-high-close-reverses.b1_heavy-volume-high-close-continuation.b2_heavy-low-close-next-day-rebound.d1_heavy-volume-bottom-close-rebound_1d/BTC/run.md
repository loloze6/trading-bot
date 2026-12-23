# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | -0.039402 | -3.61 |
| w2 | 9 | -0.20893 | -12.401 |
| w3 | 6 | 0.178911 | 15.054 |
| w4 | 8 | -0.017446 | -2.893 |
| w5 | 7 | -9.4e-05 | 1.688 |
| w6 | 6 | 0.02764 | 1.993 |
| w7 | 9 | 0.133705 | 8.509 |
| w8 | 5 | 0.164195 | 6.452 |
| w9 | 11 | -0.007422 | -7.968 |
| w10 | 3 | 0.049382 | 1.825 |
| w11 | 6 | 0.256178 | 19.245 |
| w12 | 7 | -0.020401 | -1.679 |
| w13 | 5 | 0.234974 | 9.362 |
| w14 | 4 | 0.065805 | 4.027 |
| w15 | 6 | 0.060596 | 8.221 |
| w16 | 5 | -0.039362 | -1.116 |
| w17 | 5 | 0.108653 | 2.281 |
| w18 | 6 | 0.00143 | -0.506 |
| w19 | 4 | 0.015049 | -0.136 |
| w20 | 8 | 0.065553 | 0.85 |
| w21 | 8 | 0.255882 | 11.765 |
| w22 | 5 | 0.126992 | 10.041 |
| w23 | 2 | 0.24536 | 5.683 |
| w24 | 9 | 0.097734 | 6.394 |
| w25 | 9 | -0.11489 | -5.529 |
| w26 | 4 | 0.031851 | 0.321 |
| w27 | 3 | 0.064819 | 0.983 |
| w28 | 9 | 0.088778 | 6.921 |
| w29 | 7 | 0.005138 | 0.633 |
| w30 | 5 | 0.018477 | 0.04 |
| w31 | 5 | 0.11661 | 0.208 |
| w32 | 6 | -0.074388 | -4.829 |

