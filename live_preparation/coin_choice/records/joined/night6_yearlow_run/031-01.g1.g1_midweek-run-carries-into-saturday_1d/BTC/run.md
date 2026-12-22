# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | 0.015564 | 1.533 |
| w2 | 15 | 0.097727 | 13.047 |
| w3 | 15 | -0.116158 | -11.473 |
| w4 | 13 | -0.034563 | -4.221 |
| w5 | 15 | 0.004996 | 3.182 |
| w6 | 15 | -0.117872 | -11.535 |
| w7 | 16 | 0.021185 | 1.875 |
| w8 | 17 | 0.038447 | 2.357 |
| w9 | 14 | 0.196522 | 26.035 |
| w10 | 14 | 0.028698 | 2.177 |
| w11 | 15 | 0.197176 | 28.47 |
| w12 | 15 | -0.123443 | -10.187 |
| w13 | 16 | 0.06074 | 5.811 |
| w14 | 17 | 0.062363 | 6.948 |
| w15 | 16 | -0.007163 | -1.296 |
| w16 | 17 | 0.074915 | 9.624 |
| w17 | 16 | 0.047449 | 4.757 |
| w18 | 16 | -0.014206 | -2.955 |
| w19 | 15 | 0.037694 | 2.942 |
| w20 | 14 | 0.053958 | 4.222 |
| w21 | 15 | -0.015137 | -2.708 |
| w22 | 14 | -0.021112 | 0.706 |
| w23 | 15 | -0.046708 | -5.195 |
| w24 | 17 | -0.023389 | -0.873 |
| w25 | 12 | 0.020498 | 0.147 |
| w26 | 17 | -0.057055 | -7.985 |
| w27 | 16 | -0.028367 | -2.893 |
| w28 | 13 | -0.028561 | -5.396 |
| w29 | 17 | 0.048929 | 3.976 |
| w30 | 16 | -0.011684 | -2.882 |
| w31 | 16 | 0.109567 | 14.522 |
| w32 | 16 | -0.013035 | -2.965 |

