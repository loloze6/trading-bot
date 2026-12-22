# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.078403 | 11.937 |
| w2 | 9 | -0.023302 | -3.224 |
| w3 | 0 | 0.055047 | 0.0 |
| w4 | 0 | -0.026691 | 0.0 |
| w5 | 3 | 0.095465 | 10.15 |
| w6 | 2 | 0.11143 | 11.652 |
| w7 | 11 | -0.120614 | -4.429 |
| w8 | 6 | 0.09127 | -5.844 |
| w9 | 5 | -0.128446 | -4.676 |
| w10 | 9 | 0.010372 | 2.963 |
| w11 | 4 | 0.081317 | -0.463 |
| w12 | 8 | 0.153336 | 24.675 |
| w13 | 6 | 0.17891 | 15.335 |
| w14 | 4 | 0.169707 | 8.255 |
| w15 | 3 | -0.05911 | -1.194 |
| w16 | 7 | 0.168809 | 30.017 |
| w17 | 5 | 0.124596 | -1.385 |
| w18 | 4 | -0.098861 | -1.886 |
| w19 | 8 | 0.261679 | 39.444 |
| w20 | 6 | -0.290171 | -34.771 |
| w21 | 9 | 0.047004 | 8.374 |
| w22 | 4 | -0.020738 | 21.952 |
| w23 | 7 | -0.024136 | 4.978 |
| w24 | 0 | -0.132561 | 0.0 |
| w25 | 7 | -0.005943 | -4.285 |
| w26 | 7 | -0.113617 | -5.305 |
| w27 | 8 | -0.03388 | 10.403 |
| w28 | 10 | -0.029519 | 10.714 |
| w29 | 4 | 0.04508 | 7.621 |
| w30 | 4 | -0.156956 | -3.454 |
| w31 | 10 | 0.121745 | -4.308 |
| w32 | 7 | -0.048417 | -30.176 |

