# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 18 | 0.223252 | 44.947 |
| w11 | 7 | -0.03521 | -3.288 |
| w12 | 9 | -0.045561 | -3.859 |
| w13 | 19 | 0.002669 | 1.816 |
| w14 | 14 | -0.128428 | 11.488 |
| w15 | 15 | -0.03534 | 27.076 |
| w16 | 18 | 0.03522 | 38.69 |
| w17 | 15 | 0.143015 | 34.504 |
| w18 | 5 | -0.09642 | -3.661 |
| w19 | 4 | -0.024327 | 1.054 |
| w20 | 8 | -0.113447 | -6.399 |
| w21 | 6 | 0.261884 | 11.436 |
| w22 | 17 | 0.16438 | 23.051 |
| w23 | 4 | -0.135336 | -7.242 |
| w24 | 11 | 0.089281 | 33.472 |
| w25 | 9 | -0.019874 | -2.162 |
| w26 | 4 | 0.10496 | 3.333 |
| w27 | 15 | 0.446683 | 96.099 |
| w28 | 11 | -0.05216 | -3.668 |
| w29 | 14 | 0.062151 | 6.759 |
| w30 | 4 | -0.284603 | -9.306 |
| w31 | 8 | 0.022104 | -4.528 |
| w32 | 11 | -0.071511 | -12.363 |

