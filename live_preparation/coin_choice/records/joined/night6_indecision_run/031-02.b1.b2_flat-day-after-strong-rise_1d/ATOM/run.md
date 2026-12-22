# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.104981 | -4.098 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.011438 | 71.719 |
| w15 | 1 | -0.152775 | -7.488 |
| w16 | 7 | 0.098697 | 47.153 |
| w17 | 5 | 0.062415 | 18.558 |
| w18 | 2 | -0.056747 | 8.146 |
| w19 | 2 | 0.065481 | -6.556 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.175276 | -3.847 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.050412 | -0.986 |
| w24 | 8 | -0.05759 | 63.101 |
| w25 | 4 | 0.087509 | 20.893 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.060372 | -2.408 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.062518 | -24.528 |
| w30 | 2 | 0.07494 | -3.831 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.001599 | 4.568 |

