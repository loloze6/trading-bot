# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.010709 | -0.183 |
| w23 | 12 | -0.012076 | -4.318 |
| w24 | 10 | -0.013211 | 1.688 |
| w25 | 2 | -0.13324 | -4.545 |
| w26 | 7 | -0.092426 | -3.97 |
| w27 | 7 | 0.094748 | 2.367 |
| w28 | 6 | 0.165904 | 3.988 |
| w29 | 5 | 0.04595 | 1.526 |
| w30 | 7 | -0.021426 | -2.715 |
| w31 | 7 | 0.09102 | 4.338 |
| w32 | 14 | -0.027125 | 2.08 |

