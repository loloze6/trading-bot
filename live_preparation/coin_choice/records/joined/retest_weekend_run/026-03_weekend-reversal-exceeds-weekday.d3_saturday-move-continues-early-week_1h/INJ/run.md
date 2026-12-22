# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 19 | -0.003058 | -5.186 |
| w20 | 25 | -0.000116 | -3.668 |
| w21 | 20 | 0.030686 | 4.718 |
| w22 | 29 | -0.007231 | -6.797 |
| w23 | 29 | -0.013197 | 2.178 |
| w24 | 29 | -0.006188 | 4.981 |
| w25 | 27 | 0.038386 | 17.459 |
| w26 | 26 | 0.003413 | 22.414 |
| w27 | 31 | 0.00741 | 1.364 |
| w28 | 23 | 0.079448 | 7.414 |
| w29 | 31 | 0.007374 | -14.319 |
| w30 | 15 | -0.018069 | -9.928 |
| w31 | 27 | -0.029633 | -22.285 |
| w32 | 25 | -0.022124 | -2.73 |

