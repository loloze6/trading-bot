# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | -0.042016 | -7.91 |
| w24 | 42 | 0.177824 | 55.449 |
| w25 | 83 | -0.001962 | -8.022 |
| w26 | 66 | -0.010415 | -12.051 |
| w27 | 43 | -0.003818 | 10.557 |
| w28 | 87 | 0.049477 | -10.322 |
| w29 | 15 | -0.084323 | -8.468 |
| w30 | 33 | 0.039653 | -1.123 |
| w31 | 21 | -0.013796 | -5.237 |
| w32 | 10 | 0.202333 | 12.988 |

