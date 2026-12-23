# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 45 | -0.037408 | 0.603 |
| w2 | 25 | 0.165241 | 85.49 |
| w3 | 53 | -0.006371 | 90.039 |
| w4 | 33 | -0.010955 | 6.467 |
| w5 | 41 | 0.040574 | 97.737 |
| w6 | 45 | 0.094025 | 104.998 |
| w7 | 26 | -0.026921 | -5.001 |
| w8 | 19 | 0.073695 | 4.804 |
| w9 | 13 | -0.083267 | -11.522 |
| w10 | 34 | 0.06813 | 40.12 |
| w11 | 46 | 0.101702 | 50.597 |
| w12 | 16 | -0.017334 | -3.429 |
| w13 | 38 | 0.008798 | 14.297 |
| w14 | 34 | -0.013306 | 19.353 |
| w15 | 33 | 0.097393 | 141.304 |
| w16 | 45 | -0.008843 | 23.738 |
| w17 | 28 | 0.087739 | 13.16 |
| w18 | 33 | 0.056888 | 7.479 |
| w19 | 24 | -0.020756 | -6.419 |
| w20 | 17 | 0.011629 | -4.198 |
| w21 | 19 | -0.122864 | -17.287 |
| w22 | 39 | 0.021442 | 64.202 |
| w23 | 21 | 0.059854 | 6.376 |
| w24 | 35 | 0.018522 | 50.424 |
| w25 | 30 | 0.12054 | 56.788 |
| w26 | 30 | -0.072888 | -9.248 |
| w27 | 40 | 0.00902 | 55.973 |
| w28 | 19 | -0.010057 | -2.191 |
| w29 | 48 | 0.02885 | 10.657 |
| w30 | 16 | -0.001246 | -7.339 |
| w31 | 36 | -0.014099 | -8.62 |
| w32 | 26 | 0.15775 | 28.747 |

