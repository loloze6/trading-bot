# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | 0.186502 | 14.561 |
| w14 | 6 | 0.138657 | 13.779 |
| w15 | 3 | 0.220209 | 7.001 |
| w16 | 3 | 0.214987 | 11.757 |
| w17 | 3 | 0.311678 | 5.869 |
| w18 | 7 | -0.032392 | -3.629 |
| w19 | 1 | 0.089177 | 2.672 |
| w20 | 6 | -0.063055 | -8.228 |
| w21 | 8 | 0.164038 | 11.039 |
| w22 | 7 | -0.069279 | -5.246 |
| w23 | 4 | -0.066444 | -1.709 |
| w24 | 5 | -0.059724 | -1.743 |
| w25 | 5 | 0.018197 | -0.066 |
| w26 | 2 | -0.038121 | -2.082 |
| w27 | 7 | -0.047128 | -1.367 |
| w28 | 4 | 0.114497 | 2.14 |
| w29 | 6 | 0.229704 | 15.558 |
| w30 | 3 | 0.019478 | 0.004 |
| w31 | 4 | 0.212406 | 5.682 |
| w32 | 7 | 0.062011 | 1.939 |

