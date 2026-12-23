# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | 0.033512 | 0.743 |
| w21 | 6 | 0.148937 | 3.727 |
| w22 | 10 | -0.057352 | -0.7 |
| w23 | 7 | -0.274125 | -14.041 |
| w24 | 14 | 0.016736 | 7.146 |
| w25 | 10 | 0.175903 | 12.831 |
| w26 | 7 | -0.026076 | -1.713 |
| w27 | 5 | -0.008538 | -0.686 |
| w28 | 6 | 0.113222 | 5.251 |
| w29 | 6 | 0.035346 | 1.595 |
| w30 | 10 | 0.046922 | 0.771 |
| w31 | 5 | 0.261592 | 11.178 |
| w32 | 8 | -0.048242 | -5.731 |

