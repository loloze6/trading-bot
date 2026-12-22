# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.047478 | 20.237 |
| w16 | 13 | -0.147163 | 0.478 |
| w17 | 5 | 0.280078 | 7.792 |
| w18 | 12 | 0.032277 | 9.884 |
| w19 | 10 | -0.093122 | -3.072 |
| w20 | 5 | 0.259144 | 4.704 |
| w21 | 9 | 0.066127 | 2.733 |
| w22 | 17 | 0.066178 | -1.063 |
| w23 | 10 | -0.074826 | -2.836 |
| w24 | 8 | 0.104335 | 1.92 |
| w25 | 8 | -0.020999 | -1.831 |
| w26 | 9 | 0.103447 | 21.42 |
| w27 | 14 | -0.08257 | -58.686 |
| w28 | 3 | 0.023927 | 0.104 |
| w29 | 12 | 0.106312 | 6.21 |
| w30 | 7 | -0.000272 | -3.558 |
| w31 | 6 | 0.123414 | -1.414 |
| w32 | 8 | 0.059721 | 12.13 |

