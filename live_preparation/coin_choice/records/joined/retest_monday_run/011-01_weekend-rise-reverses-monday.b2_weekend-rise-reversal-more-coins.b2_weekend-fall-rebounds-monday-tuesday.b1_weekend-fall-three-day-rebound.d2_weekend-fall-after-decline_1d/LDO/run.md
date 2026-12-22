# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | 0.164091 | 17.695 |
| w22 | 6 | 0.018242 | 15.753 |
| w23 | 11 | -0.024862 | 10.559 |
| w24 | 9 | 0.009868 | 3.186 |
| w25 | 7 | 0.026257 | 6.242 |
| w26 | 12 | 0.123124 | 12.016 |
| w27 | 9 | 0.110241 | 43.109 |
| w28 | 14 | 0.109075 | 42.189 |
| w29 | 5 | 0.170704 | 11.929 |
| w30 | 12 | -0.14262 | -0.336 |
| w31 | 13 | 0.082093 | 1.734 |
| w32 | 12 | 0.117725 | -4.508 |

