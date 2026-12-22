# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 4 | 0.116639 | 111.152 |
| w15 | 3 | -0.050514 | -3.981 |
| w16 | 4 | -0.012451 | 0.351 |
| w17 | 6 | 0.023156 | 2.862 |
| w18 | 8 | -0.097331 | -3.768 |
| w19 | 15 | 0.187865 | 23.97 |
| w20 | 6 | -0.253305 | -23.884 |
| w21 | 10 | -0.045063 | 1.633 |
| w22 | 5 | -0.002259 | -0.862 |
| w23 | 5 | -0.00184 | -3.926 |
| w24 | 10 | -0.038569 | -0.081 |
| w25 | 9 | -0.016098 | -8.592 |
| w26 | 11 | 0.040807 | 4.75 |
| w27 | 7 | 0.037297 | 6.886 |
| w28 | 17 | -0.011032 | -4.752 |
| w29 | 8 | 0.030984 | 10.154 |
| w30 | 5 | -0.157107 | -6.308 |
| w31 | 10 | 0.023696 | 3.131 |
| w32 | 12 | 0.029553 | -24.057 |

