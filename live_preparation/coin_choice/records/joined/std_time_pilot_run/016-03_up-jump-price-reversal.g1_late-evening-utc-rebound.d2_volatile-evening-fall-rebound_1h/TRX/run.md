# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 36 | 0.038602 | -12.104 |
| w16 | 54 | 0.031458 | 19.07 |
| w17 | 35 | -0.001271 | 11.367 |
| w18 | 50 | -0.023317 | 20.903 |
| w19 | 56 | 0.063437 | -5.1 |
| w20 | 36 | -0.008755 | 30.006 |
| w21 | 37 | 0.028506 | 1.213 |
| w22 | 34 | 0.053007 | 24.732 |
| w23 | 40 | -0.014647 | -14.353 |
| w24 | 36 | -0.014705 | 16.174 |
| w25 | 35 | -0.032416 | 1.826 |
| w26 | 35 | 0.010976 | 9.719 |
| w27 | 49 | 0.011339 | 5.582 |
| w28 | 33 | 0.018731 | 6.894 |
| w29 | 54 | -0.001542 | -5.731 |
| w30 | 41 | 0.012919 | -2.924 |
| w31 | 35 | 0.002854 | 9.869 |
| w32 | 44 | 0.001316 | -22.318 |

