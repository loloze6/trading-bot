# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 37 | 0.113624 | 61.614 |
| w5 | 89 | -0.039667 | 36.102 |
| w6 | 47 | -0.059265 | 0.525 |
| w7 | 38 | -0.004997 | -2.049 |
| w8 | 0 | None | 0.0 |
| w9 | 66 | 0.187908 | 14.881 |
| w10 | 27 | 0.025765 | 3.437 |
| w11 | 45 | 0.029898 | 4.418 |
| w12 | 20 | 0.063243 | 4.392 |
| w13 | 60 | -0.090476 | -19.911 |
| w14 | 37 | 0.015291 | 10.53 |
| w15 | 50 | 0.004408 | 3.396 |
| w16 | 70 | 0.081177 | 57.369 |
| w17 | 63 | 0.013614 | 6.646 |
| w18 | 20 | 0.060502 | 6.071 |
| w19 | 19 | -0.125089 | -15.106 |
| w20 | 85 | 0.117117 | -0.906 |
| w21 | 40 | 0.255607 | 29.865 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 41 | 0.077971 | 19.103 |
| w25 | 70 | -0.148128 | -20.761 |
| w26 | 78 | 0.0454 | -9.586 |
| w27 | 58 | 0.0914 | 28.875 |
| w28 | 68 | 0.089866 | -10.046 |
| w29 | 40 | 0.074974 | 35.875 |
| w30 | 38 | 0.019771 | -6.183 |
| w31 | 29 | -0.073594 | -17.359 |
| w32 | 22 | -0.032681 | -4.433 |

