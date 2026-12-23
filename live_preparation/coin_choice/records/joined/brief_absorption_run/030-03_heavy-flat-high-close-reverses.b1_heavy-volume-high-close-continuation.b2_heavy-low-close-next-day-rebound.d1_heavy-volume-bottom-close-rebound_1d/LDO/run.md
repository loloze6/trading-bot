# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.07938 | -1.37 |
| w22 | 5 | -0.051283 | -1.808 |
| w23 | 7 | 0.352588 | 9.61 |
| w24 | 12 | 0.078683 | 8.16 |
| w25 | 7 | 0.027162 | -0.574 |
| w26 | 8 | 0.147997 | 6.708 |
| w27 | 11 | -0.045574 | -2.178 |
| w28 | 3 | 0.110198 | 4.442 |
| w29 | 7 | 0.08955 | 5.446 |
| w30 | 10 | 0.143616 | 8.0 |
| w31 | 8 | 0.13909 | 6.005 |
| w32 | 7 | 0.009429 | 0.766 |

