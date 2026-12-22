# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 29 | -0.064352 | 14.409 |
| w3 | 29 | 0.04798 | 18.68 |
| w4 | 16 | 0.105761 | 61.649 |
| w5 | 13 | -0.019243 | 6.419 |
| w6 | 26 | -0.045753 | 26.901 |
| w7 | 17 | 0.036151 | 7.153 |
| w8 | 33 | 0.052253 | 19.749 |
| w9 | 19 | 0.004346 | 14.321 |
| w10 | 34 | 0.21083 | 17.678 |
| w11 | 34 | 0.115099 | 58.952 |
| w12 | 28 | 0.003236 | -2.091 |
| w13 | 13 | 0.034277 | 7.211 |
| w14 | 24 | -0.009565 | 27.222 |
| w15 | 39 | -0.068951 | -6.321 |
| w16 | 34 | 0.130223 | 86.329 |
| w17 | 26 | 0.08996 | 27.342 |
| w18 | 29 | -0.222604 | -16.434 |
| w19 | 23 | -0.004434 | 14.892 |
| w20 | 24 | 0.186226 | 53.788 |
| w21 | 33 | -0.014266 | 0.287 |
| w22 | 33 | 0.029399 | -3.505 |
| w23 | 31 | -0.067459 | -9.066 |
| w24 | 31 | 0.003195 | 25.671 |
| w25 | 23 | -0.046482 | 4.975 |
| w26 | 35 | 0.101453 | -6.728 |
| w27 | 39 | -0.193145 | -53.864 |
| w28 | 37 | -0.069844 | 26.618 |
| w29 | 18 | 0.036008 | 4.506 |
| w30 | 30 | 0.029534 | 8.019 |
| w31 | 27 | -0.026179 | 15.183 |
| w32 | 27 | 0.075131 | 81.376 |

