# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 24 | 0.045532 | -4.001 |
| w15 | 20 | -0.015431 | 1.71 |
| w16 | 27 | 0.013317 | -9.525 |
| w17 | 28 | 0.018419 | 8.331 |
| w18 | 20 | -0.008314 | 0.955 |
| w19 | 18 | 0.033185 | 9.677 |
| w20 | 27 | 0.040218 | -15.31 |
| w21 | 25 | 0.049047 | -2.249 |
| w22 | 25 | -0.004584 | -6.222 |
| w23 | 32 | 0.016679 | -5.642 |
| w24 | 26 | -0.002117 | 1.99 |
| w25 | 23 | 0.058951 | 8.59 |
| w26 | 26 | 0.013603 | 13.614 |
| w27 | 29 | -0.002875 | 20.484 |
| w28 | 25 | 0.073457 | -9.816 |
| w29 | 30 | -0.014915 | -11.892 |
| w30 | 28 | 0.030186 | -5.232 |
| w31 | 29 | -0.012214 | -17.448 |
| w32 | 29 | 0.031144 | 6.218 |

