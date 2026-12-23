# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.106343 | -1.999 |
| w17 | 8 | 0.022459 | -0.235 |
| w18 | 10 | -0.079638 | -3.529 |
| w19 | 3 | 0.15089 | 4.654 |
| w20 | 10 | -0.067644 | -6.01 |
| w21 | 6 | 0.186454 | 5.499 |
| w22 | 8 | -0.040713 | -2.272 |
| w23 | 6 | 0.047269 | 0.385 |
| w24 | 6 | 0.181665 | 10.503 |
| w25 | 6 | 0.228175 | 12.491 |
| w26 | 17 | 0.102897 | 7.787 |
| w27 | 9 | 0.05114 | 5.48 |
| w28 | 2 | 0.200582 | 4.537 |
| w29 | 5 | 0.051322 | 0.787 |
| w30 | 5 | 0.018759 | -0.268 |
| w31 | 6 | 0.172999 | 6.185 |
| w32 | 6 | -0.063809 | -4.686 |

