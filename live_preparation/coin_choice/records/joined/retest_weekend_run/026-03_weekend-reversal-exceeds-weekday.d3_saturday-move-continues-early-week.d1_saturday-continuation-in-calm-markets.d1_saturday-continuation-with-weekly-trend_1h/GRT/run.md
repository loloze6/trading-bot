# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.003691 | -3.68 |
| w21 | 19 | -0.013164 | -22.619 |
| w22 | 8 | -0.024963 | -1.508 |
| w23 | 10 | 0.004246 | 9.253 |
| w24 | 8 | 0.016273 | -4.254 |
| w25 | 4 | 0.038478 | 4.787 |
| w26 | 14 | 0.05494 | 1.869 |
| w27 | 14 | 0.017051 | 26.625 |
| w28 | 10 | 0.032166 | 1.266 |
| w29 | 18 | 0.017877 | -11.057 |
| w30 | 8 | 0.000382 | -5.053 |
| w31 | 14 | -0.007913 | -0.76 |
| w32 | 10 | 0.014909 | 4.084 |

