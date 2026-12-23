# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 5 | -0.036178 | -2.167 |
| w8 | 3 | 0.14751 | 4.197 |
| w9 | 13 | -0.099839 | -15.736 |
| w10 | 7 | 0.06705 | 4.129 |
| w11 | 9 | 0.072554 | 2.59 |
| w12 | 7 | 0.170922 | 7.39 |
| w13 | 6 | 0.139885 | 7.059 |
| w14 | 7 | 0.215413 | 10.658 |
| w15 | 10 | 0.071794 | 3.778 |
| w16 | 5 | -0.029742 | 0.542 |
| w17 | 2 | 0.109816 | 1.598 |
| w18 | 5 | 0.091253 | 4.136 |
| w19 | 6 | -0.1539 | -8.001 |
| w20 | 14 | 0.06825 | 2.005 |
| w21 | 13 | 0.200956 | 14.09 |
| w22 | 8 | -0.085624 | -5.73 |
| w23 | 14 | 0.367184 | 35.769 |
| w24 | 5 | -0.048654 | -2.726 |
| w25 | 9 | 0.040381 | 7.672 |
| w26 | 6 | 0.039612 | 0.458 |
| w27 | 9 | 0.050075 | 2.608 |
| w28 | 13 | -0.056279 | -6.223 |
| w29 | 6 | -0.080342 | -5.071 |
| w30 | 6 | 0.096078 | 3.522 |
| w31 | 5 | 0.388922 | 18.201 |
| w32 | 11 | 0.032434 | -1.782 |

