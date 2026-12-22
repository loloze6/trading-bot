# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.010309 | -0.363 |
| w18 | 8 | 0.051311 | -6.399 |
| w19 | 4 | 0.004233 | -0.999 |
| w20 | 2 | 0.042868 | 3.355 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.016354 | 9.56 |
| w23 | 6 | -0.048345 | -8.231 |
| w24 | 10 | -0.010552 | -1.055 |
| w25 | 6 | 0.026929 | 2.496 |
| w26 | 10 | 0.066256 | -15.09 |
| w27 | 2 | -0.007039 | 0.537 |
| w28 | 5 | 0.067813 | -14.384 |
| w29 | 4 | -0.000534 | -5.611 |
| w30 | 6 | -0.010558 | 1.936 |
| w31 | 7 | -0.020567 | -0.336 |
| w32 | 8 | -0.036628 | -6.999 |

