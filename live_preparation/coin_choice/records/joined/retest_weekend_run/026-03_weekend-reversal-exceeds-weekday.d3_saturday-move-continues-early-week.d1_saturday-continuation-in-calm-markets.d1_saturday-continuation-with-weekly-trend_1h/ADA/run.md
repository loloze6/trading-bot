# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.015917 | 7.052 |
| w14 | 4 | -0.007864 | 16.829 |
| w15 | 10 | -0.038341 | 10.998 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.010123 | 9.49 |
| w18 | 10 | 0.030473 | 0.174 |
| w19 | 13 | 0.043039 | 9.239 |
| w20 | 9 | -0.021431 | 2.898 |
| w21 | 12 | -0.025693 | -11.03 |
| w22 | 14 | -0.042223 | -4.119 |
| w23 | 18 | -0.000131 | -0.598 |
| w24 | 10 | 0.009032 | 9.653 |
| w25 | 4 | 0.012408 | 0.345 |
| w26 | 2 | 0.008177 | 2.215 |
| w27 | 12 | 0.017045 | 8.431 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.015184 | 0.733 |
| w30 | 14 | 0.00472 | -2.876 |
| w31 | 22 | -0.033643 | -10.463 |
| w32 | 10 | -0.010561 | 2.765 |

