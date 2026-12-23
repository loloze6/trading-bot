# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 25 | 0.050773 | 2.638 |
| w20 | 25 | 0.010104 | 19.581 |
| w21 | 26 | 0.011458 | -29.144 |
| w22 | 30 | 0.002166 | -0.832 |
| w23 | 28 | 0.007247 | 6.985 |
| w24 | 22 | -0.00397 | 8.761 |
| w25 | 28 | 0.03496 | 9.047 |
| w26 | 22 | 0.043567 | -1.971 |
| w27 | 26 | 0.021892 | -1.511 |
| w28 | 26 | 0.003604 | 2.339 |
| w29 | 27 | -0.009102 | -5.82 |
| w30 | 22 | 0.008941 | -1.844 |
| w31 | 19 | -0.007403 | 1.943 |
| w32 | 32 | 0.005813 | -7.227 |

