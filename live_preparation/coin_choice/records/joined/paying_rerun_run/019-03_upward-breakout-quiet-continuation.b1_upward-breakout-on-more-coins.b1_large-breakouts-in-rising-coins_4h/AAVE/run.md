# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | -0.014703 | -5.957 |
| w18 | 13 | -0.036202 | -16.853 |
| w19 | 12 | 0.026951 | 6.983 |
| w20 | 13 | -0.002832 | -1.327 |
| w21 | 10 | -0.029657 | -16.359 |
| w22 | 27 | -0.001543 | 13.827 |
| w23 | 15 | 0.089108 | -12.542 |
| w24 | 28 | -0.12076 | 8.666 |
| w25 | 18 | -0.05389 | -7.524 |
| w26 | 22 | 0.010177 | 3.778 |
| w27 | 33 | 0.043909 | 18.798 |
| w28 | 6 | -0.010439 | -3.481 |
| w29 | 41 | 0.03278 | 0.552 |
| w30 | 3 | -0.012861 | -2.577 |
| w31 | 3 | -0.083805 | -4.427 |
| w32 | 19 | 0.05996 | 23.596 |

