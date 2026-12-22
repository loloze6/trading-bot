# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 16 | -0.024734 | -3.407 |
| w21 | 16 | 0.006033 | -0.771 |
| w22 | 16 | 0.02987 | 2.065 |
| w23 | 15 | -0.136746 | -11.73 |
| w24 | 16 | 0.030765 | 0.622 |
| w25 | 15 | 0.056741 | 2.521 |
| w26 | 17 | -0.016134 | -4.259 |
| w27 | 15 | 0.004283 | -1.486 |
| w28 | 11 | 0.00784 | -0.764 |
| w29 | 17 | 0.104369 | 9.815 |
| w30 | 17 | -0.072461 | -8.775 |
| w31 | 16 | 0.113889 | 9.192 |
| w32 | 14 | -0.143886 | -16.047 |

