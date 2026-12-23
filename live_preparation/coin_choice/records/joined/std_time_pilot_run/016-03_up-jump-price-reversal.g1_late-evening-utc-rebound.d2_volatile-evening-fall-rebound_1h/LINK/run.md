# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 100 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 51 | -0.000825 | 24.143 |
| w15 | 33 | 0.021688 | 0.851 |
| w16 | 48 | 0.019852 | 4.072 |
| w17 | 32 | 0.011124 | 29.828 |
| w18 | 57 | -0.012812 | 0.483 |
| w19 | 34 | 0.04995 | 13.365 |
| w20 | 45 | 0.008283 | 6.356 |
| w21 | 39 | -0.038767 | -7.085 |
| w22 | 62 | -0.005188 | 11.095 |
| w23 | 43 | 0.018225 | -0.435 |
| w24 | 49 | -0.036298 | 7.47 |
| w25 | 51 | -0.036519 | 9.631 |
| w26 | 39 | 0.005968 | 30.837 |
| w27 | 55 | -0.007466 | 15.292 |
| w28 | 45 | 0.026666 | 2.154 |
| w29 | 70 | 0.002522 | 19.271 |
| w30 | 30 | -0.047684 | -16.654 |
| w31 | 40 | 0.009286 | 1.896 |
| w32 | 55 | 0.020623 | -15.244 |

