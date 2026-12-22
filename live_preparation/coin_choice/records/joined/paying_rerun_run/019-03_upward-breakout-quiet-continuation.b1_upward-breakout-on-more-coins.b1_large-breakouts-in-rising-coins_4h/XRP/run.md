# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | 0.054298 | 85.74 |
| w7 | 7 | 0.02761 | 4.473 |
| w8 | 4 | -0.031492 | -1.882 |
| w9 | 13 | 0.123519 | 19.587 |
| w10 | 14 | -0.00978 | 10.158 |
| w11 | 13 | 0.034492 | -0.579 |
| w12 | 14 | 0.015248 | 1.88 |
| w13 | 16 | -0.013718 | 10.684 |
| w14 | 18 | -0.083817 | 33.382 |
| w15 | 25 | 0.0419 | 83.134 |
| w16 | 25 | 0.091825 | 51.625 |
| w17 | 17 | -0.004111 | 12.467 |
| w18 | 15 | -0.012333 | -7.083 |
| w19 | 16 | 0.069066 | -2.22 |
| w20 | 8 | -0.032702 | 1.12 |
| w21 | 12 | -0.079896 | 4.7 |
| w22 | 20 | 0.116223 | -6.474 |
| w23 | 18 | 0.293154 | 3.318 |
| w24 | 22 | -0.017404 | 3.891 |
| w25 | 10 | 0.029507 | -6.13 |
| w26 | 17 | 0.002333 | 2.762 |
| w27 | 25 | 0.113238 | 53.154 |
| w28 | 13 | -0.013717 | 3.801 |
| w29 | 20 | -0.006343 | 11.435 |
| w30 | 9 | -0.037474 | -4.118 |
| w31 | 12 | 0.077564 | -7.64 |
| w32 | 15 | 0.087517 | 17.754 |

