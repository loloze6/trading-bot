# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.177202 | 6.206 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.043853 | 27.401 |
| w25 | 11 | -0.120005 | -2.791 |
| w26 | 4 | 0.153392 | 1.26 |
| w27 | 10 | 0.092276 | 13.981 |
| w28 | 0 | 0.129547 | 0.0 |
| w29 | 5 | -0.10217 | -1.14 |
| w30 | 4 | -0.095845 | -5.97 |
| w31 | 4 | -0.032023 | -4.333 |
| w32 | 10 | -0.0304 | 7.689 |

