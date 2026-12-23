# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.000828 | 3.734 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.005555 | -4.236 |
| w18 | 12 | 0.039701 | -5.733 |
| w19 | 16 | -0.00564 | 3.755 |
| w20 | 11 | 0.020534 | 6.965 |
| w21 | 20 | 0.007743 | -11.876 |
| w22 | 16 | -0.018531 | -4.434 |
| w23 | 21 | 0.000496 | -2.081 |
| w24 | 8 | -0.012251 | 7.975 |
| w25 | 4 | 0.023483 | -2.365 |
| w26 | 9 | 0.053848 | 3.939 |
| w27 | 14 | 0.013939 | -1.139 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.018552 | -16.514 |
| w30 | 8 | 0.027627 | 0.992 |
| w31 | 16 | 0.010067 | 6.036 |
| w32 | 16 | 0.001007 | 3.586 |

