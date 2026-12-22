# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.066652 | 7.212 |
| w18 | 16 | -0.082118 | -15.423 |
| w19 | 17 | 0.12137 | 11.243 |
| w20 | 15 | 0.027525 | 0.715 |
| w21 | 16 | -0.007763 | -1.729 |
| w22 | 17 | 0.109098 | 10.002 |
| w23 | 17 | 0.00618 | -1.096 |
| w24 | 16 | -0.063959 | -12.897 |
| w25 | 16 | 0.092632 | 8.771 |
| w26 | 15 | -0.037019 | -4.359 |
| w27 | 15 | 0.038681 | 5.232 |
| w28 | 15 | -0.077584 | -7.775 |
| w29 | 16 | 0.100801 | 9.891 |
| w30 | 13 | -0.05595 | -6.7 |
| w31 | 14 | 0.042423 | 3.94 |
| w32 | 16 | 0.006476 | -0.563 |

