# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.018131 | 0.0 |
| w22 | 6 | 0.11457 | 38.59 |
| w23 | 1 | -0.067736 | -13.036 |
| w24 | 6 | 0.074615 | 28.365 |
| w25 | 4 | 0.395919 | 18.82 |
| w26 | 3 | -0.09052 | -11.701 |
| w27 | 4 | -0.039991 | 19.708 |
| w28 | 1 | -0.094587 | -6.042 |
| w29 | 5 | -0.014476 | -6.591 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.191715 | 14.046 |
| w32 | 5 | -0.004795 | -14.45 |

