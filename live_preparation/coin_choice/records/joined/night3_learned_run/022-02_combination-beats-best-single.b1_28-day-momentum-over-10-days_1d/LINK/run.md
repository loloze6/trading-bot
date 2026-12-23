# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 37 | -0.04409 | 11.286 |
| w14 | 28 | 0.054128 | 141.16 |
| w15 | 26 | -0.070292 | -11.815 |
| w16 | 38 | -0.023891 | 39.036 |
| w17 | 48 | -0.028769 | 0.699 |
| w18 | 37 | -0.024162 | -0.847 |
| w19 | 41 | -0.060576 | -18.513 |
| w20 | 45 | -0.006538 | 20.326 |
| w21 | 46 | -0.254525 | -15.541 |
| w22 | 40 | -0.111062 | -21.076 |
| w23 | 43 | 0.044284 | 18.1 |
| w24 | 30 | 0.034943 | 69.756 |
| w25 | 41 | 0.090317 | 14.178 |
| w26 | 47 | -0.076266 | -13.21 |
| w27 | 39 | 0.030332 | 87.192 |
| w28 | 42 | -0.106398 | -6.678 |
| w29 | 47 | -0.044742 | 0.053 |
| w30 | 48 | -0.049936 | 13.408 |
| w31 | 40 | -0.01888 | 3.076 |
| w32 | 41 | 0.096802 | 28.556 |

