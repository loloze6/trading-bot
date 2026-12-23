# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 30 | -0.127936 | -18.083 |
| w19 | 16 | 0.070312 | 9.349 |
| w20 | 27 | -0.026045 | -5.421 |
| w21 | 20 | -0.057262 | -12.307 |
| w22 | 32 | 0.016468 | 17.664 |
| w23 | 24 | -0.107763 | -14.064 |
| w24 | 57 | -0.109012 | 11.765 |
| w25 | 31 | -0.000873 | -3.521 |
| w26 | 37 | -0.04252 | 3.111 |
| w27 | 47 | -0.029602 | 24.242 |
| w28 | 14 | -0.063407 | -5.06 |
| w29 | 54 | -0.11698 | -1.44 |
| w30 | 13 | -0.199345 | -10.315 |
| w31 | 13 | -0.139701 | -12.852 |
| w32 | 34 | 0.052587 | 14.409 |

