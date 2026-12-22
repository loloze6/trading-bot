# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 18 | -0.051308 | 5.206 |
| w13 | 25 | 0.021453 | -8.276 |
| w14 | 28 | 0.021121 | -9.428 |
| w15 | 32 | -0.024657 | -9.216 |
| w16 | 27 | -0.001186 | -15.882 |
| w17 | 26 | 0.007528 | -5.444 |
| w18 | 25 | -0.003995 | -14.381 |
| w19 | 22 | -0.006196 | 5.47 |
| w20 | 27 | 0.031388 | 8.974 |
| w21 | 20 | -0.002806 | -6.413 |
| w22 | 26 | -0.027986 | -4.661 |
| w23 | 28 | 0.002652 | -7.708 |
| w24 | 28 | -0.007504 | 4.342 |
| w25 | 28 | 0.045508 | 12.05 |
| w26 | 30 | 0.015923 | -1.583 |
| w27 | 33 | 0.002361 | 9.459 |
| w28 | 28 | 0.065438 | 3.315 |
| w29 | 31 | -0.019901 | -16.14 |
| w30 | 26 | 0.005547 | -9.219 |
| w31 | 29 | -0.038839 | -7.609 |
| w32 | 29 | 0.006061 | 7.033 |

