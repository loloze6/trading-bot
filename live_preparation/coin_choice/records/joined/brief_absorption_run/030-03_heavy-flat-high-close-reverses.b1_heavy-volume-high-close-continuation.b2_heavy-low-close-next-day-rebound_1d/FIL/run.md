# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 9 | 0.258894 | 12.622 |
| w18 | 15 | -0.03304 | -8.25 |
| w19 | 14 | 0.017283 | -5.505 |
| w20 | 10 | -0.136517 | -16.218 |
| w21 | 14 | 0.070505 | -1.286 |
| w22 | 12 | 0.187552 | 22.409 |
| w23 | 12 | -0.10155 | -11.129 |
| w24 | 14 | -0.069546 | -3.457 |
| w25 | 12 | 0.060626 | 3.789 |
| w26 | 12 | 0.08499 | 3.295 |
| w27 | 18 | 0.076586 | 10.567 |
| w28 | 4 | -0.039355 | -4.506 |
| w29 | 16 | 0.054202 | 0.846 |
| w30 | 17 | -0.052188 | -1.111 |
| w31 | 10 | -0.020119 | -4.443 |
| w32 | 12 | -0.193379 | -15.585 |

