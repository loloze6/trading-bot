# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.122923 | -5.085 |
| w18 | 2 | -0.010726 | 1.051 |
| w19 | 6 | -0.051704 | -9.968 |
| w20 | 2 | 0.007206 | 1.781 |
| w21 | 1 | -0.305772 | -20.986 |
| w22 | 4 | 0.024506 | -12.024 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.023628 | -7.391 |
| w25 | 3 | -0.040796 | 16.38 |
| w26 | 2 | -0.062939 | 0.001 |
| w27 | 4 | 0.026509 | 17.107 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.014888 | 2.688 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.232859 | -14.77 |
| w32 | 4 | 0.113257 | -2.784 |

