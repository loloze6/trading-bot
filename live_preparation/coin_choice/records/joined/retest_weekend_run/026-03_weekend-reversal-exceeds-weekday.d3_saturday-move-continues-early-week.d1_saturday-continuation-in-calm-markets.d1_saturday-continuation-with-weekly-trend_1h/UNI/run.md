# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | 0.019519 | 1.662 |
| w20 | 6 | -0.015964 | 4.364 |
| w21 | 14 | 0.001619 | -4.328 |
| w22 | 23 | 0.000591 | -8.1 |
| w23 | 14 | 0.011556 | 1.768 |
| w24 | 8 | 0.017719 | -4.22 |
| w25 | 2 | -0.004758 | -1.272 |
| w26 | 4 | 0.025847 | 16.877 |
| w27 | 10 | 0.01459 | 2.54 |
| w28 | 7 | 0.024283 | -1.522 |
| w29 | 12 | -0.003101 | 0.947 |
| w30 | 10 | 0.019469 | 3.696 |
| w31 | 20 | -0.039131 | -10.242 |
| w32 | 8 | -0.010348 | -1.038 |

