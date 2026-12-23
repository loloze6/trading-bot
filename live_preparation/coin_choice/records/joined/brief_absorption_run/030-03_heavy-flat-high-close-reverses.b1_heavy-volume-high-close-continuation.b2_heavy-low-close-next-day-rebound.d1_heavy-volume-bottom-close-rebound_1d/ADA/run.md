# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | 0.020264 | 0.83 |
| w11 | 7 | 0.022598 | -0.272 |
| w12 | 6 | 0.197132 | 5.758 |
| w13 | 9 | 0.206776 | 16.184 |
| w14 | 8 | 0.224971 | 12.238 |
| w15 | 4 | -0.015692 | -0.728 |
| w16 | 4 | 0.025785 | 0.759 |
| w17 | 6 | 0.129979 | 3.757 |
| w18 | 3 | 0.043536 | 1.082 |
| w19 | 3 | 0.082584 | 3.412 |
| w20 | 8 | 0.001526 | -3.314 |
| w21 | 7 | 0.237902 | 11.096 |
| w22 | 5 | -0.05073 | -1.849 |
| w23 | 8 | -0.064388 | -6.184 |
| w24 | 7 | -0.118096 | -9.197 |
| w25 | 4 | 0.075147 | 2.77 |
| w26 | 5 | 0.025985 | -0.45 |
| w27 | 7 | -0.071718 | -2.474 |
| w28 | 4 | 0.081808 | 2.706 |
| w29 | 6 | 0.037356 | 1.154 |
| w30 | 12 | -0.012797 | -3.884 |
| w31 | 4 | 0.317101 | 11.42 |
| w32 | 7 | -0.330359 | -26.764 |

