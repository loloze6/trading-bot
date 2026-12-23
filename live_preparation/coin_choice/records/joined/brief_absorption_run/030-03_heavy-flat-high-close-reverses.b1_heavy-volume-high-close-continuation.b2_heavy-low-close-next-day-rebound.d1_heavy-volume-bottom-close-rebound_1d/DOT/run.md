# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 6 | 0.012339 | 2.103 |
| w17 | 7 | 0.049103 | 3.837 |
| w18 | 5 | 0.040251 | 1.084 |
| w19 | 5 | -0.025917 | -2.191 |
| w20 | 7 | 0.089691 | 4.49 |
| w21 | 9 | 0.14318 | 4.582 |
| w22 | 4 | -0.090484 | -5.519 |
| w23 | 6 | 0.043616 | -0.894 |
| w24 | 5 | -0.053409 | -3.352 |
| w25 | 7 | 0.052434 | 4.031 |
| w26 | 7 | -0.035047 | -3.526 |
| w27 | 5 | -0.163424 | -10.141 |
| w28 | 5 | 0.093299 | 1.973 |
| w29 | 5 | 0.124986 | 6.872 |
| w30 | 12 | 0.112604 | 2.845 |
| w31 | 4 | 0.12998 | 4.915 |
| w32 | 7 | 0.094233 | 0.986 |

