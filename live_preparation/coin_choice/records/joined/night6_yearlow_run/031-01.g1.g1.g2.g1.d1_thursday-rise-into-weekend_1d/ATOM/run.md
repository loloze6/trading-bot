# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | -0.034253 | -2.8 |
| w13 | 11 | -0.091797 | -15.53 |
| w14 | 19 | -0.045488 | 10.996 |
| w15 | 13 | -0.028409 | 4.196 |
| w16 | 14 | 0.168622 | 17.863 |
| w17 | 14 | 0.206222 | 42.059 |
| w18 | 15 | 0.033718 | 10.624 |
| w19 | 8 | -0.067344 | -8.208 |
| w20 | 11 | -0.042909 | -9.379 |
| w21 | 12 | 0.328362 | 16.05 |
| w22 | 13 | 0.18319 | 17.644 |
| w23 | 7 | 0.029809 | -0.434 |
| w24 | 15 | -0.085296 | 7.954 |
| w25 | 12 | -0.104727 | -13.398 |
| w26 | 8 | -0.064411 | -3.698 |
| w27 | 15 | 0.230741 | 46.886 |
| w28 | 4 | -0.116338 | -6.661 |
| w29 | 10 | -0.154346 | -11.665 |
| w30 | 3 | -0.233132 | -7.399 |
| w31 | 14 | 0.226602 | 13.935 |
| w32 | 9 | -0.003173 | 0.434 |

