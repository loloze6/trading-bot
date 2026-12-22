# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 54 | -0.141581 | 2.62 |
| w23 | 9 | 0.022158 | 0.798 |
| w24 | 38 | 0.169846 | 43.581 |
| w25 | 56 | -0.01245 | -11.868 |
| w26 | 59 | -0.047967 | -17.273 |
| w27 | 37 | 0.07691 | 13.221 |
| w28 | 60 | -0.045863 | -20.682 |
| w29 | 16 | -0.083606 | -8.763 |
| w30 | 49 | 0.035276 | -12.736 |
| w31 | 11 | -0.143874 | -14.007 |
| w32 | 30 | -0.158132 | -14.202 |

