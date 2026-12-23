# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | 0.002192 | -3.402 |
| w20 | 11 | -0.015576 | 10.83 |
| w21 | 14 | -0.012993 | -7.269 |
| w22 | 16 | -0.013136 | 1.372 |
| w23 | 14 | 0.013568 | -5.511 |
| w24 | 8 | 0.002574 | 10.096 |
| w25 | 4 | 0.010506 | 0.546 |
| w26 | 7 | 0.03989 | 3.89 |
| w27 | 11 | 0.001931 | -6.955 |
| w28 | 6 | 0.029583 | 5.111 |
| w29 | 24 | -0.013016 | -10.89 |
| w30 | 6 | 0.017874 | -2.046 |
| w31 | 6 | -0.047414 | 0.787 |
| w32 | 15 | -0.001745 | -1.922 |

