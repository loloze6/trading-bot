# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.07649 | -7.086 |
| w2 | 12 | -0.14088 | -9.635 |
| w3 | 9 | 0.230248 | 21.48 |
| w4 | 10 | -0.106445 | -16.278 |
| w5 | 10 | 0.053949 | 9.798 |
| w6 | 7 | 0.033011 | 4.439 |
| w7 | 10 | 0.118973 | 9.592 |
| w8 | 8 | 0.188414 | 11.772 |
| w9 | 13 | 0.022885 | -8.022 |
| w10 | 6 | 0.055382 | 4.337 |
| w11 | 9 | 0.145815 | 16.45 |
| w12 | 10 | -0.027675 | -4.635 |
| w13 | 8 | 0.153976 | 7.063 |
| w14 | 5 | 0.04022 | 4.642 |
| w15 | 8 | 0.052213 | 10.312 |
| w16 | 6 | -0.056456 | -2.537 |
| w17 | 7 | 0.141869 | 8.096 |
| w18 | 7 | 0.014135 | 0.705 |
| w19 | 8 | 0.01986 | 0.45 |
| w20 | 10 | 0.062904 | 1.041 |
| w21 | 11 | 0.163341 | 7.389 |
| w22 | 10 | 0.171113 | 19.591 |
| w23 | 6 | 0.142965 | 4.27 |
| w24 | 10 | 0.148227 | 18.713 |
| w25 | 13 | -0.11899 | -9.952 |
| w26 | 6 | 0.092843 | 5.259 |
| w27 | 7 | 0.110212 | 7.74 |
| w28 | 14 | 0.051266 | 5.554 |
| w29 | 10 | 0.063837 | 5.621 |
| w30 | 6 | 0.012813 | -0.748 |
| w31 | 9 | -0.043066 | -14.116 |
| w32 | 7 | -0.048917 | -3.861 |

