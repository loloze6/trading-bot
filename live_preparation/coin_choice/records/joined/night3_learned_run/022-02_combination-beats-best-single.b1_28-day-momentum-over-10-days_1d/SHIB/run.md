# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 43 | 0.054539 | 36.993 |
| w21 | 39 | -0.211851 | -29.972 |
| w22 | 31 | 0.070403 | 25.396 |
| w23 | 49 | 0.012048 | 11.843 |
| w24 | 39 | 0.002421 | 7.014 |
| w25 | 23 | 0.20747 | 279.854 |
| w26 | 27 | -0.070715 | -12.935 |
| w27 | 38 | -0.007963 | 18.141 |
| w28 | 37 | -0.168333 | 0.57 |
| w29 | 47 | -0.036982 | -15.33 |
| w30 | 41 | -0.079358 | 18.463 |
| w31 | 39 | -0.072704 | -34.414 |
| w32 | 47 | 0.065058 | 15.354 |

