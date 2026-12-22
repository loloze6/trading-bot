# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 22 | 0.054061 | 24.192 |
| w17 | 22 | -0.058406 | -9.02 |
| w18 | 24 | 0.022191 | -1.7 |
| w19 | 17 | 0.109768 | 17.031 |
| w20 | 24 | 0.067965 | -7.398 |
| w21 | 20 | -0.000382 | 0.461 |
| w22 | 22 | -0.035729 | 1.766 |
| w23 | 23 | 0.061179 | 13.876 |
| w24 | 18 | 0.027168 | 17.112 |
| w25 | 27 | 0.008517 | 3.104 |
| w26 | 25 | -0.122151 | -25.057 |
| w27 | 26 | 0.137778 | 23.031 |
| w28 | 18 | 0.034739 | -9.107 |
| w29 | 23 | -0.002978 | -7.344 |
| w30 | 22 | -0.022328 | -15.999 |
| w31 | 25 | 0.047266 | 7.172 |
| w32 | 27 | -0.057285 | -15.849 |

