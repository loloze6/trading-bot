# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 16 | 0.114175 | 18.016 |
| w2 | 11 | 0.074475 | 3.777 |
| w3 | 14 | 0.196041 | 13.219 |
| w4 | 13 | -0.094094 | 2.268 |
| w5 | 13 | 0.249101 | 26.94 |
| w6 | 10 | 0.065733 | 6.62 |
| w7 | 12 | 0.069074 | 5.469 |
| w8 | 8 | 0.1398 | 7.105 |
| w9 | 18 | 0.049876 | -1.684 |
| w10 | 6 | -0.000737 | -0.574 |
| w11 | 11 | 0.076376 | 8.899 |
| w12 | 12 | 0.02258 | -0.41 |
| w13 | 7 | 0.172338 | 11.077 |
| w14 | 5 | 0.036956 | 3.889 |
| w15 | 11 | 0.00092 | 1.246 |
| w16 | 9 | -0.044837 | -0.024 |
| w17 | 2 | 0.361769 | 15.549 |
| w18 | 7 | 0.223391 | 17.574 |
| w19 | 5 | -0.022156 | -2.287 |
| w20 | 10 | -0.020108 | -5.516 |
| w21 | 10 | 0.16299 | 8.14 |
| w22 | 9 | 0.080673 | 10.975 |
| w23 | 6 | 0.105028 | 4.713 |
| w24 | 6 | -0.088848 | -4.395 |
| w25 | 9 | 0.136471 | 12.843 |
| w26 | 5 | 0.052729 | 1.751 |
| w27 | 9 | 0.069989 | 4.907 |
| w28 | 6 | -0.020406 | -0.317 |
| w29 | 10 | 0.171029 | 15.28 |
| w30 | 6 | 0.167988 | 8.991 |
| w31 | 8 | 0.126776 | 6.154 |
| w32 | 4 | -0.022395 | -2.917 |

