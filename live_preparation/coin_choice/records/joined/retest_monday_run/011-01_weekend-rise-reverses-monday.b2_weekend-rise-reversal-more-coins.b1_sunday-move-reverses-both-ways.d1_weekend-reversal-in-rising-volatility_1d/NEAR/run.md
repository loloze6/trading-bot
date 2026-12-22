# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.054193 | 6.865 |
| w23 | 7 | 0.007143 | 0.866 |
| w24 | 12 | 0.111222 | 37.42 |
| w25 | 11 | 0.241903 | 25.12 |
| w26 | 12 | 0.058245 | 0.165 |
| w27 | 7 | 0.053825 | 1.435 |
| w28 | 11 | 0.101708 | 4.507 |
| w29 | 7 | -0.022615 | -0.603 |
| w30 | 11 | -0.023979 | 5.987 |
| w31 | 10 | 0.019426 | -3.501 |
| w32 | 14 | -0.034187 | 0.376 |

