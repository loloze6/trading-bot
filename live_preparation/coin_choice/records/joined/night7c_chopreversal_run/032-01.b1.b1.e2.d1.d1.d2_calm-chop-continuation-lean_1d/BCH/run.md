# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 26 | 0.053267 | 10.085 |
| w9 | 24 | 0.11846 | 16.654 |
| w10 | 18 | -0.045378 | -2.944 |
| w11 | 33 | -0.056219 | 10.691 |
| w12 | 25 | 0.021113 | -3.801 |
| w13 | 18 | 0.044635 | 30.968 |
| w14 | 41 | -0.1079 | 2.48 |
| w15 | 39 | -0.114689 | -46.423 |
| w16 | 36 | 0.144505 | 46.696 |
| w17 | 31 | 0.07664 | 20.716 |
| w18 | 36 | -0.036923 | -2.836 |
| w19 | 41 | 0.053109 | -12.495 |
| w20 | 28 | 0.146195 | 31.765 |
| w21 | 41 | -0.122748 | -31.723 |
| w22 | 43 | 0.107917 | -11.15 |
| w23 | 28 | 0.229589 | 61.747 |
| w24 | 35 | -0.081761 | -35.996 |
| w25 | 19 | -0.072092 | -10.423 |
| w26 | 28 | -0.106988 | -26.578 |
| w27 | 45 | -0.084047 | 5.218 |
| w28 | 37 | -0.123201 | 6.267 |
| w29 | 43 | -0.20917 | -9.494 |
| w30 | 48 | -0.082028 | -38.708 |
| w31 | 29 | -0.037835 | 13.813 |
| w32 | 26 | -0.005531 | -47.201 |

