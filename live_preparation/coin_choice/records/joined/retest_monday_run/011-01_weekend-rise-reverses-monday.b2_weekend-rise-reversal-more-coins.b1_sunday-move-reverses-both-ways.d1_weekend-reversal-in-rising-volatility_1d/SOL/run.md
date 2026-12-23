# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | 0.080109 | 11.232 |
| w20 | 4 | 0.087806 | 0.86 |
| w21 | 8 | 0.003318 | -22.169 |
| w22 | 7 | 0.150833 | 4.316 |
| w23 | 8 | 0.054029 | 5.245 |
| w24 | 12 | 0.072348 | 0.701 |
| w25 | 9 | 0.110197 | 20.428 |
| w26 | 13 | 0.11527 | 7.77 |
| w27 | 5 | -0.127369 | -3.598 |
| w28 | 10 | 0.131644 | 5.719 |
| w29 | 12 | 0.163062 | 12.881 |
| w30 | 5 | -0.154711 | -3.831 |
| w31 | 7 | 0.107757 | 2.638 |
| w32 | 10 | -0.100708 | -3.093 |

