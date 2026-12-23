# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 21 | 0.003621 | 4.454 |
| w14 | 28 | -0.000205 | 5.948 |
| w15 | 25 | -0.01491 | 1.272 |
| w16 | 28 | -0.005154 | -20.905 |
| w17 | 27 | 0.015874 | 5.085 |
| w18 | 25 | 0.029777 | -12.955 |
| w19 | 24 | 0.019818 | 7.825 |
| w20 | 29 | 0.032731 | 27.825 |
| w21 | 24 | 0.006537 | -10.653 |
| w22 | 30 | -0.015803 | 6.623 |
| w23 | 27 | 0.014301 | 5.02 |
| w24 | 26 | 0.04779 | -4.517 |
| w25 | 31 | 0.033712 | 0.489 |
| w26 | 20 | -0.000342 | 3.823 |
| w27 | 25 | 0.026896 | 4.909 |
| w28 | 22 | 0.069782 | -1.971 |
| w29 | 28 | 0.002978 | -3.597 |
| w30 | 23 | 0.060353 | 3.048 |
| w31 | 17 | -0.034197 | -9.581 |
| w32 | 25 | 0.016667 | 9.338 |

