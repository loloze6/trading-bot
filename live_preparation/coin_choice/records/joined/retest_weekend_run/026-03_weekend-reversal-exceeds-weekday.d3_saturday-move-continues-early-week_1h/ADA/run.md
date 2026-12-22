# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 23 | 0.016606 | 12.224 |
| w11 | 23 | 0.006546 | 5.984 |
| w12 | 28 | 0.017128 | 3.784 |
| w13 | 20 | 0.040034 | -5.16 |
| w14 | 26 | 0.014689 | 11.228 |
| w15 | 21 | -0.011293 | 2.383 |
| w16 | 32 | -0.036326 | 1.573 |
| w17 | 25 | -0.030149 | 6.476 |
| w18 | 22 | -0.00374 | -8.404 |
| w19 | 19 | 0.021683 | 2.477 |
| w20 | 24 | 0.003845 | 13.061 |
| w21 | 26 | -0.010063 | -11.73 |
| w22 | 32 | -0.038837 | -8.347 |
| w23 | 29 | -0.011673 | 2.627 |
| w24 | 29 | 0.011345 | 11.952 |
| w25 | 27 | 0.039641 | 15.957 |
| w26 | 21 | -0.025908 | 14.948 |
| w27 | 27 | 0.01764 | 6.067 |
| w28 | 21 | 0.033865 | -3.249 |
| w29 | 22 | 0.02304 | 5.31 |
| w30 | 25 | 0.030316 | -6.924 |
| w31 | 28 | -0.032061 | -13.249 |
| w32 | 27 | 0.005758 | -8.051 |

