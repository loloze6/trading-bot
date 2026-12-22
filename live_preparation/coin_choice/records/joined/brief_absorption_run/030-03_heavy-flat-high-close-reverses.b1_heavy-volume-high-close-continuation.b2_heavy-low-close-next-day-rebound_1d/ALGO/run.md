# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 22 | 0.029839 | 7.381 |
| w15 | 11 | -0.107727 | -12.04 |
| w16 | 11 | -0.058098 | -2.587 |
| w17 | 7 | 0.06638 | 2.633 |
| w18 | 13 | 0.152482 | 19.979 |
| w19 | 7 | -0.069861 | -9.613 |
| w20 | 11 | -0.126593 | -14.618 |
| w21 | 20 | 0.169841 | 12.957 |
| w22 | 9 | -0.115724 | -8.594 |
| w23 | 14 | 0.08389 | -0.496 |
| w24 | 15 | 0.058869 | 12.656 |
| w25 | 7 | 0.071657 | 6.925 |
| w26 | 8 | 0.018674 | -1.361 |
| w27 | 13 | -0.027876 | -0.638 |
| w28 | 16 | 0.12993 | 6.74 |
| w29 | 13 | 0.137016 | 12.012 |
| w30 | 13 | 0.153995 | 6.229 |
| w31 | 9 | 0.081671 | 3.658 |
| w32 | 8 | 0.050108 | 0.326 |

