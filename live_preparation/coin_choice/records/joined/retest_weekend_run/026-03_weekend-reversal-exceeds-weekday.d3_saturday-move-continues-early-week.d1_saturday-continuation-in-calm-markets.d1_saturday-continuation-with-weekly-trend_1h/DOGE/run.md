# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9315 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.019873 | -12.814 |
| w19 | 21 | 0.036443 | -7.04 |
| w20 | 7 | 0.030581 | 14.259 |
| w21 | 8 | 0.009844 | -4.518 |
| w22 | 14 | 0.008129 | 16.754 |
| w23 | 20 | 0.003118 | -1.794 |
| w24 | 11 | 0.019855 | 10.483 |
| w25 | 7 | -0.010425 | -1.252 |
| w26 | 2 | -0.014288 | -0.836 |
| w27 | 5 | -0.003819 | -4.501 |
| w28 | 12 | -0.001321 | -4.994 |
| w29 | 18 | 0.016072 | -6.096 |
| w30 | 8 | -0.006679 | -1.732 |
| w31 | 27 | 0.010966 | -6.381 |
| w32 | 14 | 0.00623 | -5.411 |

