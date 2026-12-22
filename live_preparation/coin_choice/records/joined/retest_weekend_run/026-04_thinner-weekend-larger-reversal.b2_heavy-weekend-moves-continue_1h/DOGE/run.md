# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.000755 | 3.123 |
| w15 | 6 | -0.003641 | 24.872 |
| w16 | 6 | 0.010175 | 14.291 |
| w17 | 7 | -0.017829 | 1.074 |
| w18 | 7 | 0.03298 | -5.316 |
| w19 | 4 | -0.005438 | 0.259 |
| w20 | 7 | 0.02245 | 14.124 |
| w21 | 8 | 0.065019 | 19.012 |
| w22 | 10 | 0.016402 | 19.215 |
| w23 | 10 | -0.000821 | -1.612 |
| w24 | 6 | 0.005681 | -6.627 |
| w25 | 8 | -0.019726 | -6.86 |
| w26 | 7 | 0.045864 | -6.541 |
| w27 | 4 | 0.061247 | 27.543 |
| w28 | 5 | 0.060341 | -12.544 |
| w29 | 12 | 0.011807 | -3.536 |
| w30 | 4 | -0.005395 | -0.607 |
| w31 | 10 | -0.015901 | -3.308 |
| w32 | 2 | -0.017276 | -4.612 |

