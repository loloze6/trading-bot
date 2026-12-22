# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.012308 | 0.541 |
| w15 | 24 | -0.03917 | 19.024 |
| w16 | 23 | 0.006574 | 6.36 |
| w17 | 26 | -0.005151 | 10.305 |
| w18 | 22 | 0.019347 | -6.472 |
| w19 | 24 | 0.034725 | -9.882 |
| w20 | 21 | 0.048345 | 6.355 |
| w21 | 22 | 0.063349 | 11.436 |
| w22 | 23 | 0.003175 | 17.378 |
| w23 | 29 | 0.002925 | -15.535 |
| w24 | 28 | 0.029185 | 29.615 |
| w25 | 26 | -0.001284 | 10.827 |
| w26 | 27 | 0.005435 | -3.234 |
| w27 | 23 | 0.007409 | 25.448 |
| w28 | 22 | 0.068523 | -12.998 |
| w29 | 27 | 0.013055 | -3.74 |
| w30 | 23 | 0.020661 | -1.668 |
| w31 | 26 | -0.024226 | -11.018 |
| w32 | 19 | 0.02198 | -1.163 |

