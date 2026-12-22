# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 33 | -0.0015 | 0.742 |
| w2 | 20 | 0.185758 | 37.884 |
| w3 | 36 | -0.130603 | 31.391 |
| w4 | 16 | -0.10981 | -8.716 |
| w5 | 17 | -0.069861 | -4.865 |
| w6 | 17 | 0.054565 | 15.112 |
| w7 | 31 | -0.046762 | -6.463 |
| w8 | 27 | 0.026389 | 2.339 |
| w9 | 21 | -0.176889 | -23.791 |
| w10 | 31 | 0.018523 | 44.556 |
| w11 | 29 | 0.091631 | 54.246 |
| w12 | 27 | 0.031445 | -5.68 |
| w13 | 26 | 0.135443 | 39.318 |
| w14 | 24 | 0.143137 | 27.125 |
| w15 | 29 | 0.027061 | 13.656 |
| w16 | 35 | -0.006582 | 18.497 |
| w17 | 27 | 0.133759 | 12.899 |
| w18 | 44 | -0.119296 | -25.849 |
| w19 | 35 | -0.047758 | 18.601 |
| w20 | 32 | 0.174691 | 35.929 |
| w21 | 30 | -0.006911 | 6.044 |
| w22 | 33 | 0.090625 | 27.122 |
| w23 | 38 | 0.126162 | 21.367 |
| w24 | 22 | 0.012652 | 55.078 |
| w25 | 30 | -0.075216 | 3.286 |
| w26 | 37 | -0.054652 | -0.118 |
| w27 | 28 | -0.112175 | 1.132 |
| w28 | 41 | -0.142095 | -2.628 |
| w29 | 34 | -0.043359 | 7.79 |
| w30 | 42 | 0.060652 | -8.695 |
| w31 | 31 | 0.039387 | 14.816 |
| w32 | 31 | 0.220627 | -17.002 |

