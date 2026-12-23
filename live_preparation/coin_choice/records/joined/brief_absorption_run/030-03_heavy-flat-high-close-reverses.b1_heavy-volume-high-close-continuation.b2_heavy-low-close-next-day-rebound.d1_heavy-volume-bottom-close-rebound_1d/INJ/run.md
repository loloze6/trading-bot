# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | -0.177472 | -11.622 |
| w20 | 16 | -0.245798 | -12.023 |
| w21 | 14 | -0.044036 | -3.65 |
| w22 | 13 | -0.069271 | -0.808 |
| w23 | 6 | 0.051504 | 0.737 |
| w24 | 8 | 0.108293 | 15.46 |
| w25 | 3 | 0.005277 | 0.118 |
| w26 | 6 | -0.03887 | -3.472 |
| w27 | 5 | -0.045365 | -1.865 |
| w28 | 5 | -0.008988 | -2.273 |
| w29 | 4 | -0.134797 | -4.084 |
| w30 | 7 | 0.098616 | 2.134 |
| w31 | 9 | 0.110572 | 3.806 |
| w32 | 5 | -0.021647 | -2.047 |

