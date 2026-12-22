# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 26 | -0.015735 | -9.831 |
| w17 | 29 | 0.00037 | -3.314 |
| w18 | 25 | 0.034695 | -7.7 |
| w19 | 22 | -0.005225 | -6.175 |
| w20 | 27 | 0.030927 | 0.693 |
| w21 | 26 | 0.003141 | 0.967 |
| w22 | 24 | -0.006528 | 4.671 |
| w23 | 23 | 0.040166 | 9.018 |
| w24 | 31 | -0.007347 | 5.625 |
| w25 | 29 | 0.055474 | 11.752 |
| w26 | 23 | 0.034002 | 22.958 |
| w27 | 33 | 0.027383 | 42.809 |
| w28 | 27 | 0.06638 | 4.233 |
| w29 | 27 | 0.02739 | 1.867 |
| w30 | 23 | 0.015089 | -9.991 |
| w31 | 24 | 0.005002 | 1.571 |
| w32 | 28 | 0.030736 | 4.363 |

