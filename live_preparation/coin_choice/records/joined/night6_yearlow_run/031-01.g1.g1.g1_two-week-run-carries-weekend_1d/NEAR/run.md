# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 20 | 0.082087 | 13.032 |
| w23 | 27 | 0.013398 | 2.778 |
| w24 | 26 | 0.060504 | 25.423 |
| w25 | 22 | 0.088321 | 18.286 |
| w26 | 27 | 0.016009 | 8.151 |
| w27 | 25 | 0.080792 | 13.737 |
| w28 | 22 | -0.059942 | 4.546 |
| w29 | 25 | 0.043227 | 3.301 |
| w30 | 27 | 0.033261 | -4.161 |
| w31 | 20 | 0.027715 | 6.663 |
| w32 | 28 | -0.012457 | 2.405 |

