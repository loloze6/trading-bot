# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.151456 | -7.189 |
| w17 | 10 | 0.044254 | 1.417 |
| w18 | 17 | -0.086232 | -5.931 |
| w19 | 8 | 0.154147 | 7.185 |
| w20 | 12 | -0.091985 | -12.295 |
| w21 | 10 | 0.109133 | -2.808 |
| w22 | 13 | -0.103365 | -9.18 |
| w23 | 11 | -0.047779 | -9.258 |
| w24 | 14 | 0.142813 | 13.152 |
| w25 | 11 | 0.234729 | 22.153 |
| w26 | 23 | 0.077616 | 0.045 |
| w27 | 13 | -0.021083 | 2.168 |
| w28 | 5 | 0.137049 | 6.089 |
| w29 | 9 | 0.156299 | 9.462 |
| w30 | 8 | 0.049793 | 0.594 |
| w31 | 7 | 0.118938 | 4.588 |
| w32 | 14 | 0.033113 | 1.745 |

