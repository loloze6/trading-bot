# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.010943 | 21.735 |
| w16 | 8 | 0.054475 | -8.366 |
| w17 | 2 | 0.011326 | -1.5 |
| w18 | 4 | 0.032879 | -3.097 |
| w19 | 1 | 0.030369 | 1.691 |
| w20 | 10 | 0.022869 | 22.327 |
| w21 | 6 | -0.001798 | -0.051 |
| w22 | 5 | 0.127131 | 4.082 |
| w23 | 8 | -0.019419 | 7.072 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.017476 | -6.318 |
| w26 | 2 | 0.014984 | 7.179 |
| w27 | 4 | 0.001423 | -1.488 |
| w28 | 5 | 0.027766 | -16.819 |
| w29 | 4 | 0.02081 | 2.163 |
| w30 | 3 | 0.003159 | 0.636 |
| w31 | 14 | -0.018475 | -11.089 |
| w32 | 1 | -0.005077 | -0.058 |

