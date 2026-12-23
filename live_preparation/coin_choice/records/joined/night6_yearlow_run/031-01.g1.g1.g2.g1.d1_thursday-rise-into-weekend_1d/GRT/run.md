# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.062147 | 2.433 |
| w18 | 11 | 0.018928 | -4.627 |
| w19 | 7 | -0.124184 | -5.697 |
| w20 | 8 | 0.146901 | 8.258 |
| w21 | 7 | 0.147229 | 8.823 |
| w22 | 18 | 0.122032 | 38.539 |
| w23 | 7 | -0.050367 | -1.455 |
| w24 | 14 | -0.008528 | 11.755 |
| w25 | 11 | 0.02548 | 17.77 |
| w26 | 12 | 0.160521 | 5.183 |
| w27 | 15 | 0.156793 | 23.774 |
| w28 | 4 | 0.016922 | -1.838 |
| w29 | 12 | -0.079443 | -9.071 |
| w30 | 4 | -0.158112 | -6.863 |
| w31 | 10 | 0.140453 | -0.334 |
| w32 | 8 | -0.048884 | -13.94 |

