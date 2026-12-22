# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.039928 | 1.333 |
| w21 | 5 | 0.279398 | 21.514 |
| w22 | 6 | 0.024353 | 3.789 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.098932 | 10.262 |
| w25 | 1 | 0.160167 | 7.487 |
| w26 | 2 | -0.102034 | -6.735 |
| w27 | 3 | 0.048522 | 3.814 |
| w28 | 7 | -0.02703 | -5.336 |
| w29 | 4 | 0.049418 | 3.872 |
| w30 | 5 | 0.007149 | -1.127 |
| w31 | 4 | 0.168525 | 9.739 |
| w32 | 4 | -0.026055 | -4.141 |

