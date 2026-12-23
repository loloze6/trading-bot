# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.096807 | -6.468 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.220958 | 24.418 |
| w23 | 1 | 0.159728 | 9.181 |
| w24 | 12 | 0.023697 | 30.255 |
| w25 | 4 | 0.229129 | 88.12 |
| w26 | 0 | 0.165786 | 0.0 |
| w27 | 18 | 0.188824 | 19.451 |
| w28 | 2 | 0.142372 | 0.545 |
| w29 | 5 | -0.105218 | -0.99 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.044541 | -4.059 |

