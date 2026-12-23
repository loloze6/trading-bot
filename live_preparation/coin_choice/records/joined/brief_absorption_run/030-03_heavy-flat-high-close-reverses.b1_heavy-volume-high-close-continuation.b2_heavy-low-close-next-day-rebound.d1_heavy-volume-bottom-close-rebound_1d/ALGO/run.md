# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 14 | 0.066477 | 9.141 |
| w15 | 6 | -0.103243 | -6.341 |
| w16 | 2 | -0.102362 | -0.909 |
| w17 | 6 | 0.040066 | 1.118 |
| w18 | 7 | 0.123369 | 8.954 |
| w19 | 6 | -0.084779 | -6.241 |
| w20 | 11 | -0.128222 | -9.8 |
| w21 | 14 | 0.191563 | 16.133 |
| w22 | 4 | -0.072062 | -4.019 |
| w23 | 9 | 0.070073 | 1.345 |
| w24 | 8 | 0.02305 | 4.878 |
| w25 | 5 | 0.032581 | 2.778 |
| w26 | 6 | 0.008002 | -0.786 |
| w27 | 8 | -0.009899 | 1.041 |
| w28 | 9 | 0.225062 | 9.172 |
| w29 | 9 | 0.139017 | 8.863 |
| w30 | 7 | 0.105188 | 1.037 |
| w31 | 6 | 0.083177 | 1.904 |
| w32 | 3 | 0.07596 | 1.279 |

