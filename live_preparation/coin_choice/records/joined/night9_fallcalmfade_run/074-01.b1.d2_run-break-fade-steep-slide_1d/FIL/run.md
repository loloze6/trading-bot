# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | -0.113045 | -6.323 |
| w18 | 13 | -0.041701 | -4.902 |
| w19 | 11 | 0.033716 | 3.069 |
| w20 | 11 | 0.030962 | 2.565 |
| w21 | 13 | 0.04739 | 4.002 |
| w22 | 2 | 0.024269 | 0.384 |
| w23 | 8 | -0.004461 | -0.179 |
| w24 | 9 | 0.007197 | -6.751 |
| w25 | 2 | 0.065327 | 1.393 |
| w26 | 12 | 0.127856 | 11.243 |
| w27 | 3 | 0.027569 | 1.187 |
| w28 | 9 | -0.146959 | -9.769 |
| w29 | 4 | -0.063408 | -3.495 |
| w30 | 14 | -0.107445 | -17.606 |
| w31 | 15 | 0.012331 | -0.116 |
| w32 | 10 | -0.007748 | -1.553 |

