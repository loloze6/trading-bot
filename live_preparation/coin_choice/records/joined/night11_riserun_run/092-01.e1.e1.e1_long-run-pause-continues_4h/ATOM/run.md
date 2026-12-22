# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 14 | -0.017064 | 5.973 |
| w13 | 11 | -0.012771 | 0.17 |
| w14 | 22 | -0.080007 | 48.311 |
| w15 | 13 | -0.057672 | 4.93 |
| w16 | 7 | -0.012869 | 14.411 |
| w17 | 14 | 0.024771 | 4.485 |
| w18 | 16 | 0.019652 | 3.385 |
| w19 | 8 | -0.002268 | 1.845 |
| w20 | 19 | -0.032869 | 1.764 |
| w21 | 13 | -0.005432 | -22.347 |
| w22 | 15 | -0.019162 | 23.265 |
| w23 | 21 | 0.002927 | -25.232 |
| w24 | 20 | -0.006245 | 0.498 |
| w25 | 16 | 0.020989 | -6.782 |
| w26 | 13 | -0.001534 | -19.897 |
| w27 | 17 | 0.045586 | 16.071 |
| w28 | 14 | 0.073221 | 16.077 |
| w29 | 24 | -0.009364 | -12.699 |
| w30 | 5 | -0.012048 | -8.338 |
| w31 | 13 | 0.014305 | 6.776 |
| w32 | 13 | -0.021304 | -17.376 |

