# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 15 | 0.01825 | 4.212 |
| w18 | 4 | 0.024014 | 2.435 |
| w19 | 14 | 0.035524 | 8.803 |
| w20 | 12 | 0.041131 | -17.586 |
| w21 | 10 | 0.012964 | -8.909 |
| w22 | 19 | -0.023401 | -9.715 |
| w23 | 20 | -0.005644 | -9.162 |
| w24 | 9 | -0.013872 | 1.641 |
| w25 | 4 | -0.005417 | -0.687 |
| w26 | 8 | 0.064901 | 2.868 |
| w27 | 12 | 0.010848 | 7.374 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.009127 | -8.55 |
| w30 | 14 | 0.04599 | -3.468 |
| w31 | 16 | -0.01445 | -8.418 |
| w32 | 11 | 0.00804 | -6.714 |

