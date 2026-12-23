# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.150295 | 16.18 |
| w21 | 11 | -0.019003 | -2.63 |
| w22 | 3 | 0.046956 | 1.016 |
| w23 | 7 | -0.041264 | -5.319 |
| w24 | 4 | 0.012488 | -1.812 |
| w25 | 1 | 0.01225 | -0.015 |
| w26 | 13 | -0.046102 | -8.636 |
| w27 | 3 | -0.054736 | -3.186 |
| w28 | 14 | 0.016229 | 0.437 |
| w29 | 3 | -0.047252 | -2.064 |
| w30 | 16 | -0.102992 | -9.964 |
| w31 | 12 | -0.072914 | -7.63 |
| w32 | 10 | -0.144536 | -17.696 |

