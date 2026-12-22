# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 8 | 0.039582 | 97.59 |
| w7 | 8 | -0.013722 | -0.679 |
| w8 | 13 | 0.055301 | -6.083 |
| w9 | 5 | 0.065282 | 2.402 |
| w10 | 10 | 0.022373 | 9.771 |
| w11 | 11 | 0.101447 | 59.959 |
| w12 | 10 | 0.055406 | 5.986 |
| w13 | 8 | 0.164837 | 15.114 |
| w14 | 8 | 0.122766 | 7.872 |
| w15 | 5 | -0.138456 | -36.71 |
| w16 | 5 | -0.039441 | 4.062 |
| w17 | 2 | 0.297911 | 9.354 |
| w18 | 4 | -0.129756 | 1.745 |
| w19 | 9 | 0.071713 | 3.814 |
| w20 | 7 | -0.185592 | -29.445 |
| w21 | 10 | 0.108488 | -17.684 |
| w22 | 9 | -0.017412 | 14.392 |
| w23 | 9 | -0.029479 | -3.313 |
| w24 | 7 | 0.051423 | 4.122 |
| w25 | 10 | 0.100048 | -0.829 |
| w26 | 15 | 0.017164 | 27.096 |
| w27 | 8 | 0.018688 | 24.118 |
| w28 | 10 | -0.056533 | 8.769 |
| w29 | 6 | 0.06158 | 13.337 |
| w30 | 6 | -0.192379 | -6.843 |
| w31 | 11 | 0.122309 | 5.964 |
| w32 | 11 | -0.055815 | -20.879 |

