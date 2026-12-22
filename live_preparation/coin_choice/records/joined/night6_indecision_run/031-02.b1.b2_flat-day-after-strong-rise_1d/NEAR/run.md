# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.050736 | 10.486 |
| w23 | 2 | 0.057348 | -4.693 |
| w24 | 4 | -0.161771 | 43.746 |
| w25 | 3 | -0.066842 | 42.728 |
| w26 | 2 | -0.017841 | -1.234 |
| w27 | 5 | 0.062074 | 2.514 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.081858 | -6.439 |
| w30 | 2 | 0.057391 | -16.482 |
| w31 | 4 | -0.029493 | 2.383 |
| w32 | 4 | 0.019986 | 1.84 |

