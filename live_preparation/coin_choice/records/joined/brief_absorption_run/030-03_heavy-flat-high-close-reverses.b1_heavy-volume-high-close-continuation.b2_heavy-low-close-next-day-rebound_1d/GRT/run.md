# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | 0.152547 | 11.434 |
| w18 | 13 | 0.07218 | 5.19 |
| w19 | 12 | 0.084636 | 3.107 |
| w20 | 13 | 0.030641 | -1.222 |
| w21 | 10 | 0.028902 | -2.3 |
| w22 | 17 | -0.099549 | -6.124 |
| w23 | 14 | -0.003378 | -5.01 |
| w24 | 10 | 0.128652 | 26.039 |
| w25 | 9 | 0.074099 | 6.733 |
| w26 | 6 | -0.007637 | -2.407 |
| w27 | 12 | 0.023905 | 1.849 |
| w28 | 10 | -0.100665 | -11.764 |
| w29 | 12 | 0.022624 | 0.361 |
| w30 | 12 | 0.06687 | 1.524 |
| w31 | 9 | 0.076762 | 0.804 |
| w32 | 9 | 0.11785 | 5.048 |

