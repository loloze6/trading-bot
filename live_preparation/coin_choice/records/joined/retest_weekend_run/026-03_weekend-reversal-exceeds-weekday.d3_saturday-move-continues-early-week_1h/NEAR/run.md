# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 30 | -0.038809 | -0.647 |
| w23 | 29 | -0.01288 | 4.496 |
| w24 | 24 | -0.003653 | 10.902 |
| w25 | 27 | 0.054812 | 26.013 |
| w26 | 21 | -0.007322 | 12.038 |
| w27 | 31 | 0.018508 | 29.422 |
| w28 | 23 | 0.069587 | -4.99 |
| w29 | 24 | -0.004119 | -9.06 |
| w30 | 24 | -0.004069 | -14.824 |
| w31 | 25 | -0.005219 | 8.766 |
| w32 | 32 | -0.001213 | 3.901 |

