# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked); w9 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8287 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.014042 | 0.471 |
| w11 | 7 | 0.025506 | 6.801 |
| w12 | 6 | -0.002301 | 24.089 |
| w13 | 8 | -0.003883 | 7.45 |
| w14 | 12 | -0.005133 | -1.115 |
| w15 | 14 | -0.029815 | 80.269 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.009531 | -2.297 |
| w18 | 20 | 0.017273 | -13.461 |
| w19 | 14 | 0.016439 | 11.159 |
| w20 | 12 | 0.018441 | 5.954 |
| w21 | 15 | 0.009174 | -12.074 |
| w22 | 15 | 0.011334 | 0.687 |
| w23 | 12 | 0.005802 | 14.196 |
| w24 | 12 | 0.023541 | 9.38 |
| w25 | 4 | -0.00293 | -4.895 |
| w26 | 8 | 0.05936 | -5.316 |
| w27 | 10 | 0.000977 | 21.804 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.03341 | -4.164 |
| w30 | 19 | -0.004527 | -4.685 |
| w31 | 22 | -0.02167 | -7.913 |
| w32 | 7 | -0.003198 | 4.932 |

