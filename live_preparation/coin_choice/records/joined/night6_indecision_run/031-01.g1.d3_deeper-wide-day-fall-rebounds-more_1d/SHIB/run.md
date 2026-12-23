# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.022801 | -3.068 |
| w21 | 7 | 0.30203 | 27.273 |
| w22 | 3 | 0.13015 | 8.14 |
| w23 | 4 | -0.196052 | -13.122 |
| w24 | 5 | 0.115113 | 13.007 |
| w25 | 1 | 0.044912 | 4.117 |
| w26 | 3 | 0.081978 | 3.932 |
| w27 | 3 | 0.005939 | -1.188 |
| w28 | 6 | -0.008851 | -2.676 |
| w29 | 5 | 0.021415 | -0.47 |
| w30 | 1 | 0.034876 | 0.715 |
| w31 | 2 | 0.195377 | 9.501 |
| w32 | 5 | 0.004991 | -1.958 |

