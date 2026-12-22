# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | 0.044529 | 47.133 |
| w17 | 4 | 0.142008 | 5.784 |
| w18 | 5 | -0.121595 | -14.772 |
| w19 | 2 | -0.083013 | -8.495 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.036775 | 11.775 |
| w23 | 1 | -0.0375 | -3.073 |
| w24 | 3 | -0.047799 | 19.709 |
| w25 | 4 | -0.048009 | 35.633 |
| w26 | 0 | 0.026856 | 0.0 |
| w27 | 10 | -0.023993 | 102.06 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.031659 | -3.981 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | 0.000233 | 0.0 |
| w32 | 6 | -0.11668 | 35.426 |

