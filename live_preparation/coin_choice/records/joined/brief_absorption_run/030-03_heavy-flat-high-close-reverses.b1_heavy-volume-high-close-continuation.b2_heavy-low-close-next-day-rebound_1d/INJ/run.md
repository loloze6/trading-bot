# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | -0.154307 | -17.7 |
| w20 | 21 | -0.245892 | -30.267 |
| w21 | 17 | -0.029499 | -6.26 |
| w22 | 22 | -0.029526 | 8.68 |
| w23 | 7 | 0.062901 | 2.366 |
| w24 | 17 | 0.170369 | 37.843 |
| w25 | 4 | 0.01528 | 0.303 |
| w26 | 8 | -0.02751 | -5.152 |
| w27 | 8 | -0.024725 | -2.03 |
| w28 | 8 | -0.052856 | -6.241 |
| w29 | 6 | -0.152296 | -9.156 |
| w30 | 7 | 0.088631 | 2.852 |
| w31 | 15 | 0.070584 | 1.769 |
| w32 | 14 | 0.034307 | 3.734 |

