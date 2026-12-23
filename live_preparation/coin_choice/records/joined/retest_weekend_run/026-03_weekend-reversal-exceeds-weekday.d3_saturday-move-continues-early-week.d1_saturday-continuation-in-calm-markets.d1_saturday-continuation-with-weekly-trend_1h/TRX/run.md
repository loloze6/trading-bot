# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9418 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 19 | 0.029787 | -18.299 |
| w19 | 22 | -0.022738 | 1.831 |
| w20 | 7 | 0.004191 | 0.57 |
| w21 | 8 | 0.00233 | -5.145 |
| w22 | 11 | -0.012875 | -0.233 |
| w23 | 10 | 0.000469 | 5.008 |
| w24 | 17 | 0.023545 | -5.832 |
| w25 | 14 | -0.006298 | 16.787 |
| w26 | 18 | -0.000825 | 24.057 |
| w27 | 10 | -0.002058 | -14.177 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.019112 | 3.495 |
| w30 | 20 | -0.021003 | -6.345 |
| w31 | 26 | -0.038522 | -18.401 |
| w32 | 18 | -0.004374 | 3.877 |

