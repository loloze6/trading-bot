# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 32 | -0.007262 | 2.974 |
| w18 | 23 | 0.011866 | -5.058 |
| w19 | 20 | -0.00178 | -0.913 |
| w20 | 29 | 0.025401 | 10.74 |
| w21 | 30 | 0.001566 | -8.027 |
| w22 | 35 | 0.006747 | -6.867 |
| w23 | 25 | 0.026547 | 4.384 |
| w24 | 23 | 0.024867 | -17.572 |
| w25 | 27 | 0.034801 | 2.304 |
| w26 | 20 | -0.029603 | 6.268 |
| w27 | 30 | 0.018053 | 2.276 |
| w28 | 24 | 0.073132 | -1.638 |
| w29 | 29 | 0.004001 | 3.305 |
| w30 | 23 | 0.026932 | 0.069 |
| w31 | 21 | -0.046104 | -8.103 |
| w32 | 30 | 0.012649 | 8.322 |

