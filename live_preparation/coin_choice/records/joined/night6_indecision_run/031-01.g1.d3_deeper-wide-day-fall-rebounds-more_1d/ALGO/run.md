# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | 0.075169 | 9.771 |
| w15 | 3 | 0.037561 | -1.257 |
| w16 | 4 | -0.047872 | -1.14 |
| w17 | 7 | 0.136893 | 16.33 |
| w18 | 2 | 0.08282 | 6.899 |
| w19 | 3 | -0.06377 | -8.649 |
| w20 | 8 | 0.048306 | 0.642 |
| w21 | 8 | 0.267659 | 35.614 |
| w22 | 8 | 0.032769 | 2.003 |
| w23 | 2 | 0.023263 | -0.925 |
| w24 | 4 | 0.095964 | 7.719 |
| w25 | 2 | 0.069357 | 3.793 |
| w26 | 2 | -0.071475 | -5.07 |
| w27 | 2 | 0.128787 | 9.124 |
| w28 | 7 | 0.22648 | 19.839 |
| w29 | 7 | 0.068832 | 6.191 |
| w30 | 1 | 0.022763 | 0.186 |
| w31 | 2 | 0.138798 | 7.268 |
| w32 | 4 | -0.02769 | -4.081 |

