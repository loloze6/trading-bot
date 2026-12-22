# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.027726 | -11.303 |
| w22 | 33 | 0.010391 | 24.898 |
| w23 | 49 | -0.003225 | 4.776 |
| w24 | 46 | 0.022977 | 23.073 |
| w25 | 55 | -0.012711 | -9.922 |
| w26 | 39 | -0.010181 | 3.225 |
| w27 | 52 | 0.023145 | 2.265 |
| w28 | 38 | -0.000381 | 7.066 |
| w29 | 57 | -0.025592 | -15.429 |
| w30 | 38 | -0.031106 | -10.889 |
| w31 | 51 | 0.02994 | -12.416 |
| w32 | 43 | 0.031763 | -5.514 |

