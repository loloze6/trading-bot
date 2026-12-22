# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.003958 | -1.635 |
| w18 | 6 | -0.004215 | -1.222 |
| w19 | 4 | 0.083686 | 2.845 |
| w20 | 6 | 0.070622 | 2.63 |
| w21 | 7 | 0.148736 | 7.284 |
| w22 | 9 | -0.014623 | 3.379 |
| w23 | 5 | -0.073585 | -5.736 |
| w24 | 9 | -0.056965 | -1.888 |
| w25 | 6 | 0.22293 | 18.367 |
| w26 | 6 | 0.063053 | 2.382 |
| w27 | 8 | 0.035533 | 4.256 |
| w28 | 7 | 0.00619 | -1.802 |
| w29 | 6 | 0.186249 | 12.237 |
| w30 | 4 | -0.033775 | -3.501 |
| w31 | 6 | -0.123806 | -10.695 |
| w32 | 4 | -0.106043 | -10.49 |

