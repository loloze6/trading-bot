# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 10 | -0.0015 | 6.035 |
| w7 | 10 | 0.085036 | 3.762 |
| w8 | 6 | 0.101105 | 4.882 |
| w9 | 13 | 0.154887 | 15.84 |
| w10 | 12 | 0.046814 | 0.185 |
| w11 | 10 | 0.041049 | 5.469 |
| w12 | 5 | 0.034324 | -1.705 |
| w13 | 8 | 0.163148 | 8.54 |
| w14 | 10 | 0.043411 | 4.521 |
| w15 | 16 | 0.031765 | 11.549 |
| w16 | 8 | -0.105527 | -3.849 |
| w17 | 9 | 0.155028 | 13.988 |
| w18 | 6 | 0.065596 | 2.905 |
| w19 | 10 | -0.026735 | -6.327 |
| w20 | 9 | -0.014917 | -5.617 |
| w21 | 15 | 0.131909 | 18.241 |
| w22 | 13 | -0.05865 | -5.7 |
| w23 | 15 | -0.101871 | -9.281 |
| w24 | 10 | -0.190888 | -13.074 |
| w25 | 13 | -0.047761 | -5.694 |
| w26 | 10 | 0.042928 | 2.559 |
| w27 | 15 | 0.075064 | 21.434 |
| w28 | 7 | 0.0162 | 1.834 |
| w29 | 7 | 0.011668 | -0.404 |
| w30 | 2 | -0.057726 | -1.229 |
| w31 | 6 | 0.065647 | -1.61 |
| w32 | 11 | 0.047338 | 0.278 |

