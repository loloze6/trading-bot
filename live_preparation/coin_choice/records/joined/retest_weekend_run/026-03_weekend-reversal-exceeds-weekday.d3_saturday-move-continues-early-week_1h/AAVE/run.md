# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 29 | 0.001347 | -7.195 |
| w18 | 26 | 0.023442 | 4.494 |
| w19 | 17 | 0.01684 | 1.119 |
| w20 | 21 | 0.022081 | -6.499 |
| w21 | 27 | -0.000269 | -10.701 |
| w22 | 31 | -0.006732 | 3.215 |
| w23 | 26 | 0.005074 | -8.864 |
| w24 | 27 | -0.015641 | 3.412 |
| w25 | 28 | 0.051559 | 12.259 |
| w26 | 25 | 0.037929 | -1.454 |
| w27 | 30 | 0.014163 | -3.026 |
| w28 | 19 | 0.064574 | -15.376 |
| w29 | 28 | 0.021937 | 5.603 |
| w30 | 31 | 0.021198 | 12.204 |
| w31 | 27 | -0.03889 | -8.755 |
| w32 | 28 | 0.026937 | 5.786 |

