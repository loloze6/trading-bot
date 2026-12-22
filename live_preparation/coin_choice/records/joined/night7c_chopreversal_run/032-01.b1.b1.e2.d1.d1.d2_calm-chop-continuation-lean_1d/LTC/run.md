# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 39 | -0.078256 | 17.5 |
| w2 | 32 | 0.034024 | 10.472 |
| w3 | 45 | -0.169097 | -23.285 |
| w4 | 33 | 0.065598 | 95.553 |
| w5 | 25 | -0.069774 | 15.359 |
| w6 | 22 | -0.081468 | 5.502 |
| w7 | 21 | 0.035138 | -0.181 |
| w8 | 29 | 0.153542 | 37.624 |
| w9 | 29 | -0.036936 | -15.56 |
| w10 | 27 | -0.003283 | 27.779 |
| w11 | 33 | 0.130992 | 22.761 |
| w12 | 28 | -0.043732 | -39.684 |
| w13 | 18 | 0.151566 | 43.748 |
| w14 | 35 | -0.063243 | 9.65 |
| w15 | 35 | -0.058927 | -16.793 |
| w16 | 31 | 0.078028 | 10.585 |
| w17 | 32 | 0.098988 | 11.103 |
| w18 | 28 | 0.044364 | 22.141 |
| w19 | 34 | -0.076348 | -30.019 |
| w20 | 37 | 0.046754 | 4.88 |
| w21 | 34 | -0.003354 | -16.752 |
| w22 | 27 | -0.007572 | -12.771 |
| w23 | 32 | -0.086472 | -8.284 |
| w24 | 39 | -0.108659 | -25.972 |
| w25 | 31 | -0.005497 | 19.832 |
| w26 | 35 | -0.134237 | -12.697 |
| w27 | 38 | -0.074333 | 46.621 |
| w28 | 43 | -0.093716 | -22.337 |
| w29 | 24 | -0.073537 | 14.865 |
| w30 | 36 | -0.073129 | -20.437 |
| w31 | 35 | 0.021063 | 16.084 |
| w32 | 39 | 0.072976 | -16.706 |

