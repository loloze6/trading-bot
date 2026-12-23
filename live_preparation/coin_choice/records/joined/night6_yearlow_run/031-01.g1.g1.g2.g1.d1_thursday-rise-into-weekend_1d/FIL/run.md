# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.182342 | 19.851 |
| w18 | 9 | -0.103559 | -3.927 |
| w19 | 5 | -0.0386 | -8.2 |
| w20 | 6 | 0.076228 | 24.562 |
| w21 | 3 | 0.156856 | 9.425 |
| w22 | 14 | -0.051654 | 11.756 |
| w23 | 9 | -0.055412 | -3.737 |
| w24 | 17 | -0.168402 | 3.57 |
| w25 | 11 | 0.013836 | 6.395 |
| w26 | 9 | 0.197673 | 6.661 |
| w27 | 17 | 0.202981 | 55.414 |
| w28 | 6 | -0.037213 | -3.583 |
| w29 | 11 | -0.050357 | -8.328 |
| w30 | 7 | 0.255474 | -0.682 |
| w31 | 12 | -0.020473 | -7.995 |
| w32 | 8 | 0.281673 | 2.73 |

