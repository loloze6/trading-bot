# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.269826 | 19.212 |
| w18 | 8 | -0.060443 | -7.987 |
| w19 | 7 | 0.03497 | -0.663 |
| w20 | 11 | 0.144346 | 19.478 |
| w21 | 10 | 0.011596 | -2.767 |
| w22 | 14 | -0.079111 | -10.348 |
| w23 | 13 | 0.030954 | 1.691 |
| w24 | 15 | -0.109519 | -8.94 |
| w25 | 10 | -0.113614 | -7.181 |
| w26 | 8 | 0.063979 | 3.882 |
| w27 | 8 | -0.116219 | -6.539 |
| w28 | 5 | 0.150185 | 7.459 |
| w29 | 13 | -0.006451 | 2.002 |
| w30 | 12 | -0.019539 | -2.289 |
| w31 | 8 | 0.063912 | 1.772 |
| w32 | 14 | -0.049709 | -2.156 |

