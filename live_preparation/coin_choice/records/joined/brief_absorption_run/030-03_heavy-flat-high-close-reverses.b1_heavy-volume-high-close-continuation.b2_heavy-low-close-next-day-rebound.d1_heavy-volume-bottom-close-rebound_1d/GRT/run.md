# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.079689 | 2.301 |
| w18 | 10 | 0.172198 | 7.152 |
| w19 | 7 | 0.059458 | 0.955 |
| w20 | 8 | 0.044146 | 1.443 |
| w21 | 7 | 0.143503 | 5.303 |
| w22 | 8 | -0.084958 | -4.738 |
| w23 | 10 | 0.023644 | -0.842 |
| w24 | 8 | 0.140119 | 22.063 |
| w25 | 5 | 0.044229 | 1.933 |
| w26 | 3 | 0.004329 | -0.292 |
| w27 | 7 | -0.007142 | -0.781 |
| w28 | 7 | -0.086919 | -7.559 |
| w29 | 7 | -0.011779 | -2.002 |
| w30 | 7 | 0.063287 | 1.838 |
| w31 | 7 | 0.137745 | 3.305 |
| w32 | 3 | 0.086627 | 1.438 |

