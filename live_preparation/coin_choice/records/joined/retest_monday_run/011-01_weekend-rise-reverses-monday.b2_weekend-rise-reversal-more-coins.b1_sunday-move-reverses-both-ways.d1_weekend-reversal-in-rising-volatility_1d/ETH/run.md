# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | -0.190278 | -20.078 |
| w2 | 9 | 0.05899 | -4.675 |
| w3 | 14 | -0.102109 | -4.249 |
| w4 | 13 | -0.154267 | -28.451 |
| w5 | 12 | -0.139355 | -27.23 |
| w6 | 17 | 0.150111 | 39.225 |
| w7 | 10 | 0.059481 | 2.971 |
| w8 | 7 | 0.053105 | 1.566 |
| w9 | 10 | -0.054569 | 2.319 |
| w10 | 10 | 0.19394 | 5.301 |
| w11 | 9 | 0.019807 | -5.064 |
| w12 | 10 | 0.201563 | 16.343 |
| w13 | 16 | 0.09521 | 11.923 |
| w14 | 7 | 0.060603 | 1.806 |
| w15 | 14 | -0.074501 | -0.191 |
| w16 | 8 | 0.021778 | -4.859 |
| w17 | 6 | 0.217053 | 11.599 |
| w18 | 11 | 0.003755 | -8.693 |
| w19 | 7 | 0.009401 | 4.018 |
| w20 | 11 | -0.18229 | -19.316 |
| w21 | 7 | -0.021459 | -10.001 |
| w22 | 8 | 0.149849 | 11.434 |
| w23 | 7 | 0.058135 | -2.126 |
| w24 | 13 | -0.053191 | 1.313 |
| w25 | 11 | 0.02611 | 29.827 |
| w26 | 11 | -0.171224 | -11.486 |
| w27 | 8 | -0.01657 | -0.314 |
| w28 | 15 | 0.12711 | 4.435 |
| w29 | 6 | 0.00474 | 3.963 |
| w30 | 10 | -0.040125 | 10.74 |
| w31 | 6 | 0.134913 | 9.945 |
| w32 | 10 | -0.033934 | -1.288 |

