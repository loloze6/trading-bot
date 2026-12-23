# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 77 | 0.144699 | 60.929 |
| w17 | 54 | 0.044752 | 8.216 |
| w18 | 28 | 0.018525 | -2.466 |
| w19 | 1 | 0.181032 | 0.877 |
| w20 | 47 | -0.021521 | -9.963 |
| w21 | 23 | -0.013764 | -5.786 |
| w22 | 0 | None | 0.0 |
| w23 | 46 | 0.005554 | -0.508 |
| w24 | 54 | 0.078298 | 48.944 |
| w25 | 66 | 0.098584 | 5.671 |
| w26 | 35 | -0.021062 | -10.454 |
| w27 | 44 | -0.005536 | 23.027 |
| w28 | 94 | 0.066712 | -2.85 |
| w29 | 19 | 0.029425 | 5.936 |
| w30 | 30 | 0.058806 | -2.129 |
| w31 | 23 | 0.026651 | -0.425 |
| w32 | 10 | -0.027524 | -1.91 |

