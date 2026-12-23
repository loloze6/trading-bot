# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.013871 | 32.401 |
| w18 | 59 | -0.017568 | -16.617 |
| w19 | 49 | 0.031834 | -14.572 |
| w20 | 41 | -0.017714 | 6.534 |
| w21 | 31 | -0.017483 | -7.363 |
| w22 | 63 | -0.00392 | 6.372 |
| w23 | 36 | -0.003899 | 4.837 |
| w24 | 56 | 0.020843 | 40.095 |
| w25 | 31 | -0.033975 | -4.419 |
| w26 | 36 | 0.015177 | 19.421 |
| w27 | 53 | -0.001647 | 28.963 |
| w28 | 46 | 0.015202 | 15.591 |
| w29 | 56 | 0.013949 | -7.22 |
| w30 | 45 | -0.028898 | -15.704 |
| w31 | 36 | -0.01934 | 19.972 |
| w32 | 69 | 0.030268 | -8.104 |

