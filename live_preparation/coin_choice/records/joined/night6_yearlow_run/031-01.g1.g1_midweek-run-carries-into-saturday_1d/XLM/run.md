# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.04664 | 2.94 |
| w9 | 16 | 0.119163 | 14.387 |
| w10 | 16 | 0.00541 | -2.303 |
| w11 | 16 | -0.149057 | -23.211 |
| w12 | 15 | -0.052869 | -7.68 |
| w13 | 16 | 0.015179 | -5.442 |
| w14 | 16 | 0.114303 | 9.753 |
| w15 | 11 | -0.00287 | -2.0 |
| w16 | 15 | 0.02549 | -2.68 |
| w17 | 14 | 0.117583 | 11.59 |
| w18 | 16 | 0.039448 | -0.547 |
| w19 | 17 | 0.072309 | 3.794 |
| w20 | 16 | -0.039098 | -5.547 |
| w21 | 13 | -0.081794 | -12.596 |
| w22 | 14 | -0.043663 | -9.58 |
| w23 | 14 | -0.094986 | -20.682 |
| w24 | 16 | 0.025851 | -4.23 |
| w25 | 15 | 0.096024 | 5.853 |
| w26 | 16 | 0.018067 | -6.635 |
| w27 | 15 | 0.328303 | 62.886 |
| w28 | 13 | -0.062535 | -5.612 |
| w29 | 17 | 0.195039 | 20.888 |
| w30 | 16 | -0.077391 | -12.199 |
| w31 | 15 | 0.056063 | 1.12 |
| w32 | 15 | -0.093023 | -15.146 |

