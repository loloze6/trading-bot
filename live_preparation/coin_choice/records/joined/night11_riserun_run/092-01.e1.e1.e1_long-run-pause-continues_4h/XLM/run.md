# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.007388 | 16.078 |
| w9 | 16 | 0.066866 | 4.953 |
| w10 | 9 | -0.078847 | -5.857 |
| w11 | 10 | -0.014628 | -11.134 |
| w12 | 16 | 0.044113 | -13.83 |
| w13 | 27 | 0.03954 | 2.163 |
| w14 | 20 | -0.086527 | -2.623 |
| w15 | 18 | 0.067007 | -4.688 |
| w16 | 22 | 0.073492 | 64.778 |
| w17 | 21 | -0.00132 | -8.003 |
| w18 | 24 | 0.010259 | -17.967 |
| w19 | 19 | -0.037338 | 8.569 |
| w20 | 9 | 0.028236 | -5.345 |
| w21 | 2 | -0.018573 | -1.703 |
| w22 | 19 | 0.000687 | 27.93 |
| w23 | 10 | -0.007539 | 0.727 |
| w24 | 25 | -0.002309 | -13.226 |
| w25 | 12 | -0.007542 | -6.961 |
| w26 | 14 | -0.008046 | -1.081 |
| w27 | 16 | -0.00127 | 26.238 |
| w28 | 17 | 0.042099 | 3.884 |
| w29 | 17 | 0.001474 | 32.509 |
| w30 | 18 | 0.037997 | 0.54 |
| w31 | 12 | 0.002504 | 12.462 |
| w32 | 10 | -0.003716 | 44.928 |

