# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.117947 | 31.981 |
| w14 | 13 | -0.185786 | 1.085 |
| w15 | 9 | 0.047561 | 10.782 |
| w16 | 19 | 0.08847 | 22.102 |
| w17 | 12 | 0.154023 | 13.369 |
| w18 | 15 | 0.017497 | 0.389 |
| w19 | 8 | 0.002946 | -1.482 |
| w20 | 9 | -0.002954 | -11.435 |
| w21 | 10 | 0.153063 | 6.012 |
| w22 | 17 | -0.031893 | -3.966 |
| w23 | 8 | -0.011524 | -1.198 |
| w24 | 19 | 0.10234 | 22.642 |
| w25 | 7 | 0.012008 | 0.431 |
| w26 | 15 | 0.192642 | 13.124 |
| w27 | 19 | 0.182298 | 39.52 |
| w28 | 5 | -0.0726 | -8.265 |
| w29 | 18 | -0.028677 | 3.666 |
| w30 | 4 | -0.349556 | -8.256 |
| w31 | 12 | 0.011127 | -5.102 |
| w32 | 13 | 0.085479 | 4.597 |

