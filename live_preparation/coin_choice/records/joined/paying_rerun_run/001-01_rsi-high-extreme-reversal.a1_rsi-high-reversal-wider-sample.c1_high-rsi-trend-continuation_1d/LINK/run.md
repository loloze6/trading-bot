# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 59 | 0.036537 | 102.379 |
| w15 | 37 | -0.04818 | -12.361 |
| w16 | 59 | -0.127236 | 9.966 |
| w17 | 30 | 0.020469 | 3.78 |
| w18 | 32 | -0.034942 | -10.191 |
| w19 | 24 | 0.045925 | 0.162 |
| w20 | 20 | 0.005706 | -4.615 |
| w21 | 35 | -0.106493 | -16.934 |
| w22 | 54 | -0.1829 | -21.208 |
| w23 | 24 | -0.056898 | -9.489 |
| w24 | 45 | 0.031882 | 64.25 |
| w25 | 32 | 0.026881 | -0.157 |
| w26 | 22 | 0.010899 | -2.182 |
| w27 | 41 | 0.032208 | 36.339 |
| w28 | 19 | -0.036661 | -4.209 |
| w29 | 42 | -0.010929 | 20.225 |
| w30 | 15 | -0.121064 | -5.307 |
| w31 | 26 | -0.122966 | -17.89 |
| w32 | 24 | 0.123688 | 44.766 |

