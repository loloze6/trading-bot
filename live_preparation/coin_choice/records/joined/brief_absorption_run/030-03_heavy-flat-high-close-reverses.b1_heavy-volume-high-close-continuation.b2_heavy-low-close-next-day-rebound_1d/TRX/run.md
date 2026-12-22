# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.01085 | 0.701 |
| w16 | 19 | 0.025467 | 13.728 |
| w17 | 11 | 0.162434 | 14.557 |
| w18 | 9 | -0.126795 | -8.551 |
| w19 | 9 | 0.026846 | 0.616 |
| w20 | 18 | 0.149425 | 21.344 |
| w21 | 8 | 0.059604 | -1.783 |
| w22 | 13 | 0.05983 | 2.412 |
| w23 | 9 | -0.034392 | -3.803 |
| w24 | 5 | 0.102715 | 7.728 |
| w25 | 9 | 0.106491 | 8.191 |
| w26 | 11 | 0.101353 | 10.389 |
| w27 | 6 | 0.014335 | 16.42 |
| w28 | 4 | 0.02531 | 1.41 |
| w29 | 12 | -0.129021 | -10.066 |
| w30 | 7 | 0.044233 | -1.087 |
| w31 | 10 | 0.070757 | 3.05 |
| w32 | 9 | -0.145235 | -12.102 |

