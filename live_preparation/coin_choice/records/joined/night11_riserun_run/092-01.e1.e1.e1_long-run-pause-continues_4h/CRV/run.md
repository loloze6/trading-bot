# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 20 | 0.020482 | -1.534 |
| w17 | 18 | -0.016344 | 7.246 |
| w18 | 14 | 0.033484 | 0.952 |
| w19 | 10 | 0.066199 | -3.468 |
| w20 | 8 | 0.019454 | 10.198 |
| w21 | 4 | -0.01836 | 0.702 |
| w22 | 6 | -0.001368 | 6.331 |
| w23 | 12 | -0.022377 | -16.805 |
| w24 | 7 | -0.011871 | 16.366 |
| w25 | 11 | -0.061228 | 5.166 |
| w26 | 8 | 0.015341 | 5.959 |
| w27 | 17 | 0.009838 | 55.318 |
| w28 | 15 | 0.025079 | 4.151 |
| w29 | 18 | 0.054556 | 16.216 |
| w30 | 14 | 0.038783 | -15.651 |
| w31 | 20 | 0.009409 | -3.131 |
| w32 | 12 | 0.009575 | 18.958 |

