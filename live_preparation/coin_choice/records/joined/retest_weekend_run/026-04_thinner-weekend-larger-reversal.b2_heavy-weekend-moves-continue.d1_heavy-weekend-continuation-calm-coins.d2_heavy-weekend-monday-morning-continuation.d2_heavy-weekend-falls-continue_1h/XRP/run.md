# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | -0.007685 | -1.281 |
| w7 | 4 | -0.027175 | -0.268 |
| w8 | 6 | 0.017667 | -1.067 |
| w9 | 2 | -0.017885 | -0.079 |
| w10 | 2 | -0.022228 | -0.869 |
| w11 | 2 | 0.005683 | 0.43 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.019921 | -2.008 |
| w14 | 4 | -0.014791 | 0.049 |
| w15 | 2 | -0.002541 | -0.311 |
| w16 | 0 | 0.025372 | 0.0 |
| w17 | 1 | 0.009361 | 1.821 |
| w18 | 4 | 0.022278 | 3.641 |
| w19 | 0 | 0.023923 | 0.0 |
| w20 | 6 | -0.022835 | 10.32 |
| w21 | 2 | -0.002745 | 0.988 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.005601 | 0.114 |
| w24 | 3 | 0.024975 | -0.237 |
| w25 | 2 | 0.021567 | -1.059 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.019886 | 0.0 |
| w28 | 1 | 0.114327 | 5.179 |
| w29 | 2 | 0.002729 | 0.748 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.024049 | -2.559 |
| w32 | 0 | None | 0.0 |

