# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.072775 | -10.403 |
| w20 | 5 | -0.189743 | -14.123 |
| w21 | 5 | 0.0146 | -2.712 |
| w22 | 5 | -0.025256 | -0.204 |
| w23 | 2 | 0.002728 | -1.358 |
| w24 | 8 | 0.001939 | 6.569 |
| w25 | 2 | 0.165115 | 8.179 |
| w26 | 3 | -0.117251 | -7.806 |
| w27 | 2 | -0.010983 | -0.446 |
| w28 | 5 | 0.023956 | -0.789 |
| w29 | 6 | -0.073064 | -7.792 |
| w30 | 6 | 0.021221 | -2.288 |
| w31 | 3 | 0.120381 | 5.586 |
| w32 | 2 | 0.047127 | 4.921 |

