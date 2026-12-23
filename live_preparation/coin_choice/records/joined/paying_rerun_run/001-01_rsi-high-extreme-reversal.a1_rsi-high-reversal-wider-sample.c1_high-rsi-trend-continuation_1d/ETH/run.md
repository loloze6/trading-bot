# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 29 | -0.007647 | 3.514 |
| w3 | 28 | 0.046604 | -2.706 |
| w4 | 48 | 0.008049 | 183.843 |
| w5 | 36 | 0.147582 | 118.139 |
| w6 | 36 | -0.010436 | 34.993 |
| w7 | 28 | 0.102472 | 22.369 |
| w8 | 14 | 0.029336 | -2.422 |
| w9 | 13 | -0.054588 | -4.638 |
| w10 | 31 | -0.01979 | 1.284 |
| w11 | 31 | 0.117633 | 31.337 |
| w12 | 21 | -0.038499 | -6.673 |
| w13 | 41 | 0.03341 | 42.729 |
| w14 | 51 | -0.023831 | 53.466 |
| w15 | 46 | -0.032605 | 15.909 |
| w16 | 52 | -0.052345 | 56.345 |
| w17 | 28 | 0.112961 | 53.911 |
| w18 | 42 | -0.056025 | -10.684 |
| w19 | 18 | 0.040213 | 0.445 |
| w20 | 17 | 0.031313 | -0.61 |
| w21 | 15 | -0.027955 | -7.015 |
| w22 | 44 | -0.043691 | 20.562 |
| w23 | 30 | -0.195985 | -24.033 |
| w24 | 35 | -0.018958 | 25.086 |
| w25 | 23 | 0.142313 | 62.304 |
| w26 | 15 | -0.004597 | -4.187 |
| w27 | 40 | -0.019432 | 11.987 |
| w28 | 5 | -0.056762 | -3.388 |
| w29 | 41 | -0.014686 | 56.982 |
| w30 | 16 | -0.082162 | -7.577 |
| w31 | 32 | -0.064758 | -15.377 |
| w32 | 29 | 0.095462 | 20.385 |

