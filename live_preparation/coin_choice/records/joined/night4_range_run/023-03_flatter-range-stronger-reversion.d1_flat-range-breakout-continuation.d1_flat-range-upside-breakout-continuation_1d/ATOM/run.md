# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 38 | -0.254423 | -12.127 |
| w13 | 34 | 0.002873 | -25.346 |
| w14 | 29 | 0.092764 | 63.363 |
| w15 | 25 | 0.030537 | 7.453 |
| w16 | 43 | -0.105824 | 17.458 |
| w17 | 21 | -0.030031 | -5.9 |
| w18 | 28 | -0.129206 | -1.355 |
| w19 | 17 | -0.032677 | -10.301 |
| w20 | 43 | 0.050595 | -18.266 |
| w21 | 26 | 0.061485 | 1.607 |
| w22 | 30 | 0.016449 | 4.02 |
| w23 | 12 | -0.140723 | -8.51 |
| w24 | 58 | 0.038427 | 34.353 |
| w25 | 28 | 0.047508 | -2.632 |
| w26 | 17 | -0.084158 | -20.947 |
| w27 | 30 | 0.040121 | 17.434 |
| w28 | 20 | -0.074591 | -15.527 |
| w29 | 31 | -0.046842 | -4.815 |
| w30 | 15 | -0.009055 | -10.976 |
| w31 | 22 | 0.07273 | 11.123 |
| w32 | 37 | -0.020941 | -19.358 |

