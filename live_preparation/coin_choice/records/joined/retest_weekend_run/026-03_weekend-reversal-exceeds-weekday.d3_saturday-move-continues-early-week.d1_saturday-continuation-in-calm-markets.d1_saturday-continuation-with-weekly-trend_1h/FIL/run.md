# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 16 | 0.028611 | 20.25 |
| w20 | 2 | 0.002061 | 2.65 |
| w21 | 14 | 0.002389 | -14.172 |
| w22 | 4 | -0.01805 | -3.393 |
| w23 | 12 | 0.017812 | 4.649 |
| w24 | 9 | 0.038781 | 11.23 |
| w25 | 2 | 0.009731 | 16.251 |
| w26 | 13 | 0.046842 | -7.139 |
| w27 | 14 | 0.01585 | 3.422 |
| w28 | 8 | 0.01875 | 1.161 |
| w29 | 23 | -0.005665 | -10.709 |
| w30 | 7 | 0.013902 | 2.543 |
| w31 | 6 | -0.019639 | 1.508 |
| w32 | 12 | -0.013741 | -7.137 |

