# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | 0.102889 | 3.583 |
| w9 | 6 | 0.016496 | -1.186 |
| w10 | 7 | 0.024547 | 0.065 |
| w11 | 4 | 0.015875 | -0.478 |
| w12 | 7 | -0.050839 | -4.366 |
| w13 | 11 | -0.074885 | -10.791 |
| w14 | 7 | 0.141564 | 8.071 |
| w15 | 9 | 0.108585 | 22.876 |
| w16 | 8 | 0.091237 | 6.896 |
| w17 | 7 | 0.068393 | 6.259 |
| w18 | 6 | 0.190421 | 9.663 |
| w19 | 5 | 0.129159 | 3.621 |
| w20 | 5 | -0.013098 | -1.724 |
| w21 | 6 | -0.072197 | -6.584 |
| w22 | 7 | -0.028606 | -1.924 |
| w23 | 6 | -0.061352 | -7.908 |
| w24 | 8 | 0.102619 | 3.261 |
| w25 | 6 | 0.128941 | 10.045 |
| w26 | 6 | 0.28237 | 19.6 |
| w27 | 7 | 0.504952 | 97.078 |
| w28 | 7 | 0.062978 | 2.147 |
| w29 | 4 | 0.21434 | 17.186 |
| w30 | 3 | -0.04495 | -4.368 |
| w31 | 6 | 0.002562 | -3.168 |
| w32 | 5 | -0.160037 | -13.127 |

