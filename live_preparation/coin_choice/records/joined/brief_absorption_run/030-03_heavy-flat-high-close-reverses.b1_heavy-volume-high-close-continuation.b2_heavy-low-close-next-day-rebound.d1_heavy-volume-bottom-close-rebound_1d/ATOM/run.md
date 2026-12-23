# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 8 | 0.092493 | 8.496 |
| w13 | 9 | 0.159834 | 6.193 |
| w14 | 12 | 0.168572 | 22.132 |
| w15 | 6 | 0.008771 | -1.108 |
| w16 | 6 | -0.054819 | -1.885 |
| w17 | 7 | 0.221698 | 7.946 |
| w18 | 8 | 0.09271 | 4.629 |
| w19 | 11 | 0.00094 | -1.957 |
| w20 | 9 | -0.088804 | -8.583 |
| w21 | 3 | 0.221965 | 4.745 |
| w22 | 6 | 0.091036 | 6.947 |
| w23 | 5 | 0.070436 | 0.651 |
| w24 | 8 | -0.040955 | -3.973 |
| w25 | 6 | 0.021832 | -0.349 |
| w26 | 7 | -0.117673 | -10.429 |
| w27 | 9 | 0.078096 | 5.292 |
| w28 | 9 | 0.11856 | 6.887 |
| w29 | 7 | 0.074943 | 3.797 |
| w30 | 6 | 0.119961 | 4.381 |
| w31 | 6 | 0.153526 | 5.888 |
| w32 | 5 | 0.011699 | -0.464 |

