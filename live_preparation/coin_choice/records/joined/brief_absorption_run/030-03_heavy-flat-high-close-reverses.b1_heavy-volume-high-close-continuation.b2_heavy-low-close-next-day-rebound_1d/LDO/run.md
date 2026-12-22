# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | 0.076107 | -3.003 |
| w22 | 10 | -0.112839 | -7.019 |
| w23 | 12 | 0.312026 | 20.804 |
| w24 | 19 | 0.075294 | 9.999 |
| w25 | 10 | 0.047113 | -0.011 |
| w26 | 14 | 0.179011 | 13.217 |
| w27 | 13 | -0.036048 | -1.298 |
| w28 | 10 | 0.116824 | 5.882 |
| w29 | 11 | 0.150025 | 16.183 |
| w30 | 12 | 0.166849 | 13.47 |
| w31 | 12 | 0.042634 | 0.05 |
| w32 | 12 | -0.045488 | -4.047 |

