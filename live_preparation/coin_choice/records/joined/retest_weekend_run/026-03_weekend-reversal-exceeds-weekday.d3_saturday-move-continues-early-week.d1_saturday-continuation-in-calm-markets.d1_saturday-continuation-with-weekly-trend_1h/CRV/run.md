# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 22 | -0.004782 | -8.039 |
| w20 | 11 | 0.025542 | 0.026 |
| w21 | 14 | 0.003953 | -11.884 |
| w22 | 13 | -0.002098 | 4.907 |
| w23 | 13 | 0.02491 | 12.448 |
| w24 | 14 | -0.002695 | 3.96 |
| w25 | 2 | 0.001705 | -0.478 |
| w26 | 7 | 0.055984 | 13.142 |
| w27 | 9 | 0.011359 | -8.109 |
| w28 | 8 | -0.001737 | -3.082 |
| w29 | 12 | 0.033875 | -2.666 |
| w30 | 6 | 0.01737 | -6.242 |
| w31 | 19 | -0.002839 | -2.641 |
| w32 | 10 | 0.023296 | 11.414 |

