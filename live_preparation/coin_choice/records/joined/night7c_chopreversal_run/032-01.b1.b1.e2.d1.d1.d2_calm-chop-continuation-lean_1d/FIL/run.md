# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 30 | 0.114254 | 43.703 |
| w18 | 32 | 0.003785 | 13.584 |
| w19 | 27 | 0.107796 | 75.264 |
| w20 | 29 | 0.20639 | -37.534 |
| w21 | 36 | -0.014071 | 5.63 |
| w22 | 24 | 0.07342 | -6.323 |
| w23 | 25 | 0.117598 | 35.88 |
| w24 | 32 | -0.035434 | 32.247 |
| w25 | 26 | 0.094819 | 16.374 |
| w26 | 32 | -0.062065 | 1.723 |
| w27 | 37 | -0.128253 | -35.141 |
| w28 | 39 | -0.076257 | 9.701 |
| w29 | 41 | 0.002649 | -30.304 |
| w30 | 21 | -0.11947 | -47.278 |
| w31 | 23 | -0.019995 | 3.549 |
| w32 | 40 | -0.050208 | -26.775 |

