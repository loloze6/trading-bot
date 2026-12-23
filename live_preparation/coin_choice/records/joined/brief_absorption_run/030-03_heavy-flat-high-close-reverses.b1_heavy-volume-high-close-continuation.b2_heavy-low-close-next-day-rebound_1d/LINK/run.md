# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | 0.13613 | 18.895 |
| w14 | 13 | 0.098969 | 22.721 |
| w15 | 8 | 0.260765 | 15.031 |
| w16 | 6 | 0.186031 | 14.039 |
| w17 | 5 | 0.35119 | 18.541 |
| w18 | 6 | -0.047244 | -7.209 |
| w19 | 7 | 0.113561 | 4.156 |
| w20 | 11 | -0.055516 | -12.614 |
| w21 | 13 | 0.105687 | 6.514 |
| w22 | 11 | -0.037228 | -4.884 |
| w23 | 7 | -0.060498 | -4.538 |
| w24 | 9 | 0.009304 | 7.144 |
| w25 | 6 | -0.007789 | -2.306 |
| w26 | 9 | 0.012687 | -0.637 |
| w27 | 10 | -0.028835 | 0.362 |
| w28 | 6 | 0.101061 | 3.936 |
| w29 | 15 | 0.190459 | 21.444 |
| w30 | 3 | 0.02648 | 0.231 |
| w31 | 6 | 0.05817 | 0.655 |
| w32 | 11 | 0.040483 | 3.701 |

