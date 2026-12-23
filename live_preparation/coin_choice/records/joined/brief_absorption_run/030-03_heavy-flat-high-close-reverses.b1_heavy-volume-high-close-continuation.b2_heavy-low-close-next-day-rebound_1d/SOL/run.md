# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | -0.071823 | -9.635 |
| w20 | 7 | 0.00646 | -3.135 |
| w21 | 13 | -0.108095 | -25.608 |
| w22 | 5 | 0.050551 | 3.09 |
| w23 | 7 | 0.140829 | 8.852 |
| w24 | 10 | 0.105622 | 14.727 |
| w25 | 4 | 0.129336 | 8.144 |
| w26 | 3 | 0.155877 | 3.424 |
| w27 | 7 | 0.009438 | 2.174 |
| w28 | 9 | 0.034339 | 2.803 |
| w29 | 8 | -0.089655 | -6.18 |
| w30 | 3 | 0.097691 | 4.042 |
| w31 | 6 | 0.188271 | 10.258 |
| w32 | 9 | -0.038817 | -2.659 |

