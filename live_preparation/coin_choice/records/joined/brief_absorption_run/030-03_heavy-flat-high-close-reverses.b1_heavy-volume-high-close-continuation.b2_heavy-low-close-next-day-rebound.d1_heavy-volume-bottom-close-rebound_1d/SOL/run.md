# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | -0.058133 | -4.743 |
| w20 | 5 | 0.052386 | 1.016 |
| w21 | 7 | -0.037998 | -9.117 |
| w22 | 1 | 0.065975 | 0.694 |
| w23 | 4 | 0.141102 | 4.956 |
| w24 | 5 | 0.075407 | 5.375 |
| w25 | 3 | 0.069504 | 2.137 |
| w26 | 0 | 0.090642 | 0.0 |
| w27 | 5 | -0.005138 | 0.571 |
| w28 | 5 | 0.029186 | 0.65 |
| w29 | 5 | -0.057392 | -2.636 |
| w30 | 3 | 0.13197 | 2.356 |
| w31 | 5 | 0.277969 | 11.079 |
| w32 | 6 | 0.032988 | 2.063 |

