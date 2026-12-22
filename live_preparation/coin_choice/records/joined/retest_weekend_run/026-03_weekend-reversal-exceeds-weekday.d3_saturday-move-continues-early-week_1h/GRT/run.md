# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | -0.012019 | 0.346 |
| w18 | 26 | 0.018986 | -18.935 |
| w19 | 21 | -0.016719 | -12.411 |
| w20 | 24 | 0.014856 | -8.579 |
| w21 | 23 | -0.004956 | -20.177 |
| w22 | 34 | 0.001173 | 42.721 |
| w23 | 24 | 0.011376 | 9.2 |
| w24 | 25 | 0.050873 | 0.94 |
| w25 | 28 | 0.021202 | 8.291 |
| w26 | 26 | 0.009864 | 4.591 |
| w27 | 25 | 0.029759 | 37.496 |
| w28 | 29 | 0.080157 | -0.804 |
| w29 | 27 | 0.025921 | -10.309 |
| w30 | 24 | -0.016043 | -16.045 |
| w31 | 31 | -0.015002 | -7.577 |
| w32 | 32 | 0.042169 | 0.495 |

