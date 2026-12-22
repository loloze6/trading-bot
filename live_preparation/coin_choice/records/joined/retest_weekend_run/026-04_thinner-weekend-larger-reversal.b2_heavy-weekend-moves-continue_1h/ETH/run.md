# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 10 | 0.006677 | 15.114 |
| w3 | 12 | -0.007899 | 3.755 |
| w4 | 6 | -0.005394 | 18.361 |
| w5 | 15 | -0.009855 | -7.975 |
| w6 | 3 | 0.0249 | 7.54 |
| w7 | 2 | -0.007353 | -2.062 |
| w8 | 6 | 0.029406 | 8.481 |
| w9 | 7 | -0.007282 | 5.053 |
| w10 | 6 | -0.019408 | 3.259 |
| w11 | 6 | 0.006034 | 17.76 |
| w12 | 6 | 0.029635 | 8.251 |
| w13 | 8 | -0.003931 | -5.843 |
| w14 | 8 | 0.014816 | 6.402 |
| w15 | 6 | 0.018165 | 18.334 |
| w16 | 5 | -0.006606 | 9.204 |
| w17 | 4 | -0.043766 | -6.395 |
| w18 | 0 | 0.032795 | 0.0 |
| w19 | 2 | 0.014195 | -2.078 |
| w20 | 2 | 0.04325 | 23.091 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.058765 | 9.284 |
| w23 | 2 | 0.016882 | -0.842 |
| w24 | 3 | 0.025459 | 6.812 |
| w25 | 2 | 0.034975 | 0.713 |
| w26 | 1 | 0.163654 | 11.798 |
| w27 | 4 | 0.010066 | 1.777 |
| w28 | 7 | 0.032968 | -3.398 |
| w29 | 7 | -0.004793 | -3.374 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.027849 | 1.905 |
| w32 | 0 | None | 0.0 |

