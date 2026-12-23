# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.086826 | 4.752 |
| w2 | 12 | -0.105124 | -8.819 |
| w3 | 9 | 0.119223 | 5.784 |
| w4 | 10 | -0.036221 | -4.325 |
| w5 | 4 | -0.015258 | 1.235 |
| w6 | 5 | 0.139266 | 9.991 |
| w7 | 7 | 0.101115 | 4.297 |
| w8 | 4 | 0.118017 | 3.159 |
| w9 | 9 | 0.003807 | -2.268 |
| w10 | 4 | 0.003115 | 0.541 |
| w11 | 10 | -0.06135 | -3.409 |
| w12 | 7 | 0.292049 | 12.975 |
| w13 | 6 | 0.273113 | 15.415 |
| w14 | 9 | 0.190198 | 17.518 |
| w15 | 10 | 0.144935 | 12.685 |
| w16 | 5 | -0.009832 | 0.738 |
| w17 | 4 | 0.213735 | 5.552 |
| w18 | 8 | 0.068115 | 5.457 |
| w19 | 11 | 0.108845 | 6.956 |
| w20 | 11 | 0.148527 | 11.511 |
| w21 | 4 | 0.094422 | 4.538 |
| w22 | 7 | 0.046347 | 3.37 |
| w23 | 9 | -0.035844 | -2.345 |
| w24 | 8 | 0.037314 | 1.929 |
| w25 | 6 | 0.00764 | 1.234 |
| w26 | 6 | 0.117518 | 2.59 |
| w27 | 7 | -0.006028 | -0.823 |
| w28 | 6 | -0.051567 | -3.347 |
| w29 | 11 | 0.201144 | 17.9 |
| w30 | 8 | 0.005408 | -0.12 |
| w31 | 7 | -0.057884 | -4.04 |
| w32 | 8 | 0.1163 | 4.764 |

