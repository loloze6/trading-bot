# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 10 | -0.076356 | -3.715 |
| w7 | 5 | -0.01057 | -3.367 |
| w8 | 4 | -0.156351 | -7.642 |
| w9 | 5 | 0.025591 | 1.846 |
| w10 | 5 | 0.001719 | -1.195 |
| w11 | 6 | -0.04892 | -3.014 |
| w12 | 6 | -0.029762 | -3.183 |
| w13 | 11 | -0.064741 | -8.986 |
| w14 | 7 | 0.320469 | 25.252 |
| w15 | 8 | 0.260103 | 59.167 |
| w16 | 10 | 0.169914 | 19.912 |
| w17 | 6 | 0.124829 | 10.544 |
| w18 | 4 | -0.002682 | -0.587 |
| w19 | 7 | 0.10951 | 4.682 |
| w20 | 6 | 0.083934 | 2.623 |
| w21 | 8 | -0.078374 | -7.758 |
| w22 | 11 | -0.062863 | -5.474 |
| w23 | 6 | -0.031513 | -3.498 |
| w24 | 8 | -0.045652 | -2.016 |
| w25 | 5 | 0.045068 | 3.624 |
| w26 | 8 | 0.204089 | 22.586 |
| w27 | 9 | 0.246053 | 38.424 |
| w28 | 8 | 0.019586 | 1.222 |
| w29 | 5 | 0.046473 | 4.391 |
| w30 | 4 | 0.033662 | 0.232 |
| w31 | 5 | -0.036161 | -5.274 |
| w32 | 3 | 0.050486 | 3.31 |

