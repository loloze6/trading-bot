# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 28 | -0.014223 | -22.791 |
| w17 | 23 | 0.006946 | -3.359 |
| w18 | 27 | 0.037719 | -16.716 |
| w19 | 28 | -0.017961 | -4.031 |
| w20 | 30 | -0.002539 | 13.74 |
| w21 | 24 | -0.02134 | -2.181 |
| w22 | 29 | -0.002105 | 0.105 |
| w23 | 25 | 0.007055 | -0.406 |
| w24 | 31 | -0.007349 | 1.798 |
| w25 | 22 | 0.038603 | 9.425 |
| w26 | 28 | -0.01277 | -0.265 |
| w27 | 29 | 0.004464 | 7.777 |
| w28 | 26 | 0.084148 | 3.272 |
| w29 | 26 | -0.00661 | -6.098 |
| w30 | 23 | 0.0191 | -11.289 |
| w31 | 24 | -0.065488 | -13.518 |
| w32 | 23 | 0.005987 | 10.996 |

