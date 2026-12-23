# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.013613 | 0.823 |
| w23 | 16 | 0.008415 | 0.22 |
| w24 | 12 | 0.001906 | -2.555 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.074013 | 4.274 |
| w27 | 4 | 0.012253 | 0.221 |
| w28 | 18 | 0.076195 | -5.631 |
| w29 | 20 | 0.002774 | -8.126 |
| w30 | 12 | -0.00016 | -7.477 |
| w31 | 16 | -0.014315 | -6.985 |
| w32 | 14 | -0.004655 | -15.809 |

