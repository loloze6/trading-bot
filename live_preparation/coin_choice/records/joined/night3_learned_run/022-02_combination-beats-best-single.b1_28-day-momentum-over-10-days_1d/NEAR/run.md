# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 33 | -0.029019 | -4.288 |
| w23 | 38 | -0.026226 | -5.128 |
| w24 | 45 | 0.115157 | 83.778 |
| w25 | 27 | 0.086204 | 29.83 |
| w26 | 39 | -0.046976 | -23.774 |
| w27 | 46 | -0.086567 | -26.555 |
| w28 | 44 | -0.211879 | -1.063 |
| w29 | 44 | -0.036705 | 1.134 |
| w30 | 43 | -0.108981 | -37.772 |
| w31 | 33 | -0.047902 | -20.778 |
| w32 | 38 | 0.04047 | 30.045 |

