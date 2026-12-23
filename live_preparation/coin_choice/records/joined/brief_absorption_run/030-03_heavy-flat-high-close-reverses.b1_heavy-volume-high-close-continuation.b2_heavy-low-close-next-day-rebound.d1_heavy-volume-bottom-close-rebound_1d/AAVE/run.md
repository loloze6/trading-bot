# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.0705 | 5.622 |
| w18 | 7 | -0.051438 | -4.839 |
| w19 | 4 | -0.061971 | -2.845 |
| w20 | 9 | 0.06412 | 3.032 |
| w21 | 11 | 0.051039 | 0.223 |
| w22 | 8 | -0.021806 | -0.652 |
| w23 | 6 | 0.008156 | 0.569 |
| w24 | 12 | -0.011013 | 3.926 |
| w25 | 8 | 0.082296 | 6.266 |
| w26 | 12 | -0.147776 | -10.481 |
| w27 | 4 | 0.127034 | 8.666 |
| w28 | 5 | 0.223976 | 9.216 |
| w29 | 4 | -0.075301 | -1.122 |
| w30 | 8 | 0.090663 | 2.591 |
| w31 | 5 | 0.104711 | 2.632 |
| w32 | 7 | -0.042434 | -0.115 |

