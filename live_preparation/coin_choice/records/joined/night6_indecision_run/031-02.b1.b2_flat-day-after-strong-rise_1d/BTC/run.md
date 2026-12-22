# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 2 | 0.02564 | 19.582 |
| w3 | 9 | -0.003685 | 32.548 |
| w4 | 3 | -0.134336 | 7.407 |
| w5 | 2 | 0.037582 | 6.772 |
| w6 | 2 | 0.032087 | 63.159 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.068966 | 47.012 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.00321 | -1.52 |
| w13 | 4 | -0.020895 | -3.798 |
| w14 | 2 | 0.064697 | 8.068 |
| w15 | 8 | -0.073168 | 28.81 |
| w16 | 2 | 0.041584 | -7.778 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.028245 | -11.58 |
| w20 | 6 | 0.017059 | -7.908 |
| w21 | 1 | -0.074465 | -3.463 |
| w22 | 7 | -0.039733 | 14.336 |
| w23 | 0 | 0.021214 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.042204 | -1.448 |
| w26 | 0 | 0.016254 | 0.0 |
| w27 | 1 | 0.014281 | 32.741 |
| w28 | 2 | 0.128596 | 0.83 |
| w29 | 0 | -0.099835 | 0.0 |
| w30 | 4 | 0.024973 | 0.211 |
| w31 | 2 | -0.081288 | 2.709 |
| w32 | 0 | 0.157731 | 0.0 |

