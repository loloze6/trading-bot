# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.022328 | -0.941 |
| w23 | 14 | -0.046117 | -10.391 |
| w24 | 16 | 0.070656 | 17.27 |
| w25 | 4 | -0.094389 | -2.991 |
| w26 | 8 | -0.024773 | -3.438 |
| w27 | 11 | 0.113604 | 8.416 |
| w28 | 8 | 0.108672 | 4.314 |
| w29 | 10 | 0.106195 | 7.873 |
| w30 | 12 | 0.046047 | 1.654 |
| w31 | 10 | 0.06919 | 4.984 |
| w32 | 19 | 0.09968 | 22.132 |

