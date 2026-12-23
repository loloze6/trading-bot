# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.163117 | 5.002 |
| w18 | 9 | -0.085884 | -7.376 |
| w19 | 11 | 0.054758 | 0.34 |
| w20 | 7 | -0.144508 | -10.14 |
| w21 | 10 | 0.117873 | 1.547 |
| w22 | 8 | 0.350884 | 27.098 |
| w23 | 6 | -0.020207 | -1.244 |
| w24 | 11 | -0.07785 | -5.638 |
| w25 | 7 | 0.06122 | 1.912 |
| w26 | 7 | 0.061073 | 0.659 |
| w27 | 10 | 0.116876 | 10.469 |
| w28 | 2 | -0.033614 | -3.335 |
| w29 | 14 | 0.057492 | 0.831 |
| w30 | 13 | -0.102047 | -10.402 |
| w31 | 5 | 0.009459 | -0.924 |
| w32 | 7 | -0.14498 | -5.498 |

