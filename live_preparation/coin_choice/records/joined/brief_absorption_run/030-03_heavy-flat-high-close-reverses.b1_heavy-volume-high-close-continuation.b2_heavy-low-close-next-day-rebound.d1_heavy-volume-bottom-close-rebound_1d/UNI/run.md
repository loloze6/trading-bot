# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.139699 | 7.215 |
| w18 | 6 | -0.008624 | -1.608 |
| w19 | 5 | 0.025479 | -0.525 |
| w20 | 10 | 0.095931 | 8.394 |
| w21 | 7 | 0.068918 | 1.702 |
| w22 | 11 | -0.092132 | -7.674 |
| w23 | 10 | 0.074005 | 4.421 |
| w24 | 9 | -0.084606 | -4.607 |
| w25 | 8 | -0.101486 | -4.633 |
| w26 | 5 | 0.040428 | 1.533 |
| w27 | 3 | -0.095823 | -3.065 |
| w28 | 3 | 0.191264 | 6.676 |
| w29 | 8 | -0.043895 | -1.922 |
| w30 | 11 | -0.039312 | -2.877 |
| w31 | 4 | 0.136894 | 4.714 |
| w32 | 8 | -0.031028 | -0.822 |

