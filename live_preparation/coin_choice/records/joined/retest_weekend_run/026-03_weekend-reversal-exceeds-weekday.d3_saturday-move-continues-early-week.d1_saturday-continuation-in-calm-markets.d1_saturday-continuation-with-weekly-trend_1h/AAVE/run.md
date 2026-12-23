# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.019057 | 5.459 |
| w21 | 12 | 0.001914 | -9.752 |
| w22 | 16 | -0.011135 | 2.051 |
| w23 | 10 | -0.016263 | -8.043 |
| w24 | 9 | -0.027299 | 2.346 |
| w25 | 6 | 0.018494 | 3.045 |
| w26 | 7 | -0.000284 | -6.468 |
| w27 | 12 | -0.012648 | -1.911 |
| w28 | 6 | 0.018626 | -0.045 |
| w29 | 24 | 0.001154 | 3.349 |
| w30 | 10 | 0.051497 | 9.831 |
| w31 | 12 | -0.038865 | -11.688 |
| w32 | 12 | -0.000633 | 0.533 |

