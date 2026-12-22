# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 7 | 0.006921 | -0.101 |
| w8 | 5 | 0.042561 | -0.478 |
| w9 | 4 | 0.026775 | -0.401 |
| w10 | 7 | 0.131185 | 11.337 |
| w11 | 5 | 0.028142 | 1.099 |
| w12 | 7 | -0.020294 | -3.205 |
| w13 | 11 | -0.102671 | -12.083 |
| w14 | 8 | 0.166181 | 12.542 |
| w15 | 6 | 0.093977 | 9.285 |
| w16 | 9 | 0.039995 | 2.202 |
| w17 | 7 | 0.041592 | 5.5 |
| w18 | 7 | 0.031256 | -0.394 |
| w19 | 7 | 0.162814 | 6.327 |
| w20 | 3 | -0.018056 | -1.608 |
| w21 | 9 | -0.028487 | -3.791 |
| w22 | 8 | -0.038124 | -3.91 |
| w23 | 4 | 0.079983 | 4.584 |
| w24 | 6 | 0.036225 | 1.826 |
| w25 | 6 | 0.346842 | 57.397 |
| w26 | 7 | 0.053409 | 1.37 |
| w27 | 7 | 0.05861 | 5.348 |
| w28 | 6 | 0.042803 | -0.064 |
| w29 | 12 | -0.19883 | -18.08 |
| w30 | 7 | -0.076541 | -8.984 |
| w31 | 9 | -0.034765 | -5.659 |
| w32 | 3 | -0.007092 | -2.242 |

