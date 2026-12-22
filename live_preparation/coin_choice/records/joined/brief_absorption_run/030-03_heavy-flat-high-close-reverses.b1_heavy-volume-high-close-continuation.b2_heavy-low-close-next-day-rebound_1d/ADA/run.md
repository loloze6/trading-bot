# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | 0.053275 | 7.276 |
| w11 | 11 | -0.02778 | -4.438 |
| w12 | 12 | 0.219806 | 13.769 |
| w13 | 16 | 0.152541 | 17.306 |
| w14 | 15 | 0.195805 | 19.117 |
| w15 | 9 | -0.030004 | -2.466 |
| w16 | 10 | 0.042914 | 6.357 |
| w17 | 10 | 0.154183 | 13.654 |
| w18 | 8 | -0.050818 | -5.676 |
| w19 | 5 | 0.092424 | 4.899 |
| w20 | 10 | 0.031839 | -1.781 |
| w21 | 9 | 0.175068 | 8.654 |
| w22 | 11 | 0.015063 | 3.181 |
| w23 | 10 | -0.089331 | -11.648 |
| w24 | 13 | -0.091194 | -7.412 |
| w25 | 6 | 0.048444 | 1.931 |
| w26 | 9 | 0.109292 | 4.038 |
| w27 | 13 | -0.052104 | -0.334 |
| w28 | 10 | 0.068286 | 4.307 |
| w29 | 7 | 0.042854 | 2.977 |
| w30 | 14 | 0.0232 | -4.263 |
| w31 | 7 | 0.243407 | 13.036 |
| w32 | 13 | -0.219917 | -29.428 |

