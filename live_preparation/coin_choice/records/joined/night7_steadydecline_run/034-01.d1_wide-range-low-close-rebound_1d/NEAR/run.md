# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 45 | 0.202246 | 73.887 |
| w25 | 81 | 0.202207 | 65.853 |
| w26 | 75 | 0.071357 | -3.66 |
| w27 | 33 | 0.007499 | 4.29 |
| w28 | 64 | 0.076483 | -7.3 |
| w29 | 21 | -0.068514 | -8.804 |
| w30 | 41 | -0.084965 | -16.145 |
| w31 | 38 | -0.022478 | -6.234 |
| w32 | 35 | -0.164893 | -17.448 |

