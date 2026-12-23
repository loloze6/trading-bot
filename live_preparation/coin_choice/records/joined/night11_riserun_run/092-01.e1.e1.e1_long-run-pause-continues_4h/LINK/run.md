# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 30 | -0.021797 | 30.849 |
| w14 | 18 | -0.006719 | 6.296 |
| w15 | 10 | -0.00613 | 7.632 |
| w16 | 17 | 0.051874 | 29.448 |
| w17 | 12 | 0.01933 | 5.419 |
| w18 | 16 | -0.003856 | -0.739 |
| w19 | 17 | 0.046023 | -1.299 |
| w20 | 14 | 0.03932 | 2.843 |
| w21 | 9 | -0.075655 | -0.823 |
| w22 | 19 | 0.038769 | 19.428 |
| w23 | 18 | -0.0194 | -6.893 |
| w24 | 19 | 0.017506 | 40.9 |
| w25 | 13 | -0.025491 | -4.467 |
| w26 | 9 | -0.011006 | -8.754 |
| w27 | 23 | 0.058365 | 16.776 |
| w28 | 18 | 0.027144 | 14.987 |
| w29 | 22 | 0.064369 | 14.369 |
| w30 | 11 | -0.003421 | -7.094 |
| w31 | 18 | -0.027945 | 5.046 |
| w32 | 10 | 0.026194 | 27.06 |

