# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | -0.002909 | 0.0 |
| w10 | 11 | -0.02747 | 4.008 |
| w11 | 12 | 0.000655 | 27.357 |
| w12 | 8 | 0.011475 | 14.449 |
| w13 | 6 | -0.000187 | -0.157 |
| w14 | 22 | -0.003838 | 9.599 |
| w15 | 8 | 0.015135 | 5.351 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.005821 | 8.045 |
| w18 | 13 | 0.036199 | -4.516 |
| w19 | 20 | 0.041987 | 21.398 |
| w20 | 16 | -0.004151 | 13.262 |
| w21 | 10 | 0.013212 | 2.943 |
| w22 | 10 | 0.000548 | -3.128 |
| w23 | 10 | -0.002496 | 7.702 |
| w24 | 10 | 0.070197 | 14.876 |
| w25 | 2 | -0.007743 | -7.214 |
| w26 | 7 | 0.021581 | 18.675 |
| w27 | 12 | 0.003314 | 10.711 |
| w28 | 2 | 0.005415 | -0.192 |
| w29 | 22 | -0.009427 | -1.638 |
| w30 | 16 | -0.031874 | 0.851 |
| w31 | 14 | 0.001954 | 8.193 |
| w32 | 14 | -0.021627 | -3.006 |

