# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.003588 | 6.561 |
| w18 | 27 | 0.028336 | -26.823 |
| w19 | 26 | 0.034659 | 19.304 |
| w20 | 27 | 0.019569 | -2.381 |
| w21 | 28 | 0.010376 | -12.013 |
| w22 | 33 | -0.022038 | -9.696 |
| w23 | 24 | 0.020438 | 6.787 |
| w24 | 30 | 0.020357 | 6.474 |
| w25 | 26 | 0.030954 | 9.048 |
| w26 | 23 | 0.005901 | 2.461 |
| w27 | 32 | 0.035073 | 14.529 |
| w28 | 20 | 0.072537 | 1.047 |
| w29 | 24 | 0.003668 | -3.048 |
| w30 | 21 | 0.016422 | -9.192 |
| w31 | 22 | -0.063038 | -12.282 |
| w32 | 29 | 0.003862 | 6.156 |

