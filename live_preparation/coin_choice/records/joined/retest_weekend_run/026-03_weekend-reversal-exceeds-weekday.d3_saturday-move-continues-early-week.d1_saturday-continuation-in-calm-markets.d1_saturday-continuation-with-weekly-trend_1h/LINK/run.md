# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 4 | -0.003056 | -0.214 |
| w17 | 12 | 0.007305 | 5.583 |
| w18 | 9 | 0.043884 | -9.825 |
| w19 | 8 | 0.017795 | -0.06 |
| w20 | 7 | -0.017525 | 13.649 |
| w21 | 10 | -0.017402 | -9.692 |
| w22 | 18 | -0.022544 | 1.93 |
| w23 | 13 | 0.007393 | 0.262 |
| w24 | 11 | 0.030911 | 4.076 |
| w25 | 2 | 0.007661 | -5.54 |
| w26 | 11 | 0.062346 | 2.246 |
| w27 | 9 | 0.010024 | -9.428 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.013798 | -6.956 |
| w30 | 9 | 0.043283 | 3.936 |
| w31 | 17 | -0.031029 | -6.342 |
| w32 | 16 | 0.006888 | -0.919 |

