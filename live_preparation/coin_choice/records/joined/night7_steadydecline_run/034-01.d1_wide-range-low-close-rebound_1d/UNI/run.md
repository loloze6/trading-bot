# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | 0.122192 | 0.0 |
| w20 | 78 | 0.130313 | 17.025 |
| w21 | 21 | 0.18989 | 15.224 |
| w22 | 0 | None | 0.0 |
| w23 | 26 | 0.01973 | -1.848 |
| w24 | 45 | 0.0697 | 30.265 |
| w25 | 70 | -0.063033 | -10.698 |
| w26 | 79 | 0.068784 | 7.682 |
| w27 | 54 | 0.091207 | 36.729 |
| w28 | 35 | 0.103662 | 0.179 |
| w29 | 44 | -0.134018 | -10.738 |
| w30 | 42 | -0.071466 | -11.438 |
| w31 | 19 | 0.010328 | -2.678 |
| w32 | 12 | 0.113909 | 13.922 |

