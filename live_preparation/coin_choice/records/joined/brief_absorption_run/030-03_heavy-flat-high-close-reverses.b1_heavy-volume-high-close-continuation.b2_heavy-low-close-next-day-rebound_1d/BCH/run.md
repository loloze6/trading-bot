# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | -0.002695 | -0.858 |
| w8 | 4 | 0.155862 | 6.254 |
| w9 | 20 | -0.002788 | -12.763 |
| w10 | 11 | 0.040557 | 3.67 |
| w11 | 11 | 0.074005 | 3.675 |
| w12 | 10 | 0.155971 | 9.537 |
| w13 | 11 | 0.055696 | 2.593 |
| w14 | 8 | 0.209148 | 17.293 |
| w15 | 14 | 0.027194 | -1.138 |
| w16 | 11 | -0.133687 | -7.718 |
| w17 | 4 | 0.144117 | 4.977 |
| w18 | 10 | 0.057273 | 1.057 |
| w19 | 10 | -0.086418 | -10.242 |
| w20 | 14 | 0.036785 | -2.571 |
| w21 | 15 | 0.123019 | 7.175 |
| w22 | 13 | -0.084915 | -8.889 |
| w23 | 20 | 0.319817 | 48.397 |
| w24 | 13 | -0.04541 | -4.396 |
| w25 | 13 | 0.013453 | 5.956 |
| w26 | 11 | 0.092409 | 4.71 |
| w27 | 14 | 0.029016 | 0.838 |
| w28 | 18 | -0.054198 | -8.714 |
| w29 | 12 | -0.08107 | -6.562 |
| w30 | 12 | 0.082049 | 3.266 |
| w31 | 7 | 0.319541 | 19.882 |
| w32 | 16 | 0.058918 | -1.112 |

