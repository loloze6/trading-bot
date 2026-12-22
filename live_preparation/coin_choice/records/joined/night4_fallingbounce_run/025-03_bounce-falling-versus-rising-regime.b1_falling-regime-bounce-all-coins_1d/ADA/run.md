# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 32 | -0.005248 | 61.739 |
| w11 | 33 | -0.025194 | 31.853 |
| w12 | 30 | -0.010276 | 9.417 |
| w13 | 35 | 0.080766 | -16.839 |
| w14 | 37 | -0.03583 | 9.777 |
| w15 | 29 | 0.124037 | -19.664 |
| w16 | 35 | 0.086795 | 81.603 |
| w17 | 28 | -0.006085 | -26.696 |
| w18 | 20 | 0.070734 | 22.182 |
| w19 | 23 | -0.119021 | -3.454 |
| w20 | 25 | 0.079113 | 8.941 |
| w21 | 25 | -0.045541 | 38.399 |
| w22 | 28 | -0.097414 | -24.239 |
| w23 | 28 | -0.018143 | -18.786 |
| w24 | 40 | 0.091054 | -0.412 |
| w25 | 29 | -0.039892 | -1.261 |
| w26 | 28 | 0.068129 | 11.193 |
| w27 | 30 | 0.257008 | 96.362 |
| w28 | 19 | 0.1079 | 3.962 |
| w29 | 28 | 0.043539 | 52.353 |
| w30 | 24 | -0.015674 | 19.302 |
| w31 | 23 | 0.03946 | 53.163 |
| w32 | 25 | -0.314096 | -50.622 |

