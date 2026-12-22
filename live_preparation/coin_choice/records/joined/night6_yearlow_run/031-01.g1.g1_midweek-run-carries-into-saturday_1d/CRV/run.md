# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | -0.052357 | -4.76 |
| w17 | 15 | 0.001107 | -2.54 |
| w18 | 14 | 0.044082 | 6.477 |
| w19 | 14 | 0.168405 | 12.05 |
| w20 | 17 | -0.01054 | -3.984 |
| w21 | 12 | 0.063191 | 3.746 |
| w22 | 15 | 0.032498 | 0.158 |
| w23 | 14 | -0.01102 | -2.083 |
| w24 | 14 | -0.055458 | -9.461 |
| w25 | 14 | 0.07157 | 1.891 |
| w26 | 17 | -0.192001 | -24.424 |
| w27 | 13 | -0.068733 | -9.826 |
| w28 | 15 | -0.127859 | -12.601 |
| w29 | 15 | -0.011148 | -5.132 |
| w30 | 14 | 0.010359 | -0.88 |
| w31 | 15 | 0.064267 | 2.765 |
| w32 | 17 | 0.000437 | -4.317 |

