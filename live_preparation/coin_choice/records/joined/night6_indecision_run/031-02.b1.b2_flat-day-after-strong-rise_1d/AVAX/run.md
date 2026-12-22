# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.006905 | -5.379 |
| w21 | 2 | 0.127039 | -33.36 |
| w22 | 2 | 0.030786 | 2.706 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.162044 | 102.119 |
| w25 | 2 | 0.143745 | 2.69 |
| w26 | 3 | -0.102838 | -1.294 |
| w27 | 4 | 0.06679 | -2.156 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.138007 | 19.021 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.063157 | -6.228 |
| w32 | 2 | -0.095763 | 8.659 |

