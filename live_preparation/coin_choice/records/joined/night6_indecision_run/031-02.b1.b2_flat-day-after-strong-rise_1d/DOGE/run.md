# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | -0.043787 | 0.0 |
| w15 | 3 | 0.317991 | 10.675 |
| w16 | 3 | -0.036704 | -3.2 |
| w17 | 2 | 0.041473 | -0.574 |
| w18 | 5 | -0.021536 | -8.424 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.100186 | 0.386 |
| w21 | 1 | -0.052352 | 2.527 |
| w22 | 3 | -0.030682 | -2.337 |
| w23 | 4 | 0.041028 | 17.97 |
| w24 | 4 | -0.079151 | -1.919 |
| w25 | 6 | 0.214069 | 49.708 |
| w26 | 2 | -0.052136 | 7.318 |
| w27 | 4 | 0.044529 | 16.628 |
| w28 | 1 | -0.01789 | -3.217 |
| w29 | 5 | -0.074535 | 3.775 |
| w30 | 3 | 0.085869 | 3.041 |
| w31 | 8 | -0.11366 | -4.495 |
| w32 | 2 | 0.060224 | -13.987 |

