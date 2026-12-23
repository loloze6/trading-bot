# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked); w9 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9430 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.046165 | 2.552 |
| w11 | 10 | -0.024269 | -1.315 |
| w12 | 15 | -0.0164 | 6.674 |
| w13 | 4 | -0.002525 | 1.912 |
| w14 | 17 | 0.001896 | 23.536 |
| w15 | 8 | -0.016658 | 16.718 |
| w16 | 4 | -0.01574 | 2.39 |
| w17 | 13 | 0.005085 | 1.113 |
| w18 | 13 | 0.023266 | -6.475 |
| w19 | 17 | 0.025464 | 23.568 |
| w20 | 6 | -0.032345 | 4.818 |
| w21 | 14 | 0.023211 | -8.589 |
| w22 | 6 | 0.021777 | 4.393 |
| w23 | 11 | -0.007525 | -11.795 |
| w24 | 10 | -0.001237 | 7.6 |
| w25 | 2 | -0.00226 | 0.645 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.011821 | -4.432 |
| w28 | 7 | 0.073385 | -1.881 |
| w29 | 11 | 0.004106 | 1.062 |
| w30 | 11 | 0.00505 | -3.971 |
| w31 | 18 | -0.000906 | -10.556 |
| w32 | 11 | 0.005698 | 8.606 |

