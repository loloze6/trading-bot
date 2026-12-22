# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | -0.006765 | -0.081 |
| w2 | 2 | 0.053656 | 1.018 |
| w3 | 1 | -0.194109 | -1.686 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.194219 | 12.692 |
| w8 | 7 | 0.122151 | 8.003 |
| w9 | 10 | 0.180777 | 33.542 |
| w10 | 2 | 0.088636 | 0.512 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.005946 | 1.261 |
| w13 | 5 | -0.042613 | -0.84 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.159937 | 10.197 |
| w18 | 4 | -0.034811 | -2.337 |
| w19 | 6 | 0.023258 | 1.419 |
| w20 | 9 | 0.150492 | 14.03 |
| w21 | 16 | -0.032559 | -2.297 |
| w22 | 1 | 0.005497 | -0.093 |
| w23 | 3 | 0.020497 | 0.797 |
| w24 | 3 | -0.022025 | -3.423 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.029812 | 1.27 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.00329 | -0.395 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.010916 | 0.023 |
| w31 | 12 | 0.034277 | 4.99 |
| w32 | 9 | -0.026092 | -2.665 |

