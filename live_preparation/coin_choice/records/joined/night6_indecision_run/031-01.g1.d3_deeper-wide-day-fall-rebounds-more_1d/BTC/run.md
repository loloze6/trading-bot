# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.178937 | 12.669 |
| w2 | 4 | -0.075731 | -3.094 |
| w3 | 1 | 0.0816 | 3.9 |
| w4 | 4 | 0.066107 | 8.883 |
| w5 | 2 | -0.100843 | -6.076 |
| w6 | 3 | 0.088344 | 6.423 |
| w7 | 2 | 0.069161 | 4.539 |
| w8 | 3 | 0.090651 | 4.495 |
| w9 | 5 | -0.054472 | -12.425 |
| w10 | 3 | 0.046624 | 3.881 |
| w11 | 3 | 0.018731 | 1.97 |
| w12 | 3 | 0.032934 | 0.548 |
| w13 | 5 | 0.118323 | 9.273 |
| w14 | 2 | 0.070125 | 3.532 |
| w15 | 2 | 0.066744 | 4.193 |
| w16 | 3 | -0.022683 | -0.434 |
| w17 | 3 | 0.028423 | 1.086 |
| w18 | 3 | -0.021673 | -2.093 |
| w19 | 8 | -0.071023 | -10.601 |
| w20 | 6 | 0.078588 | 5.841 |
| w21 | 5 | 0.273896 | 22.437 |
| w22 | 5 | 0.001746 | 4.579 |
| w23 | 5 | 0.229801 | 15.416 |
| w24 | 1 | -0.030369 | -0.59 |
| w25 | 2 | 0.265871 | 14.046 |
| w26 | 2 | -0.046809 | -3.54 |
| w27 | 3 | -0.117262 | -6.037 |
| w28 | 5 | -0.037809 | -5.651 |
| w29 | 4 | 0.068717 | 4.027 |
| w30 | 4 | -0.083368 | -8.947 |
| w31 | 3 | 0.249353 | 19.696 |
| w32 | 4 | -0.235992 | -19.474 |

