# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 25 | 0.032803 | -2.773 |
| w21 | 24 | 0.046649 | 0.597 |
| w22 | 26 | -0.026425 | 2.457 |
| w23 | 32 | 0.009389 | -2.519 |
| w24 | 39 | 0.004625 | -2.851 |
| w25 | 28 | 0.012949 | 41.864 |
| w26 | 22 | 0.005605 | 2.304 |
| w27 | 30 | 0.027005 | 3.834 |
| w28 | 21 | 0.092009 | -5.417 |
| w29 | 27 | 0.009076 | -8.351 |
| w30 | 34 | 0.027132 | -11.217 |
| w31 | 25 | -0.022599 | -12.205 |
| w32 | 26 | 0.014981 | -16.279 |

