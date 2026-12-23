# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | -0.147939 | -3.552 |
| w15 | 14 | 0.236842 | 16.51 |
| w16 | 9 | -0.038258 | 0.376 |
| w17 | 9 | 0.082292 | 4.227 |
| w18 | 5 | 0.179238 | 4.162 |
| w19 | 8 | 0.029661 | 1.328 |
| w20 | 5 | -0.04778 | -4.48 |
| w21 | 13 | -0.003335 | 3.876 |
| w22 | 3 | -0.013185 | -0.233 |
| w23 | 12 | 0.205646 | 9.955 |
| w24 | 13 | 0.052316 | 6.213 |
| w25 | 9 | 0.052379 | 3.61 |
| w26 | 0 | 0.037998 | 0.0 |
| w27 | 4 | 0.058628 | 1.475 |
| w28 | 6 | -0.037905 | -2.983 |
| w29 | 9 | 0.072596 | 3.34 |
| w30 | 5 | 0.224411 | 5.941 |
| w31 | 6 | 0.252342 | 7.08 |
| w32 | 4 | 0.078425 | 0.071 |

