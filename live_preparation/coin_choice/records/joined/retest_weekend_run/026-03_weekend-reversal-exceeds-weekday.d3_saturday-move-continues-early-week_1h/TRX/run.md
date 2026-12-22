# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 27 | -0.015513 | 12.331 |
| w16 | 30 | 0.021942 | -13.461 |
| w17 | 28 | 0.004434 | 5.486 |
| w18 | 26 | 0.024023 | -12.331 |
| w19 | 22 | -0.007386 | 4.866 |
| w20 | 28 | 0.027742 | 22.272 |
| w21 | 26 | 0.004807 | -6.496 |
| w22 | 29 | 0.041316 | 2.326 |
| w23 | 29 | -0.015433 | 0.437 |
| w24 | 29 | -0.006615 | -15.754 |
| w25 | 31 | -0.011387 | 13.817 |
| w26 | 27 | -0.070514 | 19.661 |
| w27 | 27 | 0.006817 | 3.073 |
| w28 | 22 | 0.005133 | -6.601 |
| w29 | 30 | 0.041913 | 9.439 |
| w30 | 31 | -0.038399 | -6.395 |
| w31 | 31 | -0.035356 | -18.298 |
| w32 | 34 | -0.011958 | -10.052 |

