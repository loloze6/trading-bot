# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.016766 | -1.042 |
| w8 | 2 | 0.061248 | 1.998 |
| w9 | 7 | -0.044292 | -11.019 |
| w10 | 2 | 0.009585 | 1.949 |
| w11 | 3 | 0.075642 | 4.096 |
| w12 | 2 | 0.021192 | -0.502 |
| w13 | 7 | 0.06175 | 3.219 |
| w14 | 3 | 0.103727 | 5.237 |
| w15 | 4 | 0.033687 | -1.237 |
| w16 | 4 | 0.058394 | 8.016 |
| w17 | 3 | 0.014506 | 2.202 |
| w18 | 4 | 0.032518 | 0.033 |
| w19 | 6 | 0.046578 | -1.026 |
| w20 | 9 | 0.120484 | 9.291 |
| w21 | 7 | 0.302012 | 27.7 |
| w22 | 3 | 0.04472 | 3.366 |
| w23 | 3 | -0.005878 | 4.77 |
| w24 | 3 | 0.086475 | 5.81 |
| w25 | 4 | 0.00961 | 2.168 |
| w26 | 1 | -0.038048 | -2.34 |
| w27 | 3 | 0.077627 | 5.735 |
| w28 | 7 | 0.025279 | -0.312 |
| w29 | 2 | -0.000704 | 0.371 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.202837 | 14.139 |
| w32 | 4 | 0.056891 | 2.157 |

