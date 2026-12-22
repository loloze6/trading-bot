# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | 0.024865 | 10.837 |
| w21 | 22 | 0.039806 | -4.001 |
| w22 | 26 | -0.004426 | 1.271 |
| w23 | 28 | -0.013138 | 0.699 |
| w24 | 28 | -0.018226 | -7.317 |
| w25 | 26 | 0.03049 | 6.284 |
| w26 | 26 | -0.00776 | 4.084 |
| w27 | 28 | 0.001179 | 10.82 |
| w28 | 30 | 0.067702 | -1.604 |
| w29 | 28 | -0.007412 | -8.277 |
| w30 | 27 | 0.034562 | -4.457 |
| w31 | 21 | -0.032576 | -14.366 |
| w32 | 29 | 0.012135 | -5.338 |

