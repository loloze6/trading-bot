# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 10 | -0.037587 | -1.043 |
| w17 | 12 | 0.118718 | 11.473 |
| w18 | 6 | 0.060742 | 2.945 |
| w19 | 6 | -0.031597 | -4.176 |
| w20 | 9 | 0.093215 | 4.351 |
| w21 | 13 | 0.081216 | -0.762 |
| w22 | 7 | -0.074036 | -6.224 |
| w23 | 7 | 0.031576 | -2.711 |
| w24 | 7 | -0.044071 | -5.383 |
| w25 | 7 | 0.062666 | 6.188 |
| w26 | 11 | 0.003476 | -4.325 |
| w27 | 8 | -0.116205 | -12.573 |
| w28 | 9 | 0.048473 | -0.704 |
| w29 | 9 | 0.143155 | 10.209 |
| w30 | 14 | 0.174905 | 10.584 |
| w31 | 11 | 0.062858 | 1.887 |
| w32 | 13 | 0.122738 | 4.134 |

