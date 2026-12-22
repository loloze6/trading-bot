# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | -0.070397 | 5.417 |
| w16 | 41 | -0.148847 | 39.02 |
| w17 | 24 | 0.062382 | 17.372 |
| w18 | 22 | 0.001898 | -4.864 |
| w19 | 28 | -0.026336 | -7.589 |
| w20 | 40 | 0.030121 | 1.629 |
| w21 | 29 | -0.059835 | -32.824 |
| w22 | 57 | -0.034761 | 19.99 |
| w23 | 38 | -0.015758 | 6.844 |
| w24 | 62 | -0.023294 | 31.272 |
| w25 | 39 | 0.071397 | 21.479 |
| w26 | 34 | 0.185917 | 41.353 |
| w27 | 44 | 0.068243 | 102.842 |
| w28 | 39 | -0.205424 | -12.915 |
| w29 | 49 | 0.11427 | 28.504 |
| w30 | 27 | -0.040955 | -10.121 |
| w31 | 42 | 0.044874 | 11.66 |
| w32 | 49 | 0.073864 | 10.714 |

