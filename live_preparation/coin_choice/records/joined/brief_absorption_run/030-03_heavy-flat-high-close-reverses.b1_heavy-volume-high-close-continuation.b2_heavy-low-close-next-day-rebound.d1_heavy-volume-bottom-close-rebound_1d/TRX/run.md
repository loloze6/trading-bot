# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | -0.028516 | -1.832 |
| w16 | 14 | -0.005542 | 2.236 |
| w17 | 8 | 0.105896 | 7.233 |
| w18 | 4 | -0.06415 | -0.937 |
| w19 | 6 | 0.049025 | 3.178 |
| w20 | 15 | 0.161746 | 14.979 |
| w21 | 6 | 0.125591 | 5.093 |
| w22 | 9 | 0.080544 | 4.297 |
| w23 | 7 | -0.04939 | -3.651 |
| w24 | 4 | 0.07701 | 4.856 |
| w25 | 6 | 0.112131 | 6.576 |
| w26 | 6 | 0.04513 | 2.636 |
| w27 | 5 | 0.025281 | 14.884 |
| w28 | 3 | 0.040357 | 2.017 |
| w29 | 8 | -0.12299 | -5.634 |
| w30 | 7 | -0.005704 | -1.304 |
| w31 | 6 | 0.084037 | 3.687 |
| w32 | 8 | -0.128775 | -8.366 |

