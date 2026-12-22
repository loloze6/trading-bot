# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 22 | 0.040951 | 8.865 |
| w22 | 29 | -0.026081 | -15.167 |
| w23 | 27 | 0.016454 | 5.0 |
| w24 | 28 | -0.002226 | -4.438 |
| w25 | 29 | 0.047433 | -5.406 |
| w26 | 27 | 0.023642 | -3.236 |
| w27 | 26 | 0.020153 | 13.853 |
| w28 | 27 | 0.054555 | -13.265 |
| w29 | 29 | 0.013272 | 13.052 |
| w30 | 19 | 0.023571 | -1.707 |
| w31 | 24 | -0.017056 | -7.899 |
| w32 | 32 | 0.027178 | 7.802 |

