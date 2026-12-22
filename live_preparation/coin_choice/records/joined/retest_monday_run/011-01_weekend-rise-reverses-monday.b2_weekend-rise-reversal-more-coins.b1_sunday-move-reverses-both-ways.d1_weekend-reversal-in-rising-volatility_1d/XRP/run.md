# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 10 | 0.036051 | 26.296 |
| w7 | 3 | 0.08676 | 6.084 |
| w8 | 5 | 0.065447 | -1.03 |
| w9 | 7 | -0.04892 | 0.266 |
| w10 | 6 | 0.035042 | 2.949 |
| w11 | 6 | 0.068889 | 30.209 |
| w12 | 12 | -0.051955 | -18.593 |
| w13 | 15 | 0.122051 | 13.42 |
| w14 | 6 | 0.066706 | 0.562 |
| w15 | 11 | 0.221416 | 23.857 |
| w16 | 12 | 0.117343 | 8.86 |
| w17 | 4 | 0.025631 | -0.737 |
| w18 | 6 | 0.059752 | 0.201 |
| w19 | 9 | -0.203449 | -11.846 |
| w20 | 4 | 0.071929 | 2.315 |
| w21 | 8 | 0.232355 | 42.143 |
| w22 | 8 | 0.031167 | 0.215 |
| w23 | 8 | 0.013493 | -1.372 |
| w24 | 10 | -0.273867 | -14.54 |
| w25 | 9 | 0.205228 | 5.654 |
| w26 | 16 | -0.02561 | 6.502 |
| w27 | 11 | -0.137303 | -3.769 |
| w28 | 6 | 0.173867 | 9.146 |
| w29 | 7 | -0.078995 | 0.67 |
| w30 | 10 | -0.307837 | -7.149 |
| w31 | 5 | -0.025821 | -4.937 |
| w32 | 11 | -0.018811 | 1.237 |

