# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 31 | 0.070971 | 9.889 |
| w25 | 56 | 0.022428 | -7.045 |
| w26 | 88 | -0.022655 | -19.008 |
| w27 | 46 | -0.009179 | 6.646 |
| w28 | 63 | -0.046869 | -16.054 |
| w29 | 15 | -0.116502 | -10.829 |
| w30 | 31 | 0.104446 | 4.939 |
| w31 | 26 | -0.171132 | -23.74 |
| w32 | 20 | -0.057399 | -6.192 |

